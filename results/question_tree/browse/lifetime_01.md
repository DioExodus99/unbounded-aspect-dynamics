# Identification of ion-pair lifetimes · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24673

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21673](../../question_series/browse/lifetime_enrichment.md#phase-21673) · [Earlier phase 21673](../../question_series/browse/lifetime_enrichment.md#phase-21673) (four_fail) · Follow [24674](#phase-24674) / [24675](#phase-24675)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0073694806239424 | 10 | Cross-fitted calibration. N=500, baseline 0.2306974915, candidate 0.2233280109. |
| Evaluation Brier loss | pass | 0.019654899304777 | 24 | Evaluation. N=500, baseline 0.2239893546, candidate 0.2043344553. |
| Evaluation squared angular loss | pass | 0.040998941567285 | 24 | Evaluation angular loss. N=500, baseline 0.5640775921, candidate 0.5230786505. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.00688384, unscored, 0.02396036, 0.03027323. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2306974915, candidate 0.2233280109. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [true association rate above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.00688384, unscored, 0.02396036, 0.03027323. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24674 and 24675. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24674

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24673](#phase-24673) · [Earlier phase 21674](../../question_series/browse/lifetime_compression.md#phase-21674) (four_fail) · Follow [24676](#phase-24676)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26282051282051 | 24 | Clue absent 4/26, present 10/24; direction +1. |
| Evaluation rate difference | pass | 0.17857142857143 | 22 | Clue absent 0/22, present 5/28; direction +1. |
| Matched evaluation difference | pass | 0.22777777777778 | 50 | Matched 50/50 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13311688311688 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 4/26, present 10/24; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true association rate above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13311688311688. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24676. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24675

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24673](#phase-24673) · [Earlier phase 21675](../../question_series/browse/lifetime_sphere.md#phase-21675) (four_pass) · Follow [24677](#phase-24677)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20619658119658 | 216 | Clue absent 124/234, present 159/216; direction +1. |
| Evaluation rate difference | pass | 0.32647907647908 | 198 | Clue absent 87/198, present 193/252; direction +1. |
| Matched evaluation difference | pass | 0.34876543209877 | 450 | Matched 450/450 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32142857142857 | 198 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 124/234, present 159/216; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true association rate above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32142857142857. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24677. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24676

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24674](#phase-24674) · [Earlier phase 21676](../../question_series/browse/lifetime_erasure.md#phase-21676) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0075866002459321 | 10 | Ordinary brier. N=50, baseline 0.1213888874, candidate 0.1138022871. |
| Ordinary midpoint, log loss | pass | 0.018052559159495 | 10 | Ordinary log. N=50, baseline 0.4164879144, candidate 0.3984353553. |
| Sphere midpoint, Brier loss | pass | 0.0077643131120296 | 10 | Sphere brier. N=50, baseline 0.1205458877, candidate 0.1127815746. |
| Sphere midpoint, log loss | pass | 0.019191149828225 | 10 | Sphere log. N=50, baseline 0.4142640478, candidate 0.395072898. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=50, baseline 0.1213888874, candidate 0.1138022871. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [true association rate above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=50, baseline 0.4142640478, candidate 0.395072898. Score 0.019191149828225. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24677

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24675](#phase-24675) · [Earlier phase 21677](../../question_series/browse/lifetime_overlap.md#phase-21677) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.7061722609527e-06 | 90 | Ordinary brier. N=450, baseline 0.2213548308, candidate 0.221363537. |
| Ordinary midpoint, log loss | pass | 0.00055420502940662 | 90 | Ordinary log. N=450, baseline 0.6334954299, candidate 0.6329412249. |
| Sphere midpoint, Brier loss | pass | 0.00017826112387925 | 90 | Sphere brier. N=450, baseline 0.2212918504, candidate 0.2211135893. |
| Sphere midpoint, log loss | pass | 0.0010375873451334 | 90 | Sphere log. N=450, baseline 0.6333375564, candidate 0.6322999691. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=450, baseline 0.2213548308, candidate 0.221363537. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [true association rate above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=450, baseline 0.6333375564, candidate 0.6322999691. Score 0.0010375873451334. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 24678

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21678](../../question_series/browse/lifetime_enrichment.md#phase-21678) · [Earlier phase 21678](../../question_series/browse/lifetime_enrichment.md#phase-21678) (four_pass) · Follow [24679](#phase-24679) / [24680](#phase-24680)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00605014520475 | 8 | Cross-fitted calibration. N=500, baseline 0.176940248, candidate 0.1708901028. |
| Evaluation Brier loss | fail | -4.4859352952925e-05 | 24 | Evaluation. N=500, baseline 0.1793328842, candidate 0.1793777436. |
| Evaluation squared angular loss | pass | 0.0026445188655074 | 24 | Evaluation angular loss. N=500, baseline 0.45754947, candidate 0.4549049511. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.002810464, unscored, -0.003326488, -0.001259369. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.176940248, candidate 0.1708901028. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [true rotation time above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.002810464, unscored, -0.003326488, -0.001259369. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24679 and 24680. |

Ordinary decision code 32. Equivalent UAD sphere point (0.48979591836735, 0.81632653061224, -0.30612244897959).

## Phase 24679

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24678](#phase-24678) · [Earlier phase 21679](../../question_series/browse/lifetime_compression.md#phase-21679) (four_fail) · Follow [24681](#phase-24681)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.51282051282051 | 24 | Clue absent 4/26, present 16/24; direction +1. |
| Evaluation rate difference | pass | 0.26948051948052 | 22 | Clue absent 9/22, present 19/28; direction +1. |
| Matched evaluation difference | pass | 0.3 | 50 | Matched 50/50 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22402597402597 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 4/26, present 16/24; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true rotation time above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22402597402597. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24681. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24680

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24678](#phase-24678) · [Earlier phase 21680](../../question_series/browse/lifetime_sphere.md#phase-21680) (mixed) · Follow [24682](#phase-24682)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.032051282051282 | 216 | Clue absent 53/234, present 42/216; direction -1. |
| Evaluation rate difference | fail | -0.10533910533911 | 198 | Clue absent 31/198, present 66/252; direction -1. |
| Matched evaluation difference | fail | -0.14074074074074 | 450 | Matched 450/450 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.11038961038961 | 198 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 53/234, present 42/216; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true rotation time above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.11038961038961. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24682. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24681

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24679](#phase-24679) · [Earlier phase 21681](../../question_series/browse/lifetime_erasure.md#phase-21681) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 24 | Ordinary brier. N=50, baseline 0.2475555494, candidate 0.2475555494. |
| Ordinary midpoint, log loss | fail | 0 | 24 | Ordinary log. N=50, baseline 0.6901867306, candidate 0.6901867306. |
| Sphere midpoint, Brier loss | fail | 0 | 24 | Sphere brier. N=50, baseline 0.248267739, candidate 0.248267739. |
| Sphere midpoint, log loss | fail | 0 | 24 | Sphere log. N=50, baseline 0.6920363748, candidate 0.6920363748. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=50, baseline 0.2475555494, candidate 0.2475555494. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [true rotation time above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=50, baseline 0.6920363748, candidate 0.6920363748. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24682

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24680](#phase-24680) · [Earlier phase 21682](../../question_series/browse/lifetime_overlap.md#phase-21682) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0020516572631209 | 100 | Ordinary brier. N=450, baseline 0.170001866, candidate 0.1679502088. |
| Ordinary midpoint, log loss | pass | 0.00631708426033 | 100 | Ordinary log. N=450, baseline 0.5239561826, candidate 0.5176390984. |
| Sphere midpoint, Brier loss | pass | 0.0020657540059159 | 100 | Sphere brier. N=450, baseline 0.1700027494, candidate 0.1679369954. |
| Sphere midpoint, log loss | pass | 0.0063708475728251 | 100 | Sphere log. N=450, baseline 0.5239593786, candidate 0.517588531. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=450, baseline 0.170001866, candidate 0.1679502088. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a biased equilibrium input]. Third clue [true rotation time above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=450, baseline 0.5239593786, candidate 0.517588531. Score 0.0063708475728251. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24683

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21683](../../question_series/browse/lifetime_enrichment.md#phase-21683) · [Earlier phase 21683](../../question_series/browse/lifetime_enrichment.md#phase-21683) (four_pass) · Follow [24684](#phase-24684) / [24685](#phase-24685)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044191067730059 | 12 | Cross-fitted calibration. N=500, baseline 0.2344953241, candidate 0.1903042563. |
| Evaluation Brier loss | pass | 0.061372658495174 | 24 | Evaluation. N=500, baseline 0.2461335058, candidate 0.1847608473. |
| Evaluation squared angular loss | pass | 0.12739158770091 | 24 | Evaluation angular loss. N=500, baseline 0.6003205631, candidate 0.4729289754. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06842541, unscored, 0.06196488, 0.0540238. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2344953241, candidate 0.1903042563. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06842541, unscored, 0.06196488, 0.0540238. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24684 and 24685. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24684

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24683](#phase-24683) · [Earlier phase 21684](../../question_series/browse/lifetime_compression.md#phase-21684) (four_fail) · Follow [24686](#phase-24686)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.57291666666667 | 24 | Clue absent 83/96, present 7/24; direction -1. |
| Evaluation rate difference | pass | 0.75892857142857 | 28 | Clue absent 89/112, present 1/28; direction -1. |
| Matched evaluation difference | pass | 0.77380952380952 | 112 | Matched 112/140 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.72321428571429 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 83/96, present 7/24; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.72321428571429. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24686. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24685

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24683](#phase-24683) · [Earlier phase 21685](../../question_series/browse/lifetime_sphere.md#phase-21685) (mixed) · Follow [24687](#phase-24687)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.51644736842105 | 76 | Clue absent 197/304, present 10/76; direction -1. |
| Evaluation rate difference | pass | 0.57291666666667 | 72 | Clue absent 189/288, present 6/72; direction -1. |
| Matched evaluation difference | pass | 0.5787037037037 | 288 | Matched 288/360 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55902777777778 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 197/304, present 10/76; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55902777777778. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24687. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24686

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24684](#phase-24684) · [Earlier phase 21686](../../question_series/browse/lifetime_erasure.md#phase-21686) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00037631617030603 | 24 | Ordinary brier. N=140, baseline 0.1851901947, candidate 0.1848138785. |
| Ordinary midpoint, log loss | pass | 0.0011571215619105 | 24 | Ordinary log. N=140, baseline 0.5541982631, candidate 0.5530411415. |
| Sphere midpoint, Brier loss | pass | 0.00041256751673349 | 24 | Sphere brier. N=140, baseline 0.1858057124, candidate 0.1853931449. |
| Sphere midpoint, log loss | pass | 0.0012762660775656 | 24 | Sphere log. N=140, baseline 0.5555009615, candidate 0.5542246954. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=140, baseline 0.1851901947, candidate 0.1848138785. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=140, baseline 0.5555009615, candidate 0.5542246954. Score 0.0012762660775656. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24687

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24685](#phase-24685) · [Earlier phase 21687](../../question_series/browse/lifetime_overlap.md#phase-21687) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.014626909639606 | 34 | Ordinary brier. N=360, baseline 0.2118689189, candidate 0.1972420093. |
| Ordinary midpoint, log loss | pass | 0.031112507344563 | 34 | Ordinary log. N=360, baseline 0.6151932388, candidate 0.5840807314. |
| Sphere midpoint, Brier loss | pass | 0.015601301886193 | 34 | Sphere brier. N=360, baseline 0.2100508256, candidate 0.1944495237. |
| Sphere midpoint, log loss | pass | 0.033504319197665 | 34 | Sphere log. N=360, baseline 0.6111008364, candidate 0.5775965172. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=360, baseline 0.2118689189, candidate 0.1972420093. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=360, baseline 0.6111008364, candidate 0.5775965172. Score 0.033504319197665. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24688

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21688](../../question_series/browse/lifetime_enrichment.md#phase-21688) · [Earlier phase 21688](../../question_series/browse/lifetime_enrichment.md#phase-21688) (four_fail) · Follow [24689](#phase-24689) / [24690](#phase-24690)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.032057185634753 | 12 | Cross-fitted calibration. N=500, baseline 0.179042215, candidate 0.1469850294. |
| Evaluation Brier loss | pass | 0.030725392504156 | 24 | Evaluation. N=500, baseline 0.1864345605, candidate 0.155709168. |
| Evaluation squared angular loss | pass | 0.077650571255422 | 24 | Evaluation angular loss. N=500, baseline 0.4701794265, candidate 0.3925288552. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02606509, unscored, 0.0284976, 0.03649959. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.179042215, candidate 0.1469850294. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02606509, unscored, 0.0284976, 0.03649959. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24689 and 24690. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24689

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24688](#phase-24688) · [Earlier phase 21689](../../question_series/browse/lifetime_compression.md#phase-21689) (four_fail) · Follow [24691](#phase-24691)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.61458333333333 | 24 | Clue absent 5/96, present 16/24; direction +1. |
| Evaluation rate difference | pass | 0.61607142857143 | 28 | Clue absent 7/112, present 19/28; direction +1. |
| Matched evaluation difference | pass | 0.60714285714286 | 112 | Matched 112/140 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.58035714285714 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 5/96, present 16/24; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.58035714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24691. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24690

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24688](#phase-24688) · [Earlier phase 21690](../../question_series/browse/lifetime_sphere.md#phase-21690) (four_pass) · Follow [24692](#phase-24692)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.41447368421053 | 76 | Clue absent 50/304, present 44/76; direction +1. |
| Evaluation rate difference | pass | 0.35069444444444 | 72 | Clue absent 59/288, present 40/72; direction +1. |
| Matched evaluation difference | pass | 0.34722222222222 | 288 | Matched 288/360 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33680555555556 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 50/304, present 44/76; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33680555555556. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24692. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24691

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24689](#phase-24689) · [Earlier phase 21691](../../question_series/browse/lifetime_erasure.md#phase-21691) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00019369256745207 | 24 | Ordinary brier. N=140, baseline 0.1063823252, candidate 0.1065760178. |
| Ordinary midpoint, log loss | fail | -0.00092836439407101 | 24 | Ordinary log. N=140, baseline 0.3536800365, candidate 0.3546084009. |
| Sphere midpoint, Brier loss | fail | -0.00022491034650497 | 24 | Sphere brier. N=140, baseline 0.1070558704, candidate 0.1072807807. |
| Sphere midpoint, log loss | fail | -0.0011367463320619 | 24 | Sphere log. N=140, baseline 0.3533220599, candidate 0.3544588062. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=140, baseline 0.1063823252, candidate 0.1065760178. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=140, baseline 0.3533220599, candidate 0.3544588062. Score -0.0011367463320619. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24692

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24690](#phase-24690) · [Earlier phase 21692](../../question_series/browse/lifetime_overlap.md#phase-21692) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 2.0804052561135e-05 | 76 | Ordinary brier. N=360, baseline 0.1837659017, candidate 0.1837450977. |
| Ordinary midpoint, log loss | pass | 6.5119399733304e-05 | 76 | Ordinary log. N=360, baseline 0.5512765336, candidate 0.5512114142. |
| Sphere midpoint, Brier loss | pass | 1.7735809339642e-05 | 76 | Sphere brier. N=360, baseline 0.1840744569, candidate 0.1840567211. |
| Sphere midpoint, log loss | pass | 5.453849179371e-05 | 76 | Sphere log. N=360, baseline 0.55191133, candidate 0.5518567915. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=360, baseline 0.1837659017, candidate 0.1837450977. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=360, baseline 0.55191133, candidate 0.5518567915. Score 5.453849179371e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24693

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21693](../../question_series/browse/lifetime_enrichment.md#phase-21693) · [Earlier phase 21693](../../question_series/browse/lifetime_enrichment.md#phase-21693) (four_pass) · Follow [24694](#phase-24694) / [24695](#phase-24695)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.043965679456235 | 10 | Cross-fitted calibration. N=500, baseline 0.2210357192, candidate 0.1770700398. |
| Evaluation Brier loss | pass | 0.061003331621559 | 24 | Evaluation. N=500, baseline 0.2285846779, candidate 0.1675813463. |
| Evaluation squared angular loss | pass | 0.13410317041336 | 24 | Evaluation angular loss. N=500, baseline 0.562176802, candidate 0.4280736315. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06837014, unscored, 0.06089369, 0.05369134. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2210357192, candidate 0.1770700398. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06837014, unscored, 0.06089369, 0.05369134. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24694 and 24695. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24694

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24693](#phase-24693) · [Earlier phase 21694](../../question_series/browse/lifetime_compression.md#phase-21694) (four_fail) · Follow [24696](#phase-24696)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.54166666666667 | 24 | Clue absent 92/96, present 10/24; direction -1. |
| Evaluation rate difference | pass | 0.75892857142857 | 28 | Clue absent 105/112, present 5/28; direction -1. |
| Matched evaluation difference | pass | 0.75 | 112 | Matched 112/140 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.72321428571429 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 92/96, present 10/24; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.72321428571429. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24696. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24695

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24693](#phase-24693) · [Earlier phase 21695](../../question_series/browse/lifetime_sphere.md#phase-21695) (four_pass) · Follow [24697](#phase-24697)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.52631578947368 | 76 | Clue absent 188/304, present 7/76; direction -1. |
| Evaluation rate difference | pass | 0.57291666666667 | 72 | Clue absent 173/288, present 2/72; direction -1. |
| Matched evaluation difference | pass | 0.58796296296296 | 288 | Matched 288/360 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55902777777778 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 188/304, present 7/76; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55902777777778. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24697. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24696

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24694](#phase-24694) · [Earlier phase 21696](../../question_series/browse/lifetime_erasure.md#phase-21696) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.005318481694247 | 10 | Ordinary brier. N=140, baseline 0.1187171435, candidate 0.1133986618. |
| Ordinary midpoint, log loss | pass | 0.011717251645905 | 10 | Ordinary log. N=140, baseline 0.3752580927, candidate 0.363540841. |
| Sphere midpoint, Brier loss | pass | 0.0059947047595121 | 10 | Sphere brier. N=140, baseline 0.1212677659, candidate 0.1152730612. |
| Sphere midpoint, log loss | pass | 0.014799345085383 | 10 | Sphere log. N=140, baseline 0.3794709576, candidate 0.3646716125. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=140, baseline 0.1187171435, candidate 0.1133986618. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=140, baseline 0.3794709576, candidate 0.3646716125. Score 0.014799345085383. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24697

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24695](#phase-24695) · [Earlier phase 21697](../../question_series/browse/lifetime_overlap.md#phase-21697) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00052862516500324 | 76 | Ordinary brier. N=360, baseline 0.2136758726, candidate 0.2131472474. |
| Ordinary midpoint, log loss | pass | 0.0010848245573778 | 76 | Ordinary log. N=360, baseline 0.6176182892, candidate 0.6165334646. |
| Sphere midpoint, Brier loss | pass | 0.00053896510429219 | 76 | Sphere brier. N=360, baseline 0.2110114888, candidate 0.2104725237. |
| Sphere midpoint, log loss | pass | 0.001106358893198 | 76 | Sphere log. N=360, baseline 0.6111920458, candidate 0.6100856869. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=360, baseline 0.2136758726, candidate 0.2131472474. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=360, baseline 0.6111920458, candidate 0.6100856869. Score 0.001106358893198. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24698

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21698](../../question_series/browse/lifetime_enrichment.md#phase-21698) · [Earlier phase 21698](../../question_series/browse/lifetime_enrichment.md#phase-21698) (four_fail) · Follow [24699](#phase-24699) / [24700](#phase-24700)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.031965154607743 | 10 | Cross-fitted calibration. N=500, baseline 0.1735489585, candidate 0.1415838039. |
| Evaluation Brier loss | pass | 0.028681710302406 | 24 | Evaluation. N=500, baseline 0.178874958, candidate 0.1501932477. |
| Evaluation squared angular loss | pass | 0.076518991331975 | 24 | Evaluation angular loss. N=500, baseline 0.4496154853, candidate 0.3730964939. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02221373, unscored, 0.02498159, 0.03699975. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1735489585, candidate 0.1415838039. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02221373, unscored, 0.02498159, 0.03699975. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24699 and 24700. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24699

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24698](#phase-24698) · [Earlier phase 21699](../../question_series/browse/lifetime_compression.md#phase-21699) (four_fail) · Follow [24701](#phase-24701)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.45833333333333 | 24 | Clue absent 0/96, present 11/24; direction +1. |
| Evaluation rate difference | pass | 0.46428571428571 | 28 | Clue absent 0/112, present 13/28; direction +1. |
| Matched evaluation difference | pass | 0.46428571428571 | 112 | Matched 112/140 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42857142857143 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/96, present 11/24; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42857142857143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24701. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24700

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24698](#phase-24698) · [Earlier phase 21700](../../question_series/browse/lifetime_sphere.md#phase-21700) (four_pass) · Follow [24702](#phase-24702)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.46381578947368 | 76 | Clue absent 55/304, present 49/76; direction +1. |
| Evaluation rate difference | pass | 0.40972222222222 | 72 | Clue absent 66/288, present 46/72; direction +1. |
| Matched evaluation difference | pass | 0.40277777777778 | 288 | Matched 288/360 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39583333333333 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 55/304, present 49/76; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39583333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24702. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24701

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24699](#phase-24699) · [Earlier phase 21701](../../question_series/browse/lifetime_erasure.md#phase-21701) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0094913002698339 | 10 | Ordinary brier. N=140, baseline 0.05872898111, candidate 0.04923768084. |
| Ordinary midpoint, log loss | pass | 0.021495218228448 | 10 | Ordinary log. N=140, baseline 0.194975546, candidate 0.1734803278. |
| Sphere midpoint, Brier loss | pass | 0.0087662873067549 | 10 | Sphere brier. N=140, baseline 0.0595779387, candidate 0.0508116514. |
| Sphere midpoint, log loss | pass | 0.018440535000601 | 10 | Sphere log. N=140, baseline 0.1882932486, candidate 0.1698527136. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=140, baseline 0.05872898111, candidate 0.04923768084. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=140, baseline 0.1882932486, candidate 0.1698527136. Score 0.018440535000601. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24702

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24700](#phase-24700) · [Earlier phase 21702](../../question_series/browse/lifetime_overlap.md#phase-21702) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0035313592252453 | 34 | Ordinary brier. N=360, baseline 0.1939654394, candidate 0.1904340801. |
| Ordinary midpoint, log loss | pass | 0.0057056059122796 | 34 | Ordinary log. N=360, baseline 0.5745490668, candidate 0.5688434608. |
| Sphere midpoint, Brier loss | pass | 0.0041588539114016 | 34 | Sphere brier. N=360, baseline 0.1942008184, candidate 0.1900419645. |
| Sphere midpoint, log loss | pass | 0.0067974692134295 | 34 | Sphere log. N=360, baseline 0.5750275143, candidate 0.5682300451. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=360, baseline 0.1939654394, candidate 0.1904340801. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=360, baseline 0.5750275143, candidate 0.5682300451. Score 0.0067974692134295. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24703

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21703](../../question_series/browse/lifetime_enrichment.md#phase-21703) · [Earlier phase 21703](../../question_series/browse/lifetime_enrichment.md#phase-21703) (four_pass) · Follow [24704](#phase-24704) / [24705](#phase-24705)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.039038928312223 | 20 | Cross-fitted calibration. N=500, baseline 0.2310406121, candidate 0.1920016838. |
| Evaluation Brier loss | pass | 0.056350299202312 | 50 | Evaluation. N=500, baseline 0.2416147392, candidate 0.18526444. |
| Evaluation squared angular loss | pass | 0.11501742136982 | 50 | Evaluation angular loss. N=500, baseline 0.5928408127, candidate 0.4778233913. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06264265, unscored, 0.05544446, 0.05051086. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2310406121, candidate 0.1920016838. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06264265, unscored, 0.05544446, 0.05051086. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24704 and 24705. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24704

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24703](#phase-24703) · [Earlier phase 21704](../../question_series/browse/lifetime_compression.md#phase-21704) (four_fail) · Follow [24706](#phase-24706)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24706. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24705

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24703](#phase-24703) · [Earlier phase 21705](../../question_series/browse/lifetime_sphere.md#phase-21705) (four_pass) · Follow [24707](#phase-24707)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.50142857142857 | 100 | Clue absent 235/350, present 17/100; direction -1. |
| Evaluation rate difference | pass | 0.61285714285714 | 100 | Clue absent 239/350, present 7/100; direction -1. |
| Matched evaluation difference | pass | 0.61285714285714 | 450 | Matched 450/450 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.60285714285714 | 100 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 235/350, present 17/100; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.60285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24707. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24706

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24704](#phase-24704) · [Earlier phase 21706](../../question_series/browse/lifetime_erasure.md#phase-21706) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0030126778589432 | 24 | Ordinary brier. N=50, baseline 0.1841791619, candidate 0.181166484. |
| Ordinary midpoint, log loss | pass | 0.011252411389276 | 24 | Ordinary log. N=50, baseline 0.5789654382, candidate 0.5677130268. |
| Sphere midpoint, Brier loss | pass | 0.002608269573886 | 24 | Sphere brier. N=50, baseline 0.1841791619, candidate 0.1815708923. |
| Sphere midpoint, log loss | pass | 0.009138132292089 | 24 | Sphere log. N=50, baseline 0.5789654382, candidate 0.5698273059. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=50, baseline 0.1841791619, candidate 0.181166484. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=50, baseline 0.5789654382, candidate 0.5698273059. Score 0.009138132292089. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24707

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24705](#phase-24705) · [Earlier phase 21707](../../question_series/browse/lifetime_overlap.md#phase-21707) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.014618224584125 | 48 | Ordinary brier. N=450, baseline 0.2059885438, candidate 0.1913703192. |
| Ordinary midpoint, log loss | pass | 0.031665750401727 | 48 | Ordinary log. N=450, baseline 0.6035226251, candidate 0.5718568747. |
| Sphere midpoint, Brier loss | pass | 0.015567159433387 | 48 | Sphere brier. N=450, baseline 0.204303091, candidate 0.1887359315. |
| Sphere midpoint, log loss | pass | 0.033943077694204 | 48 | Sphere log. N=450, baseline 0.5998708434, candidate 0.5659277657. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=450, baseline 0.2059885438, candidate 0.1913703192. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=450, baseline 0.5998708434, candidate 0.5659277657. Score 0.033943077694204. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24708

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21708](../../question_series/browse/lifetime_enrichment.md#phase-21708) · [Earlier phase 21708](../../question_series/browse/lifetime_enrichment.md#phase-21708) (four_fail) · Follow [24709](#phase-24709) / [24710](#phase-24710)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028778455101498 | 20 | Cross-fitted calibration. N=500, baseline 0.174428884, candidate 0.1456504289. |
| Evaluation Brier loss | pass | 0.025182909814341 | 50 | Evaluation. N=500, baseline 0.1820539167, candidate 0.1568710069. |
| Evaluation squared angular loss | pass | 0.061560155156278 | 50 | Evaluation angular loss. N=500, baseline 0.4582823542, candidate 0.3967221991. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.01867474, unscored, 0.02064685, 0.03395911. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.174428884, candidate 0.1456504289. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.01867474, unscored, 0.02064685, 0.03395911. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24709 and 24710. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24709

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24708](#phase-24708) · [Earlier phase 21709](../../question_series/browse/lifetime_compression.md#phase-21709) (four_fail) · Follow [24711](#phase-24711)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24711. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24710

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24708](#phase-24708) · [Earlier phase 21710](../../question_series/browse/lifetime_sphere.md#phase-21710) (four_pass) · Follow [24712](#phase-24712)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.44571428571429 | 100 | Clue absent 54/350, present 60/100; direction +1. |
| Evaluation rate difference | pass | 0.40428571428571 | 100 | Clue absent 65/350, present 59/100; direction +1. |
| Matched evaluation difference | pass | 0.40428571428571 | 450 | Matched 450/450 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39428571428571 | 100 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 54/350, present 60/100; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39428571428571. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24712. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24711

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24709](#phase-24709) · [Earlier phase 21711](../../question_series/browse/lifetime_erasure.md#phase-21711) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00010488737000488 | 24 | Ordinary brier. N=50, baseline 0.01968858131, candidate 0.01958369394. |
| Ordinary midpoint, log loss | pass | 0.0022595953855554 | 24 | Ordinary log. N=50, baseline 0.09978311438, candidate 0.09752351899. |
| Sphere midpoint, Brier loss | pass | 0.00012333669397396 | 24 | Sphere brier. N=50, baseline 0.01968858131, candidate 0.01956524462. |
| Sphere midpoint, log loss | pass | 0.0025403618014627 | 24 | Sphere log. N=50, baseline 0.09978311438, candidate 0.09724275258. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=50, baseline 0.01968858131, candidate 0.01958369394. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=50, baseline 0.09978311438, candidate 0.09724275258. Score 0.0025403618014627. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24712

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24710](#phase-24710) · [Earlier phase 21712](../../question_series/browse/lifetime_overlap.md#phase-21712) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0051707897760434 | 48 | Ordinary brier. N=450, baseline 0.1775957842, candidate 0.1724249944. |
| Ordinary midpoint, log loss | pass | 0.0091477648930881 | 48 | Ordinary log. N=450, baseline 0.5365550835, candidate 0.5274073187. |
| Sphere midpoint, Brier loss | pass | 0.005540869402967 | 48 | Sphere brier. N=450, baseline 0.1778989431, candidate 0.1723580737. |
| Sphere midpoint, log loss | pass | 0.0096632980893191 | 48 | Sphere log. N=450, baseline 0.5371113358, candidate 0.5274480377. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=450, baseline 0.1775957842, candidate 0.1724249944. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=450, baseline 0.5371113358, candidate 0.5274480377. Score 0.0096632980893191. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24713

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21713](../../question_series/browse/lifetime_enrichment.md#phase-21713) · [Earlier phase 21713](../../question_series/browse/lifetime_enrichment.md#phase-21713) (four_fail) · Follow [24714](#phase-24714) / [24715](#phase-24715)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.020672430575722 | 12 | Cross-fitted calibration. N=500, baseline 0.2240456006, candidate 0.20337317. |
| Evaluation Brier loss | pass | 0.0033010439046439 | 24 | Evaluation. N=500, baseline 0.2118978729, candidate 0.208596829. |
| Evaluation squared angular loss | pass | 0.018055551393447 | 24 | Evaluation angular loss. N=500, baseline 0.5391185655, candidate 0.5210630141. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.0006474663, unscored, 0.01771767, 4.123881e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2240456006, candidate 0.20337317. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.0006474663, unscored, 0.01771767, 4.123881e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24714 and 24715. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24714

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24713](#phase-24713) · [Earlier phase 21714](../../question_series/browse/lifetime_compression.md#phase-21714) (four_fail) · Follow [24716](#phase-24716)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20833333333333 | 24 | Clue absent 2/24, present 7/24; direction +1. |
| Evaluation rate difference | fail | 0 | 28 | Clue absent 1/28, present 1/28; direction +1. |
| Matched evaluation difference | fail | 0 | 56 | Matched 56/56 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.035714285714286 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/24, present 7/24; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.035714285714286. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24716. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24715

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24713](#phase-24713) · [Earlier phase 21715](../../question_series/browse/lifetime_sphere.md#phase-21715) (four_pass) · Follow [24717](#phase-24717)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.30088495575221 | 226 | Clue absent 110/226, present 178/226; direction +1. |
| Evaluation rate difference | pass | 0.18468468468468 | 222 | Clue absent 121/222, present 162/222; direction +1. |
| Matched evaluation difference | pass | 0.18468468468468 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18018018018018 | 222 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 110/226, present 178/226; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18018018018018. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24717. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24716

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24714](#phase-24714) · [Earlier phase 21716](../../question_series/browse/lifetime_erasure.md#phase-21716) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 24 | Ordinary brier. N=56, baseline 0.06293211162, candidate 0.06293211162. |
| Ordinary midpoint, log loss | fail | 0 | 24 | Ordinary log. N=56, baseline 0.2725845923, candidate 0.2725845923. |
| Sphere midpoint, Brier loss | fail | 0 | 24 | Sphere brier. N=56, baseline 0.06217134513, candidate 0.06217134513. |
| Sphere midpoint, log loss | fail | 0 | 24 | Sphere log. N=56, baseline 0.2700668322, candidate 0.2700668322. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.06293211162, candidate 0.06293211162. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=56, baseline 0.2700668322, candidate 0.2700668322. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24717

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24715](#phase-24715) · [Earlier phase 21717](../../question_series/browse/lifetime_overlap.md#phase-21717) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.01909682642165 | 106 | Ordinary brier. N=444, baseline 0.2229026391, candidate 0.2038058127. |
| Ordinary midpoint, log loss | pass | 0.043311010089229 | 106 | Ordinary log. N=444, baseline 0.6369960973, candidate 0.5936850872. |
| Sphere midpoint, Brier loss | pass | 0.020160145227625 | 106 | Sphere brier. N=444, baseline 0.2228657273, candidate 0.2027055821. |
| Sphere midpoint, log loss | pass | 0.046519534988272 | 106 | Sphere log. N=444, baseline 0.6369008132, candidate 0.5903812782. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.2229026391, candidate 0.2038058127. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.6369008132, candidate 0.5903812782. Score 0.046519534988272. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24718

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21718](../../question_series/browse/lifetime_enrichment.md#phase-21718) · [Earlier phase 21718](../../question_series/browse/lifetime_enrichment.md#phase-21718) (four_pass) · Follow [24719](#phase-24719) / [24720](#phase-24720)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0071312587472363 | 12 | Cross-fitted calibration. N=500, baseline 0.1443327566, candidate 0.1372014979. |
| Evaluation Brier loss | pass | 0.0045769195942016 | 24 | Evaluation. N=500, baseline 0.1563345593, candidate 0.1517576397. |
| Evaluation squared angular loss | pass | 0.01439078026428 | 24 | Evaluation angular loss. N=500, baseline 0.4013730373, candidate 0.386982257. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.006982277, unscored, 0.01285841, -0.001969183. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1443327566, candidate 0.1372014979. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.006982277, unscored, 0.01285841, -0.001969183. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24719 and 24720. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24719

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24718](#phase-24718) · [Earlier phase 21719](../../question_series/browse/lifetime_compression.md#phase-21719) (four_fail) · Follow [24721](#phase-24721)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25 | 24 | Clue absent 22/24, present 16/24; direction -1. |
| Evaluation rate difference | pass | 0.14285714285714 | 28 | Clue absent 23/28, present 19/28; direction -1. |
| Matched evaluation difference | pass | 0.14285714285714 | 56 | Matched 56/56 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10714285714286 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 22/24, present 16/24; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10714285714286. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24721. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24720

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24718](#phase-24718) · [Earlier phase 21720](../../question_series/browse/lifetime_sphere.md#phase-21720) (four_pass) · Follow [24722](#phase-24722)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16371681415929 | 226 | Clue absent 57/226, present 20/226; direction -1. |
| Evaluation rate difference | pass | 0.13963963963964 | 222 | Clue absent 57/222, present 26/222; direction -1. |
| Matched evaluation difference | pass | 0.13963963963964 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13513513513514 | 222 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 57/226, present 20/226; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13513513513514. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24722. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24721

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24719](#phase-24719) · [Earlier phase 21721](../../question_series/browse/lifetime_erasure.md#phase-21721) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 24 | Ordinary brier. N=56, baseline 0.1836081633, candidate 0.1836081633. |
| Ordinary midpoint, log loss | fail | 0 | 24 | Ordinary log. N=56, baseline 0.5517921149, candidate 0.5517921149. |
| Sphere midpoint, Brier loss | fail | 0 | 24 | Sphere brier. N=56, baseline 0.1838141737, candidate 0.1838141737. |
| Sphere midpoint, log loss | fail | 0 | 24 | Sphere log. N=56, baseline 0.5524449484, candidate 0.5524449484. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.1836081633, candidate 0.1836081633. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=56, baseline 0.5524449484, candidate 0.5524449484. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24722

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24720](#phase-24720) · [Earlier phase 21722](../../question_series/browse/lifetime_overlap.md#phase-21722) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00050241227611791 | 50 | Ordinary brier. N=444, baseline 0.1482018633, candidate 0.147699451. |
| Ordinary midpoint, log loss | pass | 0.0027763897844812 | 50 | Ordinary log. N=444, baseline 0.4686413162, candidate 0.4658649265. |
| Sphere midpoint, Brier loss | pass | 0.0006957825953455 | 50 | Sphere brier. N=444, baseline 0.1482352887, candidate 0.1475395061. |
| Sphere midpoint, log loss | pass | 0.003938870079123 | 50 | Sphere log. N=444, baseline 0.4686935437, candidate 0.4647546736. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.1482018633, candidate 0.147699451. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.4686935437, candidate 0.4647546736. Score 0.003938870079123. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
