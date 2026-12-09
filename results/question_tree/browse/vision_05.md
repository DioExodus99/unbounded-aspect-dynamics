# First-person visual reports · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24273

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21273](../../question_series/browse/vision_enrichment.md#phase-21273) · [Earlier phase 21273](../../question_series/browse/vision_enrichment.md#phase-21273) (four_pass) · Follow [24274](#phase-24274) / [24275](#phase-24275)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0003070335149695 | 129 | Cross-fitted calibration. N=4037, baseline 0.2494834796, candidate 0.2491764461. |
| Evaluation Brier loss | fail | -0.00048810840141178 | 185 | Evaluation. N=3561, baseline 0.2500219752, candidate 0.2505100836. |
| Evaluation squared angular loss | fail | -0.00059977440367565 | 185 | Evaluation angular loss. N=3561, baseline 0.6164630888, candidate 0.6170628633. |
| Weakest evaluation block, Brier loss | fail | -0.00059842031449028 | 185 | Four block gains -0.0005519462, -0.000490582, -0.0005984203, -0.0002286059. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2494834796, candidate 0.2491764461. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005519462, -0.000490582, -0.0005984203, -0.0002286059. Score -0.00059842031449028. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24274 and 24275. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24274

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24273](#phase-24273) · [Earlier phase 21274](../../question_series/browse/vision_compression.md#phase-21274) (mixed) · Follow [24276](#phase-24276)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.017910048586244 | 185 | Clue absent 98/185, present 931/1819; direction -1. |
| Evaluation rate difference | fail | -0.027770750765944 | 201 | Clue absent 97/201, present 813/1593; direction -1. |
| Matched evaluation difference | fail | -0.025755700763511 | 1794 | Matched 1794/1794 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.032745875144054 | 201 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 98/185, present 931/1819; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.032745875144054. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24276. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24275

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24273](#phase-24273) · [Earlier phase 21275](../../question_series/browse/vision_sphere.md#phase-21275) (mixed) · Follow [24277](#phase-24277)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.089411258309819 | 206 | Clue absent 79/206, present 864/1827; direction +1. |
| Evaluation rate difference | fail | -0.015574360124688 | 161 | Clue absent 80/161, present 773/1606; direction +1. |
| Matched evaluation difference | fail | -0.015550200583843 | 1767 | Matched 1767/1767 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.021785540248911 | 161 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 79/206, present 864/1827; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.021785540248911. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24277. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24276

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24274](#phase-24274) · [Earlier phase 21276](../../question_series/browse/vision_erasure.md#phase-21276) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00034103167096361 | 185 | Ordinary brier. N=1794, baseline 0.2500451989, candidate 0.2497041673. |
| Ordinary midpoint, log loss | pass | 0.00068254473362872 | 185 | Ordinary log. N=1794, baseline 0.69323777, candidate 0.6925552253. |
| Sphere midpoint, Brier loss | pass | 0.00034105890919223 | 185 | Sphere brier. N=1794, baseline 0.2500452234, candidate 0.2497041645. |
| Sphere midpoint, log loss | pass | 0.00068259935492176 | 185 | Sphere log. N=1794, baseline 0.693237819, candidate 0.6925552197. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1794, baseline 0.2500451989, candidate 0.2497041673. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1794, baseline 0.693237819, candidate 0.6925552197. Score 0.00068259935492176. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24277

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24275](#phase-24275) · [Earlier phase 21277](../../question_series/browse/vision_overlap.md#phase-21277) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00024923306592706 | 206 | Ordinary brier. N=1767, baseline 0.2503185263, candidate 0.2500692933. |
| Ordinary midpoint, log loss | pass | 0.00050831452400879 | 206 | Ordinary log. N=1767, baseline 0.6937967076, candidate 0.6932883931. |
| Sphere midpoint, Brier loss | pass | 0.00025257447006261 | 206 | Sphere brier. N=1767, baseline 0.2503218738, candidate 0.2500692993. |
| Sphere midpoint, log loss | pass | 0.00051515509466127 | 206 | Sphere log. N=1767, baseline 0.6938035603, candidate 0.6932884053. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1767, baseline 0.2503185263, candidate 0.2500692933. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1767, baseline 0.6938035603, candidate 0.6932884053. Score 0.00051515509466127. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24278

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21278](../../question_series/browse/vision_enrichment.md#phase-21278) · [Earlier phase 21278](../../question_series/browse/vision_enrichment.md#phase-21278) (four_fail) · Follow [24279](#phase-24279) / [24280](#phase-24280)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 4.6031224951559e-05 | 129 | Cross-fitted calibration. N=4037, baseline 0.2479572701, candidate 0.2479112388. |
| Evaluation Brier loss | fail | -0.00012057939786356 | 185 | Evaluation. N=3561, baseline 0.249450444, candidate 0.2495710234. |
| Evaluation squared angular loss | fail | -0.0001216217975466 | 185 | Evaluation angular loss. N=3561, baseline 0.614755632, candidate 0.6148772538. |
| Weakest evaluation block, Brier loss | fail | -0.00028992678127018 | 185 | Four block gains -0.0002224751, 0.0001184419, -6.93551e-05, -0.0002899268. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479572701, candidate 0.2479112388. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002224751, 0.0001184419, -6.93551e-05, -0.0002899268. Score -0.00028992678127018. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24279 and 24280. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24279

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24278](#phase-24278) · [Earlier phase 21279](../../question_series/browse/vision_compression.md#phase-21279) (mixed) · Follow [24281](#phase-24281)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.03138344501731 | 185 | Clue absent 89/185, present 818/1819; direction -1. |
| Evaluation rate difference | fail | 0.015684290412345 | 201 | Clue absent 94/201, present 720/1593; direction -1. |
| Matched evaluation difference | fail | 0.01527539020729 | 1794 | Matched 1794/1794 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.010709166034236 | 201 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 89/185, present 818/1819; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.010709166034236. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24281. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24280

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24278](#phase-24278) · [Earlier phase 21280](../../question_series/browse/vision_sphere.md#phase-21280) (mixed) · Follow [24282](#phase-24282)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.057404838958237 | 206 | Clue absent 83/206, present 841/1827; direction +1. |
| Evaluation rate difference | fail | -0.0018911999257443 | 161 | Clue absent 79/161, present 785/1606; direction +1. |
| Matched evaluation difference | fail | -0.00063634070270107 | 1767 | Matched 1767/1767 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0081023800499679 | 161 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 83/206, present 841/1827; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0081023800499679. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24282. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24281

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24279](#phase-24279) · [Earlier phase 21281](../../question_series/browse/vision_erasure.md#phase-21281) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.0176715575198e-05 | 185 | Ordinary brier. N=1794, baseline 0.2478356869, candidate 0.2477555102. |
| Ordinary midpoint, log loss | pass | 0.00016188724259125 | 185 | Ordinary log. N=1794, baseline 0.6888120822, candidate 0.6886501949. |
| Sphere midpoint, Brier loss | pass | 8.0179023222077e-05 | 185 | Sphere brier. N=1794, baseline 0.2478356895, candidate 0.2477555105. |
| Sphere midpoint, log loss | pass | 0.00016189204008588 | 185 | Sphere log. N=1794, baseline 0.6888120874, candidate 0.6886501954. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1794, baseline 0.2478356869, candidate 0.2477555102. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1794, baseline 0.6888120874, candidate 0.6886501954. Score 0.00016189204008588. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24282

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24280](#phase-24280) · [Earlier phase 21282](../../question_series/browse/vision_overlap.md#phase-21282) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.0660613688333e-05 | 206 | Ordinary brier. N=1767, baseline 0.2511190231, candidate 0.2510383624. |
| Ordinary midpoint, log loss | pass | 0.00016560356248863 | 206 | Ordinary log. N=1767, baseline 0.6954007833, candidate 0.6952351797. |
| Sphere midpoint, Brier loss | pass | 8.1754889389052e-05 | 206 | Sphere brier. N=1767, baseline 0.2511201341, candidate 0.2510383792. |
| Sphere midpoint, log loss | pass | 0.00016783658998243 | 206 | Sphere log. N=1767, baseline 0.6954030502, candidate 0.6952352136. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1767, baseline 0.2511190231, candidate 0.2510383624. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1767, baseline 0.6954030502, candidate 0.6952352136. Score 0.00016783658998243. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24283

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21283](../../question_series/browse/vision_enrichment.md#phase-21283) · [Earlier phase 21283](../../question_series/browse/vision_enrichment.md#phase-21283) (four_pass) · Follow [24284](#phase-24284) / [24285](#phase-24285)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00031056828504014 | 686 | Cross-fitted calibration. N=4037, baseline 0.2499515646, candidate 0.2496409964. |
| Evaluation Brier loss | fail | -0.00040307344145629 | 969 | Evaluation. N=3561, baseline 0.2501494695, candidate 0.250552543. |
| Evaluation squared angular loss | fail | -5.4618341936097e-05 | 969 | Evaluation angular loss. N=3561, baseline 0.6168932954, candidate 0.6169479138. |
| Weakest evaluation block, Brier loss | fail | -0.0020838099835275 | 712 | Four block gains -0.001211321, -0.00208381, -0.0006367236, 0.002898942. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2499515646, candidate 0.2496409964. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001211321, -0.00208381, -0.0006367236, 0.002898942. Score -0.0020838099835275. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24284 and 24285. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24284

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24283](#phase-24283) · [Earlier phase 21284](../../question_series/browse/vision_compression.md#phase-21284) (mixed) · Follow [24286](#phase-24286)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.019113786746834 | 1003 | Clue absent 513/1003, present 515/1046; direction -1. |
| Evaluation rate difference | fail | 0.016720718045928 | 836 | Clue absent 423/836, present 410/838; direction -1. |
| Matched evaluation difference | fail | 0.01558676176277 | 1674 | Matched 1674/1674 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.015524545797125 | 836 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 513/1003, present 515/1046; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.015524545797125. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24286. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24285

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24283](#phase-24283) · [Earlier phase 21285](../../question_series/browse/vision_sphere.md#phase-21285) (mixed) · Follow [24287](#phase-24287)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.084819796417095 | 969 | Clue absent 526/1019, present 418/969; direction -1. |
| Evaluation rate difference | fail | 0.023870185016682 | 942 | Clue absent 477/945, present 453/942; direction -1. |
| Matched evaluation difference | fail | 0.023652383617556 | 1887 | Matched 1887/1887 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022808613891416 | 942 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 526/1019, present 418/969; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022808613891416. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24287. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24286

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24284](#phase-24284) · [Earlier phase 21286](../../question_series/browse/vision_erasure.md#phase-21286) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00028447618898403 | 199 | Ordinary brier. N=1674, baseline 0.249954821, candidate 0.2502392972. |
| Ordinary midpoint, log loss | fail | -0.00056924470869235 | 199 | Ordinary log. N=1674, baseline 0.6930568212, candidate 0.6936260659. |
| Sphere midpoint, Brier loss | fail | -0.00028476104249092 | 199 | Sphere brier. N=1674, baseline 0.2499548202, candidate 0.2502395812. |
| Sphere midpoint, log loss | fail | -0.0005698156063868 | 199 | Sphere log. N=1674, baseline 0.6930568196, candidate 0.6936266352. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1674, baseline 0.249954821, candidate 0.2502392972. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1674, baseline 0.6930568196, candidate 0.6936266352. Score -0.0005698156063868. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24287

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24285](#phase-24285) · [Earlier phase 21287](../../question_series/browse/vision_overlap.md#phase-21287) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 3.8087259545405e-05 | 192 | Ordinary brier. N=1887, baseline 0.2502332737, candidate 0.2501951865. |
| Ordinary midpoint, log loss | pass | 8.004894177327e-05 | 192 | Ordinary log. N=1887, baseline 0.6936181462, candidate 0.6935380972. |
| Sphere midpoint, Brier loss | pass | 3.9372618147571e-05 | 192 | Sphere brier. N=1887, baseline 0.2502345457, candidate 0.2501951731. |
| Sphere midpoint, log loss | pass | 8.2641741166789e-05 | 192 | Sphere log. N=1887, baseline 0.6936207121, candidate 0.6935380704. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1887, baseline 0.2502332737, candidate 0.2501951865. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1887, baseline 0.6936207121, candidate 0.6935380704. Score 8.2641741166789e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24288

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21288](../../question_series/browse/vision_enrichment.md#phase-21288) · [Earlier phase 21288](../../question_series/browse/vision_enrichment.md#phase-21288) (four_pass) · Follow [24289](#phase-24289) / [24290](#phase-24290)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00010685146444342 | 705 | Cross-fitted calibration. N=4037, baseline 0.248026117, candidate 0.2481329684. |
| Evaluation Brier loss | fail | -4.4855634159874e-05 | 988 | Evaluation. N=3561, baseline 0.2494741594, candidate 0.249519015. |
| Evaluation squared angular loss | fail | -3.4320203844751e-05 | 988 | Evaluation angular loss. N=3561, baseline 0.6147906382, candidate 0.6148249584. |
| Weakest evaluation block, Brier loss | fail | -0.00054430810652839 | 712 | Four block gains -0.0005443081, 0.0003899522, 0.0004028477, -0.0003968585. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.248026117, candidate 0.2481329684. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005443081, 0.0003899522, 0.0004028477, -0.0003968585. Score -0.00054430810652839. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24289 and 24290. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24289

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24288](#phase-24288) · [Earlier phase 21289](../../question_series/browse/vision_compression.md#phase-21289) (mixed) · Follow [24291](#phase-24291)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.026976042256178 | 1023 | Clue absent 451/1023, present 480/1026; direction +1. |
| Evaluation rate difference | fail | 0.0038843664966959 | 808 | Clue absent 385/808, present 416/866; direction +1. |
| Matched evaluation difference | fail | 0.0031888571891804 | 1674 | Matched 1674/1674 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0026467427343196 | 808 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 451/1023, present 480/1026; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0026467427343196. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24291. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24290

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24288](#phase-24288) · [Earlier phase 21290](../../question_series/browse/vision_sphere.md#phase-21290) (mixed) · Follow [24292](#phase-24292)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.00057085020242915 | 988 | Clue absent 447/988, present 453/1000; direction +1. |
| Evaluation rate difference | fail | 0.033990730209537 | 923 | Clue absent 432/964, present 445/923; direction +1. |
| Matched evaluation difference | fail | 0.033914813011461 | 1887 | Matched 1887/1887 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.032907306590902 | 923 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 447/988, present 453/1000; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.032907306590902. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24292. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24291

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24289](#phase-24289) · [Earlier phase 21291](../../question_series/browse/vision_erasure.md#phase-21291) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00031448508119591 | 1003 | Ordinary brier. N=1674, baseline 0.2501264794, candidate 0.2504409645. |
| Ordinary midpoint, log loss | fail | -0.00063431926010482 | 1003 | Ordinary log. N=1674, baseline 0.6934075528, candidate 0.6940418721. |
| Sphere midpoint, Brier loss | fail | -0.00031452436862955 | 1003 | Sphere brier. N=1674, baseline 0.2501266839, candidate 0.2504412082. |
| Sphere midpoint, log loss | fail | -0.0006343995243161 | 1003 | Sphere log. N=1674, baseline 0.6934079655, candidate 0.694042365. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1674, baseline 0.2501264794, candidate 0.2504409645. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1674, baseline 0.6934079655, candidate 0.694042365. Score -0.0006343995243161. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24292

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24290](#phase-24290) · [Earlier phase 21292](../../question_series/browse/vision_overlap.md#phase-21292) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.4095181124288e-06 | 192 | Ordinary brier. N=1887, baseline 0.248897506, candidate 0.2488890965. |
| Ordinary midpoint, log loss | pass | 1.6950137047833e-05 | 192 | Ordinary log. N=1887, baseline 0.6909422298, candidate 0.6909252797. |
| Sphere midpoint, Brier loss | pass | 8.4047885318128e-06 | 192 | Sphere brier. N=1887, baseline 0.248897506, candidate 0.2488891013. |
| Sphere midpoint, log loss | pass | 1.6940602602045e-05 | 192 | Sphere log. N=1887, baseline 0.6909422299, candidate 0.6909252893. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1887, baseline 0.248897506, candidate 0.2488890965. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1887, baseline 0.6909422299, candidate 0.6909252893. Score 1.6940602602045e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24293

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21293](../../question_series/browse/vision_enrichment.md#phase-21293) · [Earlier phase 21293](../../question_series/browse/vision_enrichment.md#phase-21293) (four_fail) · Follow [24294](#phase-24294) / [24295](#phase-24295)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00029715306129666 | 678 | Cross-fitted calibration. N=4037, baseline 0.2502516608, candidate 0.2499545077. |
| Evaluation Brier loss | fail | -6.9327491662774e-05 | 975 | Evaluation. N=3561, baseline 0.2500440429, candidate 0.2501133704. |
| Evaluation squared angular loss | pass | 0.00033830905576737 | 975 | Evaluation angular loss. N=3561, baseline 0.6168178056, candidate 0.6164794966. |
| Weakest evaluation block, Brier loss | fail | -0.0019577441151616 | 712 | Four block gains -0.001012933, -0.001957744, -0.0002307664, 0.003546766. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2502516608, candidate 0.2499545077. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001012933, -0.001957744, -0.0002307664, 0.003546766. Score -0.0019577441151616. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24294 and 24295. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24294

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24293](#phase-24293) · [Earlier phase 21294](../../question_series/browse/vision_compression.md#phase-21294) (mixed) · Follow [24296](#phase-24296)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.027208156165443 | 995 | Clue absent 493/995, present 487/1040; direction -1. |
| Evaluation rate difference | fail | 0.0039779059561774 | 881 | Clue absent 437/882, present 433/881; direction -1. |
| Matched evaluation difference | fail | 0.0054860804817265 | 1763 | Matched 1763/1763 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0028428321763817 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 493/995, present 487/1040; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0028428321763817. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24296. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24295

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24293](#phase-24293) · [Earlier phase 21295](../../question_series/browse/vision_sphere.md#phase-21295) (mixed) · Follow [24297](#phase-24297)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.074209672184356 | 975 | Clue absent 546/1027, present 446/975; direction -1. |
| Evaluation rate difference | fail | 0.03670745272525 | 899 | Clue absent 463/899, present 430/899; direction -1. |
| Matched evaluation difference | fail | 0.036940833335833 | 1798 | Matched 1798/1798 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.03559510567297 | 899 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 546/1027, present 446/975; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.03559510567297. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24297. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24296

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24294](#phase-24294) · [Earlier phase 21296](../../question_series/browse/vision_erasure.md#phase-21296) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 3.6367168894325e-05 | 201 | Ordinary brier. N=1763, baseline 0.2501143554, candidate 0.2500779882. |
| Ordinary midpoint, log loss | pass | 7.2254335035216e-05 | 201 | Ordinary log. N=1763, baseline 0.6933763397, candidate 0.6933040854. |
| Sphere midpoint, Brier loss | pass | 3.5901743587308e-05 | 201 | Sphere brier. N=1763, baseline 0.2501143998, candidate 0.250078498. |
| Sphere midpoint, log loss | pass | 7.1313463702927e-05 | 201 | Sphere log. N=1763, baseline 0.6933764286, candidate 0.6933051152. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1763, baseline 0.2501143554, candidate 0.2500779882. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1763, baseline 0.6933764286, candidate 0.6933051152. Score 7.1313463702927e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24297

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24295](#phase-24295) · [Earlier phase 21297](../../question_series/browse/vision_overlap.md#phase-21297) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00034065923831283 | 190 | Ordinary brier. N=1798, baseline 0.2496547139, candidate 0.2499953731. |
| Ordinary midpoint, log loss | fail | -0.00068149306110721 | 190 | Ordinary log. N=1798, baseline 0.6924564353, candidate 0.6931379284. |
| Sphere midpoint, Brier loss | fail | -0.00034064125769276 | 190 | Sphere brier. N=1798, baseline 0.2496547321, candidate 0.2499953734. |
| Sphere midpoint, log loss | fail | -0.00068145698097832 | 190 | Sphere log. N=1798, baseline 0.6924564719, candidate 0.6931379289. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1798, baseline 0.2496547139, candidate 0.2499953731. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1798, baseline 0.6924564719, candidate 0.6931379289. Score -0.00068145698097832. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24298

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21298](../../question_series/browse/vision_enrichment.md#phase-21298) · [Earlier phase 21298](../../question_series/browse/vision_enrichment.md#phase-21298) (mixed) · Follow [24299](#phase-24299) / [24300](#phase-24300)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00022356146121522 | 678 | Cross-fitted calibration. N=4037, baseline 0.2480079455, candidate 0.248231507. |
| Evaluation Brier loss | pass | 5.8532294544555e-07 | 975 | Evaluation. N=3561, baseline 0.2495190139, candidate 0.2495184286. |
| Evaluation squared angular loss | pass | 1.2397378146067e-05 | 975 | Evaluation angular loss. N=3561, baseline 0.6148599576, candidate 0.6148475602. |
| Weakest evaluation block, Brier loss | fail | -0.00011045702967249 | 712 | Four block gains -0.000110457, 7.335462e-06, -3.946724e-05, 0.0002191578. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480079455, candidate 0.248231507. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.000110457, 7.335462e-06, -3.946724e-05, 0.0002191578. Score -0.00011045702967249. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24299 and 24300. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24299

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24298](#phase-24298) · [Earlier phase 21299](../../question_series/browse/vision_compression.md#phase-21299) (mixed) · Follow [24301](#phase-24301)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0066534596057209 | 995 | Clue absent 444/995, present 471/1040; direction +1. |
| Evaluation rate difference | fail | 0.0073445193438707 | 881 | Clue absent 415/882, present 421/881; direction +1. |
| Matched evaluation difference | fail | 0.0078607877520148 | 1763 | Matched 1763/1763 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.006209445564075 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 444/995, present 471/1040; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.006209445564075. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24301. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24300

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24298](#phase-24298) · [Earlier phase 21300](../../question_series/browse/vision_sphere.md#phase-21300) (mixed) · Follow [24302](#phase-24302)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0082051282051282 | 975 | Clue absent 474/1027, present 442/975; direction -1. |
| Evaluation rate difference | fail | 0.0022246941045606 | 899 | Clue absent 422/899, present 420/899; direction -1. |
| Matched evaluation difference | fail | 0.0037492864590675 | 1798 | Matched 1798/1798 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0011123470522803 | 899 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 474/1027, present 442/975; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0011123470522803. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24302. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24301

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24299](#phase-24299) · [Earlier phase 21301](../../question_series/browse/vision_erasure.md#phase-21301) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00014037638141853 | 201 | Ordinary brier. N=1763, baseline 0.2499277251, candidate 0.2497873487. |
| Ordinary midpoint, log loss | pass | 0.00028396466034564 | 201 | Ordinary log. N=1763, baseline 0.6930107175, candidate 0.6927267528. |
| Sphere midpoint, Brier loss | pass | 0.0001404428463741 | 201 | Sphere brier. N=1763, baseline 0.2499277388, candidate 0.249787296. |
| Sphere midpoint, log loss | pass | 0.0002840999927417 | 201 | Sphere log. N=1763, baseline 0.6930107453, candidate 0.6927266453. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1763, baseline 0.2499277251, candidate 0.2497873487. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1763, baseline 0.6930107453, candidate 0.6927266453. Score 0.0002840999927417. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24302

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24300](#phase-24300) · [Earlier phase 21302](../../question_series/browse/vision_overlap.md#phase-21302) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.0050670202211e-06 | 975 | Ordinary brier. N=1798, baseline 0.2491107738, candidate 0.2491097687. |
| Ordinary midpoint, log loss | pass | 2.0559181805879e-06 | 975 | Ordinary log. N=1798, baseline 0.691368825, candidate 0.6913667691. |
| Sphere midpoint, Brier loss | pass | 1.0128852708235e-06 | 975 | Sphere brier. N=1798, baseline 0.2491107816, candidate 0.2491097687. |
| Sphere midpoint, log loss | pass | 2.0716705821933e-06 | 975 | Sphere log. N=1798, baseline 0.6913688408, candidate 0.6913667691. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1798, baseline 0.2491107738, candidate 0.2491097687. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1798, baseline 0.6913688408, candidate 0.6913667691. Score 2.0716705821933e-06. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24303

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21303](../../question_series/browse/vision_enrichment.md#phase-21303) · [Earlier phase 21303](../../question_series/browse/vision_enrichment.md#phase-21303) (mixed) · Follow [24304](#phase-24304) / [24305](#phase-24305)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00056108829049273 | 688 | Cross-fitted calibration. N=4037, baseline 0.2501925955, candidate 0.2496315072. |
| Evaluation Brier loss | pass | 6.6044623379613e-05 | 1002 | Evaluation. N=3561, baseline 0.2502483972, candidate 0.2501823526. |
| Evaluation squared angular loss | pass | 0.00052885037627481 | 1002 | Evaluation angular loss. N=3561, baseline 0.6171320227, candidate 0.6166031723. |
| Weakest evaluation block, Brier loss | fail | -0.0015057624998924 | 712 | Four block gains -0.0008367154, -0.001505762, -5.674919e-05, 0.003235685. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2501925955, candidate 0.2496315072. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0008367154, -0.001505762, -5.674919e-05, 0.003235685. Score -0.0015057624998924. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24304 and 24305. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24304

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24303](#phase-24303) · [Earlier phase 21304](../../question_series/browse/vision_compression.md#phase-21304) (mixed) · Follow [24306](#phase-24306)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.030096859636605 | 1010 | Clue absent 501/1010, present 472/1013; direction -1. |
| Evaluation rate difference | fail | -0.0074367583730275 | 884 | Clue absent 458/911, present 451/884; direction -1. |
| Matched evaluation difference | fail | -0.0069057367734038 | 1795 | Matched 1795/1795 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0085679800924845 | 884 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 501/1010, present 472/1013; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0085679800924845. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24306. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24305

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24303](#phase-24303) · [Earlier phase 21305](../../question_series/browse/vision_sphere.md#phase-21305) (four_fail) · Follow [24307](#phase-24307)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.071540713040323 | 1002 | Clue absent 538/1012, present 461/1002; direction -1. |
| Evaluation rate difference | fail | 0.048224548440066 | 870 | Clue absent 442/870, present 412/896; direction -1. |
| Matched evaluation difference | fail | 0.046335892285074 | 1766 | Matched 1766/1766 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.047075123152709 | 870 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 538/1012, present 461/1002; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.047075123152709. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24307. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24306

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24304](#phase-24304) · [Earlier phase 21306](../../question_series/browse/vision_erasure.md#phase-21306) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00019393109698057 | 1005 | Ordinary brier. N=1795, baseline 0.2507113978, candidate 0.2505174667. |
| Ordinary midpoint, log loss | pass | 0.00038871954145092 | 1005 | Ordinary log. N=1795, baseline 0.6945714992, candidate 0.6941827797. |
| Sphere midpoint, Brier loss | pass | 0.00019401948167908 | 1005 | Sphere brier. N=1795, baseline 0.2507115249, candidate 0.2505175054. |
| Sphere midpoint, log loss | pass | 0.00038889682448628 | 1005 | Sphere log. N=1795, baseline 0.694571754, candidate 0.6941828572. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1795, baseline 0.2507113978, candidate 0.2505174667. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1795, baseline 0.694571754, candidate 0.6941828572. Score 0.00038889682448628. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24307

First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24305](#phase-24305) · [Earlier phase 21307](../../question_series/browse/vision_overlap.md#phase-21307) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00048440919408285 | 1002 | Ordinary brier. N=1766, baseline 0.2493344741, candidate 0.2498188833. |
| Ordinary midpoint, log loss | fail | -0.00096944830451018 | 1002 | Ordinary log. N=1766, baseline 0.6918154672, candidate 0.6927849155. |
| Sphere midpoint, Brier loss | fail | -0.00048461616347115 | 1002 | Sphere brier. N=1766, baseline 0.2493342613, candidate 0.2498188775. |
| Sphere midpoint, log loss | fail | -0.00096986317605241 | 1002 | Sphere log. N=1766, baseline 0.6918150406, candidate 0.6927849038. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1766, baseline 0.2493344741, candidate 0.2498188833. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1766, baseline 0.6918150406, candidate 0.6927849038. Score -0.00096986317605241. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24308

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21308](../../question_series/browse/vision_enrichment.md#phase-21308) · [Earlier phase 21308](../../question_series/browse/vision_enrichment.md#phase-21308) (mixed) · Follow [24309](#phase-24309) / [24310](#phase-24310)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00013967790635155 | 702 | Cross-fitted calibration. N=4037, baseline 0.2478846093, candidate 0.2480242872. |
| Evaluation Brier loss | pass | 0.00010607107847668 | 1005 | Evaluation. N=3561, baseline 0.2497728846, candidate 0.2496668135. |
| Evaluation squared angular loss | pass | 0.00019516121820273 | 1005 | Evaluation angular loss. N=3561, baseline 0.6152035883, candidate 0.6150084271. |
| Weakest evaluation block, Brier loss | fail | -0.00016044981334512 | 712 | Four block gains -0.0001604498, 0.0001985146, 0.0003726199, 2.280845e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2478846093, candidate 0.2480242872. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001604498, 0.0001985146, 0.0003726199, 2.280845e-05. Score -0.00016044981334512. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24309 and 24310. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24309

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24308](#phase-24308) · [Earlier phase 21309](../../question_series/browse/vision_compression.md#phase-21309) (mixed) · Follow [24311](#phase-24311)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.01506319092162 | 1005 | Clue absent 438/1005, present 459/1018; direction +1. |
| Evaluation rate difference | fail | 0.047331739304239 | 897 | Clue absent 410/898, present 452/897; direction +1. |
| Matched evaluation difference | fail | 0.047036845054615 | 1795 | Matched 1795/1795 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.046216912102455 | 897 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 438/1005, present 459/1018; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.046216912102455. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24311. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24310

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24308](#phase-24308) · [Earlier phase 21310](../../question_series/browse/vision_sphere.md#phase-21310) (mixed) · Follow [24312](#phase-24312)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.012981634005491 | 1006 | Clue absent 460/1006, present 474/1008; direction +1. |
| Evaluation rate difference | fail | -0.0071548778360407 | 874 | Clue absent 407/874, present 409/892; direction +1. |
| Matched evaluation difference | fail | -0.0083597900666362 | 1766 | Matched 1766/1766 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0082990425957661 | 874 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 460/1006, present 474/1008; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0082990425957661. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24312. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24311

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24309](#phase-24309) · [Earlier phase 21311](../../question_series/browse/vision_erasure.md#phase-21311) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00018153786190955 | 1000 | Ordinary brier. N=1795, baseline 0.2507996599, candidate 0.2509811978. |
| Ordinary midpoint, log loss | fail | -0.00036840916794423 | 1000 | Ordinary log. N=1795, baseline 0.6947648253, candidate 0.6951332344. |
| Sphere midpoint, Brier loss | fail | -0.00018169972346072 | 1000 | Sphere brier. N=1795, baseline 0.2507997746, candidate 0.2509814744. |
| Sphere midpoint, log loss | fail | -0.00036873768627221 | 1000 | Sphere log. N=1795, baseline 0.6947650575, candidate 0.6951337952. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1795, baseline 0.2507996599, candidate 0.2509811978. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1795, baseline 0.6947650575, candidate 0.6951337952. Score -0.00036873768627221. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24312

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24310](#phase-24310) · [Earlier phase 21312](../../question_series/browse/vision_overlap.md#phase-21312) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00015663506893041 | 1002 | Ordinary brier. N=1766, baseline 0.2485974099, candidate 0.2484407748. |
| Ordinary midpoint, log loss | pass | 0.00031493477357958 | 1002 | Ordinary log. N=1766, baseline 0.690339611, candidate 0.6900246762. |
| Sphere midpoint, Brier loss | pass | 0.00015664096647233 | 1002 | Sphere brier. N=1766, baseline 0.2485974081, candidate 0.2484407671. |
| Sphere midpoint, log loss | pass | 0.00031494672894083 | 1002 | Sphere log. N=1766, baseline 0.6903396074, candidate 0.6900246607. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1766, baseline 0.2485974099, candidate 0.2484407748. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1766, baseline 0.6903396074, candidate 0.6900246607. Score 0.00031494672894083. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24313

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21313](../../question_series/browse/vision_enrichment.md#phase-21313) · [Earlier phase 21313](../../question_series/browse/vision_enrichment.md#phase-21313) (four_pass) · Follow [24314](#phase-24314) / [24315](#phase-24315)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00014032243284184 | 687 | Cross-fitted calibration. N=4037, baseline 0.2502070663, candidate 0.2500667438. |
| Evaluation Brier loss | fail | -0.00022978441080626 | 975 | Evaluation. N=3561, baseline 0.2499915319, candidate 0.2502213163. |
| Evaluation squared angular loss | fail | -0.00016186943938568 | 975 | Evaluation angular loss. N=3561, baseline 0.6167147569, candidate 0.6168766263. |
| Weakest evaluation block, Brier loss | fail | -0.00075311310755868 | 712 | Four block gains -0.0001110428, -0.0007531131, 0.0002902963, -0.0006235975. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2502070663, candidate 0.2500667438. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001110428, -0.0007531131, 0.0002902963, -0.0006235975. Score -0.00075311310755868. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24314 and 24315. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24314

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24313](#phase-24313) · [Earlier phase 21314](../../question_series/browse/vision_compression.md#phase-21314) (mixed) · Follow [24316](#phase-24316)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.050754147812971 | 975 | Clue absent 460/975, present 533/1020; direction +1. |
| Evaluation rate difference | fail | 0.016854010783834 | 881 | Clue absent 434/881, present 457/897; direction +1. |
| Matched evaluation difference | fail | 0.016969856836459 | 1778 | Matched 1778/1778 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.015718937004038 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 460/975, present 533/1020; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.015718937004038. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24316. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24315

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24313](#phase-24313) · [Earlier phase 21315](../../question_series/browse/vision_sphere.md#phase-21315) (mixed) · Follow [24317](#phase-24317)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.014319488474558 | 1006 | Clue absent 504/1036, present 475/1006; direction -1. |
| Evaluation rate difference | fail | -0.026372343263225 | 891 | Clue absent 424/891, present 448/892; direction -1. |
| Matched evaluation difference | fail | -0.02557949854041 | 1783 | Matched 1783/1783 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.027494677718893 | 891 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 504/1036, present 475/1006; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.027494677718893. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24317. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24316

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24314](#phase-24314) · [Earlier phase 21316](../../question_series/browse/vision_erasure.md#phase-21316) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00012857849791492 | 194 | Ordinary brier. N=1778, baseline 0.2499583819, candidate 0.2500869604. |
| Ordinary midpoint, log loss | fail | -0.00025742847097177 | 194 | Ordinary log. N=1778, baseline 0.6930639766, candidate 0.6933214051. |
| Sphere midpoint, Brier loss | fail | -0.00012879659197479 | 194 | Sphere brier. N=1778, baseline 0.2499584237, candidate 0.2500872203. |
| Sphere midpoint, log loss | fail | -0.00025786638179126 | 194 | Sphere log. N=1778, baseline 0.6930640604, candidate 0.6933219268. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1778, baseline 0.2499583819, candidate 0.2500869604. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1778, baseline 0.6930640604, candidate 0.6933219268. Score -0.00025786638179126. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24317

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24315](#phase-24315) · [Earlier phase 21317](../../question_series/browse/vision_overlap.md#phase-21317) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00012090595900552 | 197 | Ordinary brier. N=1783, baseline 0.2500810181, candidate 0.2499601122. |
| Ordinary midpoint, log loss | pass | 0.00024225331382288 | 197 | Ordinary log. N=1783, baseline 0.6933098373, candidate 0.6930675839. |
| Sphere midpoint, Brier loss | pass | 0.00012091294595168 | 197 | Sphere brier. N=1783, baseline 0.2500810319, candidate 0.249960119. |
| Sphere midpoint, log loss | pass | 0.00024226731513677 | 197 | Sphere log. N=1783, baseline 0.693309865, candidate 0.6930675976. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1783, baseline 0.2500810181, candidate 0.2499601122. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1783, baseline 0.693309865, candidate 0.6930675976. Score 0.00024226731513677. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24318

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21318](../../question_series/browse/vision_enrichment.md#phase-21318) · [Earlier phase 21318](../../question_series/browse/vision_enrichment.md#phase-21318) (mixed) · Follow [24319](#phase-24319) / [24320](#phase-24320)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00019486525102694 | 687 | Cross-fitted calibration. N=4037, baseline 0.2482359254, candidate 0.2480410601. |
| Evaluation Brier loss | fail | -0.00043372445797232 | 975 | Evaluation. N=3561, baseline 0.2495375109, candidate 0.2499712353. |
| Evaluation squared angular loss | fail | -0.00048732906274351 | 975 | Evaluation angular loss. N=3561, baseline 0.6148923622, candidate 0.6153796913. |
| Weakest evaluation block, Brier loss | fail | -0.0010077033332568 | 712 | Four block gains -5.96108e-05, 7.421821e-05, -0.001007703, -0.0006874174. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2482359254, candidate 0.2480410601. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -5.96108e-05, 7.421821e-05, -0.001007703, -0.0006874174. Score -0.0010077033332568. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24319 and 24320. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24319

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24318](#phase-24318) · [Earlier phase 21319](../../question_series/browse/vision_compression.md#phase-21319) (mixed) · Follow [24321](#phase-24321)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.047797888386124 | 975 | Clue absent 417/975, present 485/1020; direction +1. |
| Evaluation rate difference | fail | 0.0058069716560562 | 881 | Clue absent 429/881, present 442/897; direction +1. |
| Matched evaluation difference | fail | 0.0072303397425631 | 1778 | Matched 1778/1778 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0046718978762605 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 417/975, present 485/1020; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0046718978762605. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24321. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24320

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24318](#phase-24318) · [Earlier phase 21320](../../question_series/browse/vision_sphere.md#phase-21320) (mixed) · Follow [24322](#phase-24322)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.018957682476569 | 1006 | Clue absent 481/1036, present 448/1006; direction -1. |
| Evaluation rate difference | fail | -0.034265172904934 | 891 | Clue absent 388/891, present 419/892; direction -1. |
| Matched evaluation difference | fail | -0.034437884702227 | 1783 | Matched 1783/1783 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.035387507360602 | 891 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 481/1036, present 448/1006; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.035387507360602. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24322. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24321

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24319](#phase-24319) · [Earlier phase 21321](../../question_series/browse/vision_erasure.md#phase-21321) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00046865530162626 | 972 | Ordinary brier. N=1778, baseline 0.2514049311, candidate 0.2518735864. |
| Ordinary midpoint, log loss | fail | -0.00094475562727703 | 972 | Ordinary log. N=1778, baseline 0.6959780559, candidate 0.6969228115. |
| Sphere midpoint, Brier loss | fail | -0.00046838430424662 | 972 | Sphere brier. N=1778, baseline 0.2514060649, candidate 0.2518744492. |
| Sphere midpoint, log loss | fail | -0.00094420867956613 | 972 | Sphere log. N=1778, baseline 0.6959803511, candidate 0.6969245598. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1778, baseline 0.2514049311, candidate 0.2518735864. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1778, baseline 0.6959803511, candidate 0.6969245598. Score -0.00094420867956613. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24322

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24320](#phase-24320) · [Earlier phase 21322](../../question_series/browse/vision_overlap.md#phase-21322) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0001812685383337 | 197 | Ordinary brier. N=1783, baseline 0.2479439228, candidate 0.2477626543. |
| Ordinary midpoint, log loss | pass | 0.00036548312290186 | 197 | Ordinary log. N=1783, baseline 0.6890313678, candidate 0.6886658847. |
| Sphere midpoint, Brier loss | pass | 0.00018127056195644 | 197 | Sphere brier. N=1783, baseline 0.2479439251, candidate 0.2477626546. |
| Sphere midpoint, log loss | pass | 0.00036548750963294 | 197 | Sphere log. N=1783, baseline 0.6890313728, candidate 0.6886658853. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1783, baseline 0.2479439228, candidate 0.2477626543. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1783, baseline 0.6890313728, candidate 0.6886658853. Score 0.00036548750963294. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
