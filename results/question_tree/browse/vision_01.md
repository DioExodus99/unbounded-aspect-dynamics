# First-person visual reports · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24073

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21073](../../question_series/browse/vision_enrichment.md#phase-21073) · [Earlier phase 21073](../../question_series/browse/vision_enrichment.md#phase-21073) (four_fail) · Follow [24074](#phase-24074) / [24075](#phase-24075)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00036862167724883 | 73 | Cross-fitted calibration. N=4037, baseline 0.2494794444, candidate 0.2491108227. |
| Evaluation Brier loss | fail | -0.00094473004760001 | 108 | Evaluation. N=3561, baseline 0.2498740808, candidate 0.2508188109. |
| Evaluation squared angular loss | fail | -0.0013200089392371 | 108 | Evaluation angular loss. N=3561, baseline 0.6161449669, candidate 0.6174649758. |
| Weakest evaluation block, Brier loss | fail | -0.0014517730811648 | 108 | Four block gains 7.447013e-08, -0.001451773, -0.001313286, -0.001303669. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2494794444, candidate 0.2491108227. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 7.447013e-08, -0.001451773, -0.001313286, -0.001303669. Score -0.0014517730811648. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24074 and 24075. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24074

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24073](#phase-24073) · [Earlier phase 21074](../../question_series/browse/vision_compression.md#phase-21074) (mixed) · Follow [24076](#phase-24076)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14063072973964 | 108 | Clue absent 34/108, present 414/909; direction +1. |
| Evaluation rate difference | fail | -0.088649992686851 | 86 | Clue absent 47/86, present 364/795; direction +1. |
| Matched evaluation difference | fail | -0.089216683489998 | 881 | Matched 881/881 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.1002778996636 | 86 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 34/108, present 414/909; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.1002778996636. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24076. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24075

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24073](#phase-24073) · [Earlier phase 21075](../../question_series/browse/vision_sphere.md#phase-21075) (mixed) · Follow [24077](#phase-24077)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.00073330914790252 | 283 | Clue absent 143/283, present 1381/2737; direction -1. |
| Evaluation rate difference | fail | -0.037304974800453 | 276 | Clue absent 130/276, present 1222/2404; direction -1. |
| Matched evaluation difference | fail | -0.036471605369808 | 2680 | Matched 2680/2680 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.04092816320625 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 143/283, present 1381/2737; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.04092816320625. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24077. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24076

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24074](#phase-24074) · [Earlier phase 21076](../../question_series/browse/vision_erasure.md#phase-21076) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0003418989518405 | 52 | Ordinary brier. N=881, baseline 0.2510278367, candidate 0.2513697357. |
| Ordinary midpoint, log loss | fail | -0.00069011856115508 | 52 | Ordinary log. N=881, baseline 0.6953341876, candidate 0.6960243062. |
| Sphere midpoint, Brier loss | fail | -0.00034043591090194 | 52 | Sphere brier. N=881, baseline 0.2510610504, candidate 0.2514014863. |
| Sphere midpoint, log loss | fail | -0.00068701360096857 | 52 | Sphere log. N=881, baseline 0.6954048065, candidate 0.6960918201. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=881, baseline 0.2510278367, candidate 0.2513697357. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [signed target contrast above the calibration median]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=881, baseline 0.6954048065, candidate 0.6960918201. Score -0.00068701360096857. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24077

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24075](#phase-24075) · [Earlier phase 21077](../../question_series/browse/vision_overlap.md#phase-21077) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.963177080177e-05 | 283 | Ordinary brier. N=2680, baseline 0.2499824567, candidate 0.2499128249. |
| Ordinary midpoint, log loss | pass | 0.00013927743913844 | 283 | Ordinary log. N=2680, baseline 0.6931120939, candidate 0.6929728165. |
| Sphere midpoint, Brier loss | pass | 6.9633203219871e-05 | 283 | Sphere brier. N=2680, baseline 0.2499824567, candidate 0.2499128235. |
| Sphere midpoint, log loss | pass | 0.00013928030486732 | 283 | Sphere log. N=2680, baseline 0.6931120939, candidate 0.6929728136. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2680, baseline 0.2499824567, candidate 0.2499128249. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2680, baseline 0.6931120939, candidate 0.6929728136. Score 0.00013928030486732. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24078

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21078](../../question_series/browse/vision_enrichment.md#phase-21078) · [Earlier phase 21078](../../question_series/browse/vision_enrichment.md#phase-21078) (four_pass) · Follow [24079](#phase-24079) / [24080](#phase-24080)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00020002570639124 | 73 | Cross-fitted calibration. N=4037, baseline 0.2480256488, candidate 0.2478256231. |
| Evaluation Brier loss | fail | -0.00061625236838708 | 108 | Evaluation. N=3561, baseline 0.2494313679, candidate 0.2500476202. |
| Evaluation squared angular loss | fail | -0.00081338609975223 | 108 | Evaluation angular loss. N=3561, baseline 0.6147189069, candidate 0.615532293. |
| Weakest evaluation block, Brier loss | fail | -0.0010274538456938 | 108 | Four block gains -0.0005113602, -0.0003742711, -0.001027454, -0.0004258611. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480256488, candidate 0.2478256231. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005113602, -0.0003742711, -0.001027454, -0.0004258611. Score -0.0010274538456938. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24079 and 24080. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24079

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24078](#phase-24078) · [Earlier phase 21079](../../question_series/browse/vision_compression.md#phase-21079) (mixed) · Follow [24081](#phase-24081)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12009534286762 | 108 | Clue absent 38/108, present 429/909; direction +1. |
| Evaluation rate difference | fail | -0.051864853005704 | 86 | Clue absent 46/86, present 384/795; direction +1. |
| Matched evaluation difference | fail | -0.049678138774323 | 881 | Matched 881/881 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.063492759982448 | 86 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 38/108, present 429/909; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.063492759982448. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24081. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24080

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24078](#phase-24078) · [Earlier phase 21080](../../question_series/browse/vision_sphere.md#phase-21080) (mixed) · Follow [24082](#phase-24082)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.024101083051134 | 283 | Clue absent 134/283, present 1230/2737; direction -1. |
| Evaluation rate difference | fail | -0.0061612288697581 | 276 | Clue absent 127/276, present 1121/2404; direction -1. |
| Matched evaluation difference | fail | -0.0059601292043242 | 2680 | Matched 2680/2680 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0097844172755552 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 134/283, present 1230/2737; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0097844172755552. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24082. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24081

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24079](#phase-24079) · [Earlier phase 21081](../../question_series/browse/vision_erasure.md#phase-21081) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00042060271984462 | 52 | Ordinary brier. N=881, baseline 0.2515105309, candidate 0.2510899282. |
| Ordinary midpoint, log loss | pass | 0.00085291121938447 | 52 | Ordinary log. N=881, baseline 0.6962162022, candidate 0.6953632909. |
| Sphere midpoint, Brier loss | pass | 0.0004214017592965 | 52 | Sphere brier. N=881, baseline 0.251524498, candidate 0.2511030962. |
| Sphere midpoint, log loss | pass | 0.00085426362651564 | 52 | Sphere log. N=881, baseline 0.6962451553, candidate 0.6953908917. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=881, baseline 0.2515105309, candidate 0.2510899282. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [signed target contrast above the calibration median]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=881, baseline 0.6962451553, candidate 0.6953908917. Score 0.00085426362651564. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24082

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24080](#phase-24080) · [Earlier phase 21082](../../question_series/browse/vision_overlap.md#phase-21082) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.1225587646503e-05 | 283 | Ordinary brier. N=2680, baseline 0.2490415636, candidate 0.2489903381. |
| Ordinary midpoint, log loss | pass | 0.00010333646885496 | 283 | Ordinary log. N=2680, baseline 0.6912319605, candidate 0.691128624. |
| Sphere midpoint, Brier loss | pass | 5.1198440858019e-05 | 283 | Sphere brier. N=2680, baseline 0.2490415626, candidate 0.2489903642. |
| Sphere midpoint, log loss | pass | 0.0001032817070703 | 283 | Sphere log. N=2680, baseline 0.6912319585, candidate 0.6911286768. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2680, baseline 0.2490415636, candidate 0.2489903381. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2680, baseline 0.6912319585, candidate 0.6911286768. Score 0.0001032817070703. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24083

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21083](../../question_series/browse/vision_enrichment.md#phase-21083) · [Earlier phase 21083](../../question_series/browse/vision_enrichment.md#phase-21083) (four_pass) · Follow [24084](#phase-24084) / [24085](#phase-24085)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.001097672346096 | 300 | Cross-fitted calibration. N=4037, baseline 0.2504184749, candidate 0.2493208026. |
| Evaluation Brier loss | fail | -0.00029336954029446 | 495 | Evaluation. N=3561, baseline 0.2499892907, candidate 0.2502826602. |
| Evaluation squared angular loss | pass | 0.00039744867513536 | 495 | Evaluation angular loss. N=3561, baseline 0.6167542905, candidate 0.6163568418. |
| Weakest evaluation block, Brier loss | fail | -0.001689967646046 | 495 | Four block gains -0.0003420312, -0.001689968, -0.0008751822, 0.00207766. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2504184749, candidate 0.2493208026. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0003420312, -0.001689968, -0.0008751822, 0.00207766. Score -0.001689967646046. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24084 and 24085. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24084

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24083](#phase-24083) · [Earlier phase 21084](../../question_series/browse/vision_compression.md#phase-21084) (mixed) · Follow [24086](#phase-24086)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15270065928749 | 495 | Clue absent 285/501, present 206/495; direction -1. |
| Evaluation rate difference | fail | 0.061479809380487 | 443 | Clue absent 242/450, present 211/443; direction -1. |
| Matched evaluation difference | fail | 0.062432744922957 | 893 | Matched 893/893 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.059222473037371 | 443 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 285/501, present 206/495; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.059222473037371. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24086. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24085

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24083](#phase-24083) · [Earlier phase 21085](../../question_series/browse/vision_sphere.md#phase-21085) (mixed) · Follow [24087](#phase-24087)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.017437022042285 | 1520 | Clue absent 754/1521, present 727/1520; direction -1. |
| Evaluation rate difference | fail | 0.0067062010725201 | 1331 | Clue absent 658/1331, present 652/1337; direction -1. |
| Matched evaluation difference | fail | 0.0058531809950827 | 2668 | Matched 2668/2668 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0059548862716186 | 1331 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 754/1521, present 727/1520; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0059548862716186. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24087. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24086

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24084](#phase-24084) · [Earlier phase 21086](../../question_series/browse/vision_erasure.md#phase-21086) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00087791461968592 | 51 | Ordinary brier. N=893, baseline 0.2492586836, candidate 0.2501365982. |
| Ordinary midpoint, log loss | fail | -0.001783438621057 | 51 | Ordinary log. N=893, baseline 0.69166595, candidate 0.6934493886. |
| Sphere midpoint, Brier loss | fail | -0.00090012206297801 | 51 | Sphere brier. N=893, baseline 0.2492609708, candidate 0.2501610929. |
| Sphere midpoint, log loss | fail | -0.0018293420144515 | 51 | Sphere log. N=893, baseline 0.691670568, candidate 0.6934999101. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=893, baseline 0.2492586836, candidate 0.2501365982. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=893, baseline 0.691670568, candidate 0.6934999101. Score -0.0018293420144515. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24087

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24085](#phase-24085) · [Earlier phase 21087](../../question_series/browse/vision_overlap.md#phase-21087) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.5197861978634e-05 | 284 | Ordinary brier. N=2668, baseline 0.2499248321, candidate 0.2499800299. |
| Ordinary midpoint, log loss | fail | -0.00011064240982284 | 284 | Ordinary log. N=2668, baseline 0.6929968554, candidate 0.6931074978. |
| Sphere midpoint, Brier loss | fail | -5.5293310603916e-05 | 284 | Sphere brier. N=2668, baseline 0.2499248363, candidate 0.2499801297. |
| Sphere midpoint, log loss | fail | -0.00011083406958967 | 284 | Sphere log. N=2668, baseline 0.692996864, candidate 0.693107698. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2668, baseline 0.2499248321, candidate 0.2499800299. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2668, baseline 0.692996864, candidate 0.693107698. Score -0.00011083406958967. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24088

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21088](../../question_series/browse/vision_enrichment.md#phase-21088) · [Earlier phase 21088](../../question_series/browse/vision_enrichment.md#phase-21088) (mixed) · Follow [24089](#phase-24089) / [24090](#phase-24090)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -9.9185423725223e-05 | 68 | Cross-fitted calibration. N=4037, baseline 0.2480931454, candidate 0.2481923308. |
| Evaluation Brier loss | pass | 2.3827538517318e-05 | 107 | Evaluation. N=3561, baseline 0.2496224807, candidate 0.2495986532. |
| Evaluation squared angular loss | pass | 6.4697326634611e-05 | 107 | Evaluation angular loss. N=3561, baseline 0.6150071521, candidate 0.6149424547. |
| Weakest evaluation block, Brier loss | fail | -0.00032150589949431 | 107 | Four block gains -4.744216e-06, -0.0003215059, 0.0002506212, 9.463998e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480931454, candidate 0.2481923308. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -4.744216e-06, -0.0003215059, 0.0002506212, 9.463998e-05. Score -0.00032150589949431. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24089 and 24090. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24089

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24088](#phase-24088) · [Earlier phase 21089](../../question_series/browse/vision_compression.md#phase-21089) (mixed) · Follow [24091](#phase-24091)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.00272279049231 | 107 | Clue absent 50/107, present 413/889; direction -1. |
| Evaluation rate difference | fail | 0.08440146809712 | 88 | Clue absent 47/88, present 362/805; direction -1. |
| Matched evaluation difference | fail | 0.083152735451619 | 893 | Matched 893/893 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.073037831733484 | 88 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 50/107, present 413/889; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.073037831733484. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24091. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24090

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24088](#phase-24088) · [Earlier phase 21090](../../question_series/browse/vision_sphere.md#phase-21090) (mixed) · Follow [24092](#phase-24092)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.022363050263861 | 284 | Clue absent 122/284, present 1246/2757; direction +1. |
| Evaluation rate difference | fail | 0.017589594424016 | 274 | Clue absent 126/274, present 1143/2394; direction +1. |
| Matched evaluation difference | fail | 0.017116414249526 | 2668 | Matched 2668/2668 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.01393995938752 | 274 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 122/284, present 1246/2757; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.01393995938752. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24092. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24091

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24089](#phase-24089) · [Earlier phase 21091](../../question_series/browse/vision_erasure.md#phase-21091) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00030941410844104 | 107 | Ordinary brier. N=893, baseline 0.2482618629, candidate 0.248571277. |
| Ordinary midpoint, log loss | fail | -0.0006217751707337 | 107 | Ordinary log. N=893, baseline 0.6896670706, candidate 0.6902888457. |
| Sphere midpoint, Brier loss | fail | -0.00030940146833228 | 107 | Sphere brier. N=893, baseline 0.2482618645, candidate 0.248571266. |
| Sphere midpoint, log loss | fail | -0.00062175022819011 | 107 | Sphere log. N=893, baseline 0.6896670738, candidate 0.690288824. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=893, baseline 0.2482618629, candidate 0.248571277. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=893, baseline 0.6896670738, candidate 0.690288824. Score -0.00062175022819011. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24092

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24090](#phase-24090) · [Earlier phase 21092](../../question_series/browse/vision_overlap.md#phase-21092) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 3.4145336584857e-05 | 284 | Ordinary brier. N=2668, baseline 0.2500506278, candidate 0.2500164825. |
| Ordinary midpoint, log loss | pass | 6.8853221964371e-05 | 284 | Ordinary log. N=2668, baseline 0.6932571703, candidate 0.6931883171. |
| Sphere midpoint, Brier loss | pass | 3.4126654979427e-05 | 284 | Sphere brier. N=2668, baseline 0.2500506834, candidate 0.2500165567. |
| Sphere midpoint, log loss | pass | 6.8815954346158e-05 | 284 | Sphere log. N=2668, baseline 0.693257283, candidate 0.6931884671. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2668, baseline 0.2500506278, candidate 0.2500164825. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2668, baseline 0.693257283, candidate 0.6931884671. Score 6.8815954346158e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24093

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21093](../../question_series/browse/vision_enrichment.md#phase-21093) · [Earlier phase 21093](../../question_series/browse/vision_enrichment.md#phase-21093) (four_pass) · Follow [24094](#phase-24094) / [24095](#phase-24095)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00046224866127548 | 339 | Cross-fitted calibration. N=4037, baseline 0.2504295718, candidate 0.2499673231. |
| Evaluation Brier loss | fail | -0.00013565022014367 | 497 | Evaluation. N=3561, baseline 0.2500468894, candidate 0.2501825396. |
| Evaluation squared angular loss | pass | 0.00030515822099353 | 497 | Evaluation angular loss. N=3561, baseline 0.6167875892, candidate 0.616482431. |
| Weakest evaluation block, Brier loss | fail | -0.0020563040871375 | 497 | Four block gains -0.001146281, -0.002056304, -0.0001269258, 0.003366742. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2504295718, candidate 0.2499673231. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001146281, -0.002056304, -0.0001269258, 0.003366742. Score -0.0020563040871375. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24094 and 24095. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24094

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24093](#phase-24093) · [Earlier phase 21094](../../question_series/browse/vision_compression.md#phase-21094) (mixed) · Follow [24096](#phase-24096)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10610723162504 | 497 | Clue absent 285/510, present 225/497; direction -1. |
| Evaluation rate difference | fail | 0.047666962612213 | 436 | Clue absent 244/465, present 208/436; direction -1. |
| Matched evaluation difference | fail | 0.047312237274094 | 901 | Matched 901/901 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.045373384630561 | 436 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 285/510, present 225/497; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.045373384630561. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24096. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24095

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24093](#phase-24093) · [Earlier phase 21095](../../question_series/browse/vision_sphere.md#phase-21095) (mixed) · Follow [24097](#phase-24097)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.032274086621913 | 1512 | Clue absent 754/1512, present 708/1518; direction -1. |
| Evaluation rate difference | fail | 0.011129052684904 | 1316 | Clue absent 656/1316, present 655/1344; direction -1. |
| Matched evaluation difference | fail | 0.01121490834191 | 2660 | Matched 2660/2660 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.010369174265451 | 1316 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 754/1512, present 708/1518; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.010369174265451. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24097. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24096

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24094](#phase-24094) · [Earlier phase 21096](../../question_series/browse/vision_erasure.md#phase-21096) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0019543869794208 | 43 | Ordinary brier. N=901, baseline 0.2494647478, candidate 0.2514191348. |
| Ordinary midpoint, log loss | fail | -0.0039769226008489 | 43 | Ordinary log. N=901, baseline 0.6920764812, candidate 0.6960534038. |
| Sphere midpoint, Brier loss | fail | -0.0020222960837826 | 43 | Sphere brier. N=901, baseline 0.2494650388, candidate 0.2514873349. |
| Sphere midpoint, log loss | fail | -0.0041185194150125 | 43 | Sphere log. N=901, baseline 0.6920770662, candidate 0.6961955856. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=901, baseline 0.2494647478, candidate 0.2514191348. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=901, baseline 0.6920770662, candidate 0.6961955856. Score -0.0041185194150125. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24097

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24095](#phase-24095) · [Earlier phase 21097](../../question_series/browse/vision_overlap.md#phase-21097) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.5179180746285e-05 | 299 | Ordinary brier. N=2660, baseline 0.2500326124, candidate 0.2499874332. |
| Ordinary midpoint, log loss | pass | 9.0699648795711e-05 | 299 | Ordinary log. N=2660, baseline 0.6932127094, candidate 0.6931220098. |
| Sphere midpoint, Brier loss | pass | 4.5226582674612e-05 | 299 | Sphere brier. N=2660, baseline 0.2500326651, candidate 0.2499874385. |
| Sphere midpoint, log loss | pass | 9.0794651193327e-05 | 299 | Sphere log. N=2660, baseline 0.6932128151, candidate 0.6931220205. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2660, baseline 0.2500326124, candidate 0.2499874332. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2660, baseline 0.6932128151, candidate 0.6931220205. Score 9.0794651193327e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24098

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21098](../../question_series/browse/vision_enrichment.md#phase-21098) · [Earlier phase 21098](../../question_series/browse/vision_enrichment.md#phase-21098) (four_pass) · Follow [24099](#phase-24099) / [24100](#phase-24100)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00018782367092357 | 63 | Cross-fitted calibration. N=4037, baseline 0.2479264606, candidate 0.2481142842. |
| Evaluation Brier loss | fail | -0.00019111622109555 | 92 | Evaluation. N=3561, baseline 0.2495140168, candidate 0.249705133. |
| Evaluation squared angular loss | fail | -0.00027576764811965 | 92 | Evaluation angular loss. N=3561, baseline 0.6148111807, candidate 0.6150869483. |
| Weakest evaluation block, Brier loss | fail | -0.00029942211358067 | 92 | Four block gains -0.0001390358, -0.0002994221, -0.0002805936, -2.667044e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479264606, candidate 0.2481142842. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001390358, -0.0002994221, -0.0002805936, -2.667044e-05. Score -0.00029942211358067. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24099 and 24100. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24099

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24098](#phase-24098) · [Earlier phase 21099](../../question_series/browse/vision_compression.md#phase-21099) (mixed) · Follow [24101](#phase-24101)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.038441435020195 | 92 | Clue absent 40/92, present 433/915; direction +1. |
| Evaluation rate difference | fail | -0.09666149068323 | 96 | Clue absent 54/96, present 375/805; direction +1. |
| Matched evaluation difference | fail | -0.097174655307468 | 901 | Matched 901/901 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.1070781573499 | 96 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 40/92, present 433/915; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.1070781573499. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24101. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24100

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24098](#phase-24098) · [Earlier phase 21100](../../question_series/browse/vision_sphere.md#phase-21100) (mixed) · Follow [24102](#phase-24102)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.007448237687201 | 299 | Clue absent 132/299, present 1226/2731; direction +1. |
| Evaluation rate difference | fail | 0.024644945697577 | 266 | Clue absent 119/266, present 1130/2394; direction +1. |
| Matched evaluation difference | fail | 0.024111720508431 | 2660 | Matched 2660/2660 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.020885547201337 | 266 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 132/299, present 1226/2731; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.020885547201337. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24102. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24101

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24099](#phase-24099) · [Earlier phase 21101](../../question_series/browse/vision_erasure.md#phase-21101) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00035468097404057 | 92 | Ordinary brier. N=901, baseline 0.2498563323, candidate 0.2495016513. |
| Ordinary midpoint, log loss | pass | 0.00071386088842706 | 92 | Ordinary log. N=901, baseline 0.692864394, candidate 0.6921505331. |
| Sphere midpoint, Brier loss | pass | 0.00035533678969679 | 92 | Sphere brier. N=901, baseline 0.2498569882, candidate 0.2495016514. |
| Sphere midpoint, log loss | pass | 0.00071518443679142 | 92 | Sphere log. N=901, baseline 0.6928657178, candidate 0.6921505333. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=901, baseline 0.2498563323, candidate 0.2495016513. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=901, baseline 0.6928657178, candidate 0.6921505333. Score 0.00071518443679142. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24102

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24100](#phase-24100) · [Earlier phase 21102](../../question_series/browse/vision_overlap.md#phase-21102) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.7688321505242e-05 | 299 | Ordinary brier. N=2660, baseline 0.2495132811, candidate 0.2496009695. |
| Ordinary midpoint, log loss | fail | -0.00017764995992375 | 299 | Ordinary log. N=2660, baseline 0.6921797035, candidate 0.6923573535. |
| Sphere midpoint, Brier loss | fail | -8.7782726177488e-05 | 299 | Sphere brier. N=2660, baseline 0.2495132823, candidate 0.249601065. |
| Sphere midpoint, log loss | fail | -0.00017784102774776 | 299 | Sphere log. N=2660, baseline 0.6921797059, candidate 0.6923575469. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2660, baseline 0.2495132811, candidate 0.2496009695. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2660, baseline 0.6921797059, candidate 0.6923575469. Score -0.00017784102774776. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24103

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21103](../../question_series/browse/vision_enrichment.md#phase-21103) · [Earlier phase 21103](../../question_series/browse/vision_enrichment.md#phase-21103) (mixed) · Follow [24104](#phase-24104) / [24105](#phase-24105)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.000675036353427 | 638 | Cross-fitted calibration. N=4037, baseline 0.250200077, candidate 0.2495250407. |
| Evaluation Brier loss | pass | 0.00014349671196118 | 909 | Evaluation. N=3561, baseline 0.250219163, candidate 0.2500756663. |
| Evaluation squared angular loss | pass | 0.000717033362582 | 909 | Evaluation angular loss. N=3561, baseline 0.6170795058, candidate 0.6163624724. |
| Weakest evaluation block, Brier loss | fail | -0.0016186593459106 | 712 | Four block gains -0.000681154, -0.001618659, 3.309619e-05, 0.003375034. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.250200077, candidate 0.2495250407. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.000681154, -0.001618659, 3.309619e-05, 0.003375034. Score -0.0016186593459106. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24104 and 24105. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24104

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24103](#phase-24103) · [Earlier phase 21104](../../question_series/browse/vision_compression.md#phase-21104) (mixed) · Follow [24106](#phase-24106)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.083941763979461 | 909 | Clue absent 493/914, present 414/909; direction -1. |
| Evaluation rate difference | fail | 0.056603773584906 | 795 | Clue absent 409/795, present 364/795; direction -1. |
| Matched evaluation difference | fail | 0.055596561536003 | 1590 | Matched 1590/1590 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.055345911949686 | 795 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 493/914, present 414/909; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.055345911949686. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24106. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24105

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24103](#phase-24103) · [Earlier phase 21105](../../question_series/browse/vision_sphere.md#phase-21105) (four_fail) · Follow [24107](#phase-24107)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.023521193881748 | 1106 | Clue absent 546/1108, present 519/1106; direction -1. |
| Evaluation rate difference | fail | -0.0086273823374965 | 985 | Clue absent 491/986, present 499/985; direction -1. |
| Matched evaluation difference | fail | -0.0087087502665419 | 1971 | Matched 1971/1971 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0096426107638925 | 985 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 546/1108, present 519/1106; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0096426107638925. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24107. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24106

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24104](#phase-24104) · [Earlier phase 21106](../../question_series/browse/vision_erasure.md#phase-21106) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00066741196280728 | 908 | Ordinary brier. N=1590, baseline 0.2491893979, candidate 0.2498568098. |
| Ordinary midpoint, log loss | fail | -0.001335652350399 | 908 | Ordinary log. N=1590, baseline 0.6915251174, candidate 0.6928607698. |
| Sphere midpoint, Brier loss | fail | -0.00066772779906818 | 908 | Sphere brier. N=1590, baseline 0.249189074, candidate 0.2498568018. |
| Sphere midpoint, log loss | fail | -0.0013362855595365 | 908 | Sphere log. N=1590, baseline 0.6915244681, candidate 0.6928607537. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1590, baseline 0.2491893979, candidate 0.2498568098. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1590, baseline 0.6915244681, candidate 0.6928607537. Score -0.0013362855595365. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24107

First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24105](#phase-24105) · [Earlier phase 21107](../../question_series/browse/vision_overlap.md#phase-21107) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00014662880193261 | 1103 | Ordinary brier. N=1971, baseline 0.250531244, candidate 0.2503846152. |
| Ordinary midpoint, log loss | pass | 0.00029385714529784 | 1103 | Ordinary log. N=1971, baseline 0.6942107471, candidate 0.6939168899. |
| Sphere midpoint, Brier loss | pass | 0.00014667956478487 | 1103 | Sphere brier. N=1971, baseline 0.250531308, candidate 0.2503846285. |
| Sphere midpoint, log loss | pass | 0.00029395891619022 | 1103 | Sphere log. N=1971, baseline 0.6942108754, candidate 0.6939169165. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1971, baseline 0.250531244, candidate 0.2503846152. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1971, baseline 0.6942108754, candidate 0.6939169165. Score 0.00029395891619022. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24108

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21108](../../question_series/browse/vision_enrichment.md#phase-21108) · [Earlier phase 21108](../../question_series/browse/vision_enrichment.md#phase-21108) (mixed) · Follow [24109](#phase-24109) / [24110](#phase-24110)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -7.8774333533177e-05 | 643 | Cross-fitted calibration. N=4037, baseline 0.2479168506, candidate 0.247995625. |
| Evaluation Brier loss | pass | 4.8812958464095e-05 | 908 | Evaluation. N=3561, baseline 0.249682079, candidate 0.249633266. |
| Evaluation squared angular loss | pass | 0.00010643066481886 | 908 | Evaluation angular loss. N=3561, baseline 0.6150709752, candidate 0.6149645446. |
| Weakest evaluation block, Brier loss | fail | -0.00021739904056117 | 712 | Four block gains -0.000217399, 0.0001921866, 0.0003322834, -0.0001124457. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479168506, candidate 0.247995625. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.000217399, 0.0001921866, 0.0003322834, -0.0001124457. Score -0.00021739904056117. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24109 and 24110. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24109

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24108](#phase-24108) · [Earlier phase 21109](../../question_series/browse/vision_compression.md#phase-21109) (mixed) · Follow [24111](#phase-24111)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.019479550323777 | 908 | Clue absent 412/908, present 433/915; direction +1. |
| Evaluation rate difference | fail | 0.0034181271511651 | 785 | Clue absent 363/785, present 375/805; direction +1. |
| Matched evaluation difference | fail | 0.0021384277025554 | 1590 | Matched 1590/1590 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0021442418008466 | 785 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 412/908, present 433/915; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0021442418008466. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24111. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24110

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24108](#phase-24108) · [Earlier phase 21110](../../question_series/browse/vision_sphere.md#phase-21110) (mixed) · Follow [24112](#phase-24112)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0094285040471409 | 1103 | Clue absent 486/1103, present 500/1111; direction +1. |
| Evaluation rate difference | fail | 0.033922702448909 | 984 | Clue absent 454/987, present 486/984; direction +1. |
| Matched evaluation difference | fail | 0.033101070646246 | 1971 | Matched 1971/1971 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.032906442286307 | 984 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 486/1103, present 500/1111; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.032906442286307. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24112. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24111

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24109](#phase-24109) · [Earlier phase 21111](../../question_series/browse/vision_erasure.md#phase-21111) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00014775257596167 | 908 | Ordinary brier. N=1590, baseline 0.2487221897, candidate 0.2485744371. |
| Ordinary midpoint, log loss | pass | 0.00029709253309473 | 908 | Ordinary log. N=1590, baseline 0.6905894411, candidate 0.6902923486. |
| Sphere midpoint, Brier loss | pass | 0.00014775852761961 | 908 | Sphere brier. N=1590, baseline 0.2487221932, candidate 0.2485744346. |
| Sphere midpoint, log loss | pass | 0.0002971046263619 | 908 | Sphere log. N=1590, baseline 0.6905894481, candidate 0.6902923434. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1590, baseline 0.2487221897, candidate 0.2485744371. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1590, baseline 0.6905894481, candidate 0.6902923434. Score 0.0002971046263619. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24112

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24110](#phase-24110) · [Earlier phase 21112](../../question_series/browse/vision_overlap.md#phase-21112) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.1402990012732e-05 | 1103 | Ordinary brier. N=1971, baseline 0.25038769, candidate 0.250376287. |
| Ordinary midpoint, log loss | pass | 2.2819185336309e-05 | 1103 | Ordinary log. N=1971, baseline 0.6939366113, candidate 0.6939137921. |
| Sphere midpoint, Brier loss | pass | 1.1339078227313e-05 | 1103 | Sphere brier. N=1971, baseline 0.2503877279, candidate 0.2503763888. |
| Sphere midpoint, log loss | pass | 2.2689851949087e-05 | 1103 | Sphere log. N=1971, baseline 0.693936688, candidate 0.6939139982. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1971, baseline 0.25038769, candidate 0.250376287. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1971, baseline 0.693936688, candidate 0.6939139982. Score 2.2689851949087e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24113

First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21113](../../question_series/browse/vision_enrichment.md#phase-21113) · [Earlier phase 21113](../../question_series/browse/vision_enrichment.md#phase-21113) (mixed) · Follow [24114](#phase-24114) / [24115](#phase-24115)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00078523599907179 | 295 | Cross-fitted calibration. N=4037, baseline 0.250561229, candidate 0.249775993. |
| Evaluation Brier loss | fail | -0.00041215409591144 | 495 | Evaluation. N=3561, baseline 0.2501741076, candidate 0.2505862617. |
| Evaluation squared angular loss | fail | -7.1271592971711e-05 | 495 | Evaluation angular loss. N=3561, baseline 0.6169909507, candidate 0.6170622223. |
| Weakest evaluation block, Brier loss | fail | -0.0029568046639545 | 495 | Four block gains 0.0008066357, -0.002956805, 0.0003489482, -0.0007156233. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.250561229, candidate 0.249775993. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0008066357, -0.002956805, 0.0003489482, -0.0007156233. Score -0.0029568046639545. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24114 and 24115. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24114

First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24113](#phase-24113) · [Earlier phase 21114](../../question_series/browse/vision_compression.md#phase-21114) (mixed) · Follow [24116](#phase-24116)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1048307502506 | 495 | Clue absent 273/524, present 206/495; direction -1. |
| Evaluation rate difference | fail | 0.048702031602709 | 400 | Clue absent 210/400, present 211/443; direction -1. |
| Matched evaluation difference | fail | 0.050176453110165 | 843 | Matched 843/843 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.046202031602709 | 400 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 273/524, present 206/495; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.046202031602709. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24116. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24115

First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24113](#phase-24113) · [Earlier phase 21115](../../question_series/browse/vision_sphere.md#phase-21115) (mixed) · Follow [24117](#phase-24117)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.03990126146386 | 1490 | Clue absent 707/1490, present 786/1528; direction +1. |
| Evaluation rate difference | fail | -0.00023941003301367 | 1333 | Clue absent 684/1385, present 658/1333; direction +1. |
| Matched evaluation difference | fail | -0.00035947454307318 | 2718 | Matched 2718/2718 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.00098959757990039 | 1333 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 707/1490, present 786/1528; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.00098959757990039. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24117. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24116

First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24114](#phase-24114) · [Earlier phase 21116](../../question_series/browse/vision_erasure.md#phase-21116) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00090800488028181 | 54 | Ordinary brier. N=843, baseline 0.2503956217, candidate 0.2513036266. |
| Ordinary midpoint, log loss | fail | -0.0018508368825998 | 54 | Ordinary log. N=843, baseline 0.6939482182, candidate 0.6957990551. |
| Sphere midpoint, Brier loss | fail | -0.00092672076047962 | 54 | Sphere brier. N=843, baseline 0.2503986854, candidate 0.2513254062. |
| Sphere midpoint, log loss | fail | -0.0018899538704878 | 54 | Sphere log. N=843, baseline 0.6939544216, candidate 0.6958443755. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=843, baseline 0.2503956217, candidate 0.2513036266. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a target present on the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=843, baseline 0.6939544216, candidate 0.6958443755. Score -0.0018899538704878. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24117

First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24115](#phase-24115) · [Earlier phase 21117](../../question_series/browse/vision_overlap.md#phase-21117) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.7127875741222e-05 | 281 | Ordinary brier. N=2718, baseline 0.2500630131, candidate 0.2499758852. |
| Ordinary midpoint, log loss | pass | 0.00017426260650155 | 281 | Ordinary log. N=2718, baseline 0.6932732627, candidate 0.6930990001. |
| Sphere midpoint, Brier loss | pass | 8.7119939353203e-05 | 281 | Sphere brier. N=2718, baseline 0.2500630521, candidate 0.2499759322. |
| Sphere midpoint, log loss | pass | 0.00017424655873488 | 281 | Sphere log. N=2718, baseline 0.6932733409, candidate 0.6930990944. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2718, baseline 0.2500630131, candidate 0.2499758852. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2718, baseline 0.6932733409, candidate 0.6930990944. Score 0.00017424655873488. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24118

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21118](../../question_series/browse/vision_enrichment.md#phase-21118) · [Earlier phase 21118](../../question_series/browse/vision_enrichment.md#phase-21118) (mixed) · Follow [24119](#phase-24119) / [24120](#phase-24120)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 5.7760492709114e-05 | 295 | Cross-fitted calibration. N=4037, baseline 0.2481129717, candidate 0.2480552112. |
| Evaluation Brier loss | fail | -0.00041103224271116 | 495 | Evaluation. N=3561, baseline 0.2496187613, candidate 0.2500297936. |
| Evaluation squared angular loss | fail | -0.00057704586251295 | 495 | Evaluation angular loss. N=3561, baseline 0.6150027865, candidate 0.6155798323. |
| Weakest evaluation block, Brier loss | fail | -0.000748047581733 | 495 | Four block gains -0.0005867679, -0.0005438024, -0.0007480476, 0.0004826865. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2481129717, candidate 0.2480552112. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005867679, -0.0005438024, -0.0007480476, 0.0004826865. Score -0.000748047581733. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24119 and 24120. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24119

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24118](#phase-24118) · [Earlier phase 21119](../../question_series/browse/vision_compression.md#phase-21119) (mixed) · Follow [24121](#phase-24121)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.016940396329709 | 495 | Clue absent 246/524, present 224/495; direction -1. |
| Evaluation rate difference | fail | -0.063555304740406 | 400 | Clue absent 166/400, present 212/443; direction -1. |
| Matched evaluation difference | fail | -0.067787412177529 | 843 | Matched 843/843 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.066055304740406 | 400 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 246/524, present 224/495; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.066055304740406. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24121. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24120

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24118](#phase-24118) · [Earlier phase 21120](../../question_series/browse/vision_sphere.md#phase-21120) (mixed) · Follow [24122](#phase-24122)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.019793386977757 | 1490 | Clue absent 657/1490, present 704/1528; direction +1. |
| Evaluation rate difference | fail | -0.024386240964573 | 1333 | Clue absent 679/1385, present 621/1333; direction +1. |
| Matched evaluation difference | fail | -0.025810613669271 | 2718 | Matched 2718/2718 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.02513642851146 | 1333 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 657/1490, present 704/1528; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.02513642851146. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24122. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24121

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24119](#phase-24119) · [Earlier phase 21121](../../question_series/browse/vision_erasure.md#phase-21121) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00025083598314501 | 110 | Ordinary brier. N=843, baseline 0.2477807075, candidate 0.2475298715. |
| Ordinary midpoint, log loss | pass | 0.00050457615227462 | 110 | Ordinary log. N=843, baseline 0.6887048281, candidate 0.688200252. |
| Sphere midpoint, Brier loss | pass | 0.00025081255983 | 110 | Sphere brier. N=843, baseline 0.2477806878, candidate 0.2475298752. |
| Sphere midpoint, log loss | pass | 0.00050452925854738 | 110 | Sphere log. N=843, baseline 0.6887047887, candidate 0.6882002595. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=843, baseline 0.2477807075, candidate 0.2475298715. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=843, baseline 0.6887047887, candidate 0.6882002595. Score 0.00050452925854738. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24122

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24120](#phase-24120) · [Earlier phase 21122](../../question_series/browse/vision_overlap.md#phase-21122) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00014624785256906 | 1490 | Ordinary brier. N=2718, baseline 0.2504280801, candidate 0.2502818322. |
| Ordinary midpoint, log loss | pass | 0.00029515580685324 | 1490 | Ordinary log. N=2718, baseline 0.6940164009, candidate 0.6937212451. |
| Sphere midpoint, Brier loss | pass | 0.00014620830050788 | 1490 | Sphere brier. N=2718, baseline 0.2504282242, candidate 0.2502820159. |
| Sphere midpoint, log loss | pass | 0.00029507611788071 | 1490 | Sphere log. N=2718, baseline 0.6940166925, candidate 0.6937216164. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2718, baseline 0.2504280801, candidate 0.2502818322. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2718, baseline 0.6940166925, candidate 0.6937216164. Score 0.00029507611788071. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
