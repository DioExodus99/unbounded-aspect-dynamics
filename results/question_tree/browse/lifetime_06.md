# Identification of ion-pair lifetimes · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24923

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21923](../../question_series/browse/lifetime_enrichment.md#phase-21923) · [Earlier phase 21923](../../question_series/browse/lifetime_enrichment.md#phase-21923) (mixed) · Follow [24924](#phase-24924) / [24925](#phase-24925)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.045014002323577 | 16 | Cross-fitted calibration. N=500, baseline 0.2415469077, candidate 0.1965329053. |
| Evaluation Brier loss | pass | 0.060777301609151 | 48 | Evaluation. N=500, baseline 0.2460348867, candidate 0.1852575851. |
| Evaluation squared angular loss | pass | 0.12488249168636 | 48 | Evaluation angular loss. N=500, baseline 0.6054003098, candidate 0.4805178182. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06789485, unscored, 0.06077707, 0.05365987. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2415469077, candidate 0.1965329053. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06789485, unscored, 0.06077707, 0.05365987. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24924 and 24925. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24924

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24923](#phase-24923) · [Earlier phase 21924](../../question_series/browse/lifetime_compression.md#phase-21924) (mixed) · Follow [24926](#phase-24926)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.52168367346939 | 48 | Clue absent 139/196, present 9/48; direction -1. |
| Evaluation rate difference | pass | 0.66711590296496 | 56 | Clue absent 149/212, present 2/56; direction -1. |
| Matched evaluation difference | pass | 0.67870429421769 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.64925876010782 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 139/196, present 9/48; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.64925876010782. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24926. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24925

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24923](#phase-24923) · [Earlier phase 21925](../../question_series/browse/lifetime_sphere.md#phase-21925) (mixed) · Follow [24927](#phase-24927)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.53733031674208 | 52 | Clue absent 141/204, present 8/52; direction -1. |
| Evaluation rate difference | pass | 0.57253384912959 | 44 | Clue absent 129/188, present 5/44; direction -1. |
| Matched evaluation difference | pass | 0.54850131752306 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.54980657640232 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 141/204, present 8/52; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.54980657640232. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24927. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24926

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24924](#phase-24924) · [Earlier phase 21926](../../question_series/browse/lifetime_erasure.md#phase-21926) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0081028283841076 | 24 | Ordinary brier. N=268, baseline 0.2017955887, candidate 0.1936927603. |
| Ordinary midpoint, log loss | pass | 0.019696817239227 | 24 | Ordinary log. N=268, baseline 0.5948286864, candidate 0.5751318691. |
| Sphere midpoint, Brier loss | pass | 0.0091214975755062 | 24 | Sphere brier. N=268, baseline 0.2001781353, candidate 0.1910566378. |
| Sphere midpoint, log loss | pass | 0.022468083116007 | 24 | Sphere log. N=268, baseline 0.5914355674, candidate 0.5689674843. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.2017955887, candidate 0.1936927603. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=268, baseline 0.5914355674, candidate 0.5689674843. Score 0.022468083116007. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24927

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24925](#phase-24925) · [Earlier phase 21927](../../question_series/browse/lifetime_overlap.md#phase-21927) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.023299252794343 | 20 | Ordinary brier. N=232, baseline 0.2082106902, candidate 0.1849114374. |
| Ordinary midpoint, log loss | pass | 0.052188157203548 | 20 | Ordinary log. N=232, baseline 0.6079632307, candidate 0.5557750735. |
| Sphere midpoint, Brier loss | pass | 0.025788948459436 | 20 | Sphere brier. N=232, baseline 0.2067517012, candidate 0.1809627527. |
| Sphere midpoint, log loss | pass | 0.058526014607285 | 20 | Sphere log. N=232, baseline 0.604811027, candidate 0.5462850124. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.2082106902, candidate 0.1849114374. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.604811027, candidate 0.5462850124. Score 0.058526014607285. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24928

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21928](../../question_series/browse/lifetime_enrichment.md#phase-21928) · [Earlier phase 21928](../../question_series/browse/lifetime_enrichment.md#phase-21928) (four_pass) · Follow [24929](#phase-24929) / [24930](#phase-24930)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.040976649324855 | 16 | Cross-fitted calibration. N=500, baseline 0.1796657565, candidate 0.1386891071. |
| Evaluation Brier loss | pass | 0.033670811920716 | 48 | Evaluation. N=500, baseline 0.187120831, candidate 0.1534500191. |
| Evaluation squared angular loss | pass | 0.084236989984736 | 48 | Evaluation angular loss. N=500, baseline 0.473368041, candidate 0.389131051. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.0329311, unscored, 0.02906648, 0.03671269. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1796657565, candidate 0.1386891071. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.0329311, unscored, 0.02906648, 0.03671269. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24929 and 24930. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24929

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24928](#phase-24928) · [Earlier phase 21929](../../question_series/browse/lifetime_compression.md#phase-21929) (four_fail) · Follow [24931](#phase-24931)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.68452380952381 | 48 | Clue absent 21/196, present 38/48; direction +1. |
| Evaluation rate difference | pass | 0.58962264150943 | 56 | Clue absent 34/212, present 42/56; direction +1. |
| Matched evaluation difference | pass | 0.59619472789116 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.57176549865229 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 21/196, present 38/48; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.57176549865229. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24931. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24930

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24928](#phase-24928) · [Earlier phase 21930](../../question_series/browse/lifetime_sphere.md#phase-21930) (mixed) · Follow [24932](#phase-24932)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25641025641026 | 52 | Clue absent 34/204, present 22/52; direction +1. |
| Evaluation rate difference | pass | 0.21615087040619 | 44 | Clue absent 32/188, present 17/44; direction +1. |
| Matched evaluation difference | pass | 0.20380434782609 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19342359767892 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 34/204, present 22/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19342359767892. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24932. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24931

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24929](#phase-24929) · [Earlier phase 21931](../../question_series/browse/lifetime_erasure.md#phase-21931) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0052677005712278 | 24 | Ordinary brier. N=268, baseline 0.1575011991, candidate 0.1522334985. |
| Ordinary midpoint, log loss | pass | 0.017396544965664 | 24 | Ordinary log. N=268, baseline 0.4909109461, candidate 0.4735144011. |
| Sphere midpoint, Brier loss | pass | 0.006888577722103 | 24 | Sphere brier. N=268, baseline 0.157126204, candidate 0.1502376263. |
| Sphere midpoint, log loss | pass | 0.022861447471061 | 24 | Sphere log. N=268, baseline 0.4900002979, candidate 0.4671388504. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.1575011991, candidate 0.1522334985. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=268, baseline 0.4900002979, candidate 0.4671388504. Score 0.022861447471061. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24932

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24930](#phase-24930) · [Earlier phase 21932](../../question_series/browse/lifetime_overlap.md#phase-21932) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0027041586700111 | 26 | Ordinary brier. N=232, baseline 0.1606604478, candidate 0.1633646064. |
| Ordinary midpoint, log loss | fail | -0.006031184703564 | 26 | Ordinary log. N=232, baseline 0.4994736887, candidate 0.5055048734. |
| Sphere midpoint, Brier loss | fail | -0.0024213815597004 | 26 | Sphere brier. N=232, baseline 0.1607478136, candidate 0.1631691951. |
| Sphere midpoint, log loss | fail | -0.0053039918022807 | 26 | Sphere log. N=232, baseline 0.4996519629, candidate 0.5049559547. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.1606604478, candidate 0.1633646064. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=232, baseline 0.4996519629, candidate 0.5049559547. Score -0.0053039918022807. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24933

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21933](../../question_series/browse/lifetime_enrichment.md#phase-21933) · [Earlier phase 21933](../../question_series/browse/lifetime_enrichment.md#phase-21933) (four_pass) · Follow [24934](#phase-24934) / [24935](#phase-24935)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044391593245734 | 20 | Cross-fitted calibration. N=500, baseline 0.2404896472, candidate 0.196098054. |
| Evaluation Brier loss | pass | 0.061010705556114 | 48 | Evaluation. N=500, baseline 0.2419503881, candidate 0.1809396825. |
| Evaluation squared angular loss | pass | 0.1261175594394 | 48 | Evaluation angular loss. N=500, baseline 0.597255089, candidate 0.4711375296. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06849971, unscored, 0.05984799, 0.05410306. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2404896472, candidate 0.196098054. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06849971, unscored, 0.05984799, 0.05410306. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24934 and 24935. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24934

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24933](#phase-24933) · [Earlier phase 21934](../../question_series/browse/lifetime_compression.md#phase-21934) (four_fail) · Follow [24936](#phase-24936)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.51573129251701 | 48 | Clue absent 146/196, present 11/48; direction -1. |
| Evaluation rate difference | pass | 0.63915094339623 | 56 | Clue absent 162/212, present 7/56; direction -1. |
| Matched evaluation difference | pass | 0.63467261904762 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.62129380053908 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 146/196, present 11/48; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.62129380053908. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24936. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24935

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24933](#phase-24933) · [Earlier phase 21935](../../question_series/browse/lifetime_sphere.md#phase-21935) (mixed) · Follow [24937](#phase-24937)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.54147812971342 | 52 | Clue absent 134/204, present 6/52; direction -1. |
| Evaluation rate difference | pass | 0.61702127659574 | 44 | Clue absent 116/188, present 0/44; direction -1. |
| Matched evaluation difference | pass | 0.61610671936759 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.59429400386847 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 134/204, present 6/52; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.59429400386847. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24937. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24936

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24934](#phase-24934) · [Earlier phase 21936](../../question_series/browse/lifetime_erasure.md#phase-21936) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0055778182504357 | 24 | Ordinary brier. N=268, baseline 0.1899685201, candidate 0.1843907018. |
| Ordinary midpoint, log loss | pass | 0.015855066950697 | 24 | Ordinary log. N=268, baseline 0.5690567282, candidate 0.5532016612. |
| Sphere midpoint, Brier loss | pass | 0.0078189030935724 | 24 | Sphere brier. N=268, baseline 0.1890640116, candidate 0.1812451085. |
| Sphere midpoint, log loss | pass | 0.021777612511786 | 24 | Sphere log. N=268, baseline 0.5671757936, candidate 0.5453981811. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.1899685201, candidate 0.1843907018. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=268, baseline 0.5671757936, candidate 0.5453981811. Score 0.021777612511786. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24937

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24935](#phase-24935) · [Earlier phase 21937](../../question_series/browse/lifetime_overlap.md#phase-21937) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0071326982602247 | 26 | Ordinary brier. N=232, baseline 0.2129289962, candidate 0.2057962979. |
| Ordinary midpoint, log loss | pass | 0.015039816731391 | 26 | Ordinary log. N=232, baseline 0.616980322, candidate 0.6019405053. |
| Sphere midpoint, Brier loss | pass | 0.007318406172305 | 26 | Sphere brier. N=232, baseline 0.2103878755, candidate 0.2030694693. |
| Sphere midpoint, log loss | pass | 0.015506034637405 | 26 | Sphere log. N=232, baseline 0.6111857399, candidate 0.5956797052. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.2129289962, candidate 0.2057962979. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.6111857399, candidate 0.5956797052. Score 0.015506034637405. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24938

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21938](../../question_series/browse/lifetime_enrichment.md#phase-21938) · [Earlier phase 21938](../../question_series/browse/lifetime_enrichment.md#phase-21938) (four_fail) · Follow [24939](#phase-24939) / [24940](#phase-24940)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.033047064331232 | 20 | Cross-fitted calibration. N=500, baseline 0.178729237, candidate 0.1456821727. |
| Evaluation Brier loss | pass | 0.027757810206322 | 48 | Evaluation. N=500, baseline 0.1843743054, candidate 0.1566164952. |
| Evaluation squared angular loss | pass | 0.071537905473005 | 48 | Evaluation angular loss. N=500, baseline 0.4659493337, candidate 0.3944114282. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02304449, unscored, 0.02311667, 0.0347917. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.178729237, candidate 0.1456821727. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02304449, unscored, 0.02311667, 0.0347917. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24939 and 24940. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24939

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24938](#phase-24938) · [Earlier phase 21939](../../question_series/browse/lifetime_compression.md#phase-21939) (four_fail) · Follow [24941](#phase-24941)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.53826530612245 | 48 | Clue absent 17/196, present 30/48; direction +1. |
| Evaluation rate difference | pass | 0.41880053908356 | 56 | Clue absent 21/212, present 29/56; direction +1. |
| Matched evaluation difference | pass | 0.41470025510204 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.40094339622642 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 17/196, present 30/48; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.40094339622642. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24941. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24940

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24938](#phase-24938) · [Earlier phase 21940](../../question_series/browse/lifetime_sphere.md#phase-21940) (mixed) · Follow [24942](#phase-24942)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.39064856711916 | 52 | Clue absent 38/204, present 30/52; direction +1. |
| Evaluation rate difference | pass | 0.44245647969052 | 44 | Clue absent 45/188, present 30/44; direction +1. |
| Matched evaluation difference | pass | 0.44486989459816 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.41972920696325 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 38/204, present 30/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.41972920696325. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24942. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24941

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24939](#phase-24939) · [Earlier phase 21941](../../question_series/browse/lifetime_erasure.md#phase-21941) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0045628287078744 | 24 | Ordinary brier. N=268, baseline 0.1266980935, candidate 0.1221352648. |
| Ordinary midpoint, log loss | pass | 0.019171737784435 | 24 | Ordinary log. N=268, baseline 0.411728199, candidate 0.3925564613. |
| Sphere midpoint, Brier loss | pass | 0.0060256042111523 | 24 | Sphere brier. N=268, baseline 0.1269224327, candidate 0.1208968285. |
| Sphere midpoint, log loss | pass | 0.027429940944885 | 24 | Sphere log. N=268, baseline 0.4116283285, candidate 0.3841983876. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.1266980935, candidate 0.1221352648. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=268, baseline 0.4116283285, candidate 0.3841983876. Score 0.027429940944885. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24942

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24940](#phase-24940) · [Earlier phase 21942](../../question_series/browse/lifetime_overlap.md#phase-21942) (four_fail)

**Conclusion** · Supported — Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00052557618339161 | 26 | Ordinary brier. N=232, baseline 0.2017033088, candidate 0.2022288849. |
| Ordinary midpoint, log loss | fail | -0.00062082712719547 | 26 | Ordinary log. N=232, baseline 0.5911504262, candidate 0.5917712533. |
| Sphere midpoint, Brier loss | pass | 9.6435193404992e-05 | 26 | Sphere brier. N=232, baseline 0.2021461891, candidate 0.2020497539. |
| Sphere midpoint, log loss | pass | 0.00073557188914164 | 26 | Sphere log. N=232, baseline 0.5920803004, candidate 0.5913447285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.2017033088, candidate 0.2022288849. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.5920803004, candidate 0.5913447285. Score 0.00073557188914164. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 4. Equivalent UAD sphere point (0, 0.8, -0.6).

## Phase 24943

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21943](../../question_series/browse/lifetime_enrichment.md#phase-21943) · [Earlier phase 21943](../../question_series/browse/lifetime_enrichment.md#phase-21943) (four_pass) · Follow [24944](#phase-24944) / [24945](#phase-24945)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.008641910154935 | 40 | Cross-fitted calibration. N=500, baseline 0.196446402, candidate 0.1878044918. |
| Evaluation Brier loss | pass | 0.02035259830081 | 96 | Evaluation. N=500, baseline 0.2144383862, candidate 0.1940857879. |
| Evaluation squared angular loss | pass | 0.046072079795475 | 96 | Evaluation angular loss. N=500, baseline 0.5277240776, candidate 0.4816519978. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.007675166, unscored, 0.02438022, 0.03101622. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.196446402, candidate 0.1878044918. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [true association rate above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.007675166, unscored, 0.02438022, 0.03101622. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24944 and 24945. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24944

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24943](#phase-24943) · [Earlier phase 21944](../../question_series/browse/lifetime_compression.md#phase-21944) (four_fail) · Follow [24946](#phase-24946)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19871794871795 | 96 | Clue absent 79/104, present 92/96; direction +1. |
| Evaluation rate difference | pass | 0.33522727272727 | 88 | Clue absent 53/88, present 105/112; direction +1. |
| Matched evaluation difference | pass | 0.34583333333333 | 200 | Matched 200/200 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32386363636364 | 88 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 79/104, present 92/96; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true association rate above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32386363636364. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24946. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24945

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24943](#phase-24943) · [Earlier phase 21945](../../question_series/browse/lifetime_sphere.md#phase-21945) (four_pass) · Follow [24947](#phase-24947)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22061965811966 | 144 | Clue absent 49/156, present 77/144; direction +1. |
| Evaluation rate difference | pass | 0.29599567099567 | 132 | Clue absent 34/132, present 93/168; direction +1. |
| Matched evaluation difference | pass | 0.33055555555556 | 300 | Matched 300/300 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28841991341991 | 132 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 49/156, present 77/144; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true association rate above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28841991341991. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24947. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24946

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24944](#phase-24944) · [Earlier phase 21946](../../question_series/browse/lifetime_erasure.md#phase-21946) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00076780698088713 | 24 | Ordinary brier. N=200, baseline 0.1569774865, candidate 0.1577452935. |
| Ordinary midpoint, log loss | fail | -0.0035831570263623 | 24 | Ordinary log. N=200, baseline 0.4788025609, candidate 0.482385718. |
| Sphere midpoint, Brier loss | fail | -0.00079121705001051 | 24 | Sphere brier. N=200, baseline 0.157169662, candidate 0.1579608791. |
| Sphere midpoint, log loss | fail | -0.0037023431677989 | 24 | Sphere log. N=200, baseline 0.4788261709, candidate 0.482528514. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.1569774865, candidate 0.1577452935. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [true association rate above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=200, baseline 0.4788261709, candidate 0.482528514. Score -0.0037023431677989. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24947

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24945](#phase-24945) · [Earlier phase 21947](../../question_series/browse/lifetime_overlap.md#phase-21947) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.001659545251608 | 60 | Ordinary brier. N=300, baseline 0.231129056, candidate 0.2294695107. |
| Ordinary midpoint, log loss | pass | 0.0032238339941362 | 60 | Ordinary log. N=300, baseline 0.6545989829, candidate 0.6513751489. |
| Sphere midpoint, Brier loss | pass | 0.0017565764600466 | 60 | Sphere brier. N=300, baseline 0.231065369, candidate 0.2293087926. |
| Sphere midpoint, log loss | pass | 0.0034279839160886 | 60 | Sphere log. N=300, baseline 0.6544600917, candidate 0.6510321078. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.231129056, candidate 0.2294695107. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [true association rate above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.6544600917, candidate 0.6510321078. Score 0.0034279839160886. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24948

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21948](../../question_series/browse/lifetime_enrichment.md#phase-21948) · [Earlier phase 21948](../../question_series/browse/lifetime_enrichment.md#phase-21948) (four_fail) · Follow [24949](#phase-24949) / [24950](#phase-24950)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0021346162684869 | 20 | Cross-fitted calibration. N=500, baseline 0.1647426704, candidate 0.1626080541. |
| Evaluation Brier loss | pass | 0.0011028471435627 | 50 | Evaluation. N=500, baseline 0.1698732474, candidate 0.1687704003. |
| Evaluation squared angular loss | pass | 0.0036374326642801 | 50 | Evaluation angular loss. N=500, baseline 0.4290508492, candidate 0.4254134166. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.0005765372, unscored, -0.000507676, 0.002434419. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1647426704, candidate 0.1626080541. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a biased equilibrium input]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.0005765372, unscored, -0.000507676, 0.002434419. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24949 and 24950. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24949

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24948](#phase-24948) · [Earlier phase 21949](../../question_series/browse/lifetime_compression.md#phase-21949) (four_fail) · Follow [24951](#phase-24951)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.08 | 50 | Clue absent 15/150, present 1/50; direction -1. |
| Evaluation rate difference | fail | 0.086666666666667 | 50 | Clue absent 16/150, present 1/50; direction -1. |
| Matched evaluation difference | fail | 0.086666666666667 | 200 | Matched 200/200 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.066666666666667 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 15/150, present 1/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.066666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24951. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24950

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24948](#phase-24948) · [Earlier phase 21950](../../question_series/browse/lifetime_sphere.md#phase-21950) (four_pass) · Follow [24952](#phase-24952)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.156 | 50 | Clue absent 89/250, present 10/50; direction -1. |
| Evaluation rate difference | fail | 0.096 | 50 | Clue absent 94/250, present 14/50; direction -1. |
| Matched evaluation difference | fail | 0.096 | 300 | Matched 300/300 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.076 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 89/250, present 10/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.076. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24952. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24951

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24949](#phase-24949) · [Earlier phase 21951](../../question_series/browse/lifetime_erasure.md#phase-21951) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0048131074429315 | 50 | Ordinary brier. N=200, baseline 0.07683950552, candidate 0.07202639808. |
| Ordinary midpoint, log loss | pass | 0.033282522341006 | 50 | Ordinary log. N=200, baseline 0.2839804698, candidate 0.2506979475. |
| Sphere midpoint, Brier loss | pass | 0.0050674274667129 | 50 | Sphere brier. N=200, baseline 0.0767916918, candidate 0.07172426433. |
| Sphere midpoint, log loss | pass | 0.038452247680027 | 50 | Sphere log. N=200, baseline 0.283492987, candidate 0.2450407393. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.07683950552, candidate 0.07202639808. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [true association rate above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=200, baseline 0.283492987, candidate 0.2450407393. Score 0.038452247680027. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24952

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24950](#phase-24950) · [Earlier phase 21952](../../question_series/browse/lifetime_overlap.md#phase-21952) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0038104555307212 | 24 | Ordinary brier. N=300, baseline 0.2300195756, candidate 0.2262091201. |
| Ordinary midpoint, log loss | pass | 0.0081781619257885 | 24 | Ordinary log. N=300, baseline 0.6525265647, candidate 0.6443484028. |
| Sphere midpoint, Brier loss | pass | 0.0037075305349759 | 24 | Sphere brier. N=300, baseline 0.2300328607, candidate 0.2263253302. |
| Sphere midpoint, log loss | pass | 0.0079204458453221 | 24 | Sphere log. N=300, baseline 0.6525594322, candidate 0.6446389864. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.2300195756, candidate 0.2262091201. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.6525594322, candidate 0.6446389864. Score 0.0079204458453221. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24953

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21953](../../question_series/browse/lifetime_enrichment.md#phase-21953) · [Earlier phase 21953](../../question_series/browse/lifetime_enrichment.md#phase-21953) (four_pass) · Follow [24954](#phase-24954) / [24955](#phase-24955)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044625403452741 | 8 | Cross-fitted calibration. N=500, baseline 0.2349057222, candidate 0.1902803187. |
| Evaluation Brier loss | pass | 0.060551526911318 | 26 | Evaluation. N=500, baseline 0.2435710753, candidate 0.1830195484. |
| Evaluation squared angular loss | pass | 0.12598548205073 | 26 | Evaluation angular loss. N=500, baseline 0.5991368107, candidate 0.4731513287. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06807357, unscored, 0.06013182, 0.05323933. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2349057222, candidate 0.1902803187. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06807357, unscored, 0.06013182, 0.05323933. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24954 and 24955. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24954

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24953](#phase-24953) · [Earlier phase 21954](../../question_series/browse/lifetime_compression.md#phase-21954) (four_fail) · Follow [24956](#phase-24956)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.57692307692308 | 26 | Clue absent 88/104, present 7/26; direction -1. |
| Evaluation rate difference | pass | 0.60227272727273 | 22 | Clue absent 69/88, present 4/22; direction -1. |
| Matched evaluation difference | pass | 0.59090909090909 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55681818181818 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 88/104, present 7/26; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55681818181818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24956. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24955

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24953](#phase-24953) · [Earlier phase 21955](../../question_series/browse/lifetime_sphere.md#phase-21955) (mixed) · Follow [24957](#phase-24957)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.51351351351351 | 74 | Clue absent 192/296, present 10/74; direction -1. |
| Evaluation rate difference | pass | 0.63141025641026 | 78 | Clue absent 209/312, present 3/78; direction -1. |
| Matched evaluation difference | pass | 0.64529914529915 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.61858974358974 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 192/296, present 10/74; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.61858974358974. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24957. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24956

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24954](#phase-24954) · [Earlier phase 21956](../../question_series/browse/lifetime_erasure.md#phase-21956) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.018083626670301 | 10 | Ordinary brier. N=110, baseline 0.1858706981, candidate 0.1677870715. |
| Ordinary midpoint, log loss | pass | 0.05176654621055 | 10 | Ordinary log. N=110, baseline 0.5568506993, candidate 0.5050841531. |
| Sphere midpoint, Brier loss | pass | 0.02331770835436 | 10 | Sphere brier. N=110, baseline 0.1859380324, candidate 0.1626203241. |
| Sphere midpoint, log loss | pass | 0.069434617232684 | 10 | Sphere log. N=110, baseline 0.5569998854, candidate 0.4875652682. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.1858706981, candidate 0.1677870715. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=110, baseline 0.5569998854, candidate 0.4875652682. Score 0.069434617232684. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24957

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24955](#phase-24955) · [Earlier phase 21957](../../question_series/browse/lifetime_overlap.md#phase-21957) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.01670352304503 | 36 | Ordinary brier. N=390, baseline 0.2070991828, candidate 0.1903956598. |
| Ordinary midpoint, log loss | pass | 0.035219397554217 | 36 | Ordinary log. N=390, baseline 0.6054511643, candidate 0.5702317668. |
| Sphere midpoint, Brier loss | pass | 0.017323630428114 | 36 | Sphere brier. N=390, baseline 0.2050039893, candidate 0.1876803589. |
| Sphere midpoint, log loss | pass | 0.036598855300797 | 36 | Sphere log. N=390, baseline 0.6007541286, candidate 0.5641552733. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.2070991828, candidate 0.1903956598. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=390, baseline 0.6007541286, candidate 0.5641552733. Score 0.036598855300797. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24958

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21958](../../question_series/browse/lifetime_enrichment.md#phase-21958) · [Earlier phase 21958](../../question_series/browse/lifetime_enrichment.md#phase-21958) (four_fail) · Follow [24959](#phase-24959) / [24960](#phase-24960)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.042239308111279 | 8 | Cross-fitted calibration. N=500, baseline 0.1737752484, candidate 0.1315359403. |
| Evaluation Brier loss | pass | 0.025203957576389 | 26 | Evaluation. N=500, baseline 0.1864677089, candidate 0.1612637513. |
| Evaluation squared angular loss | pass | 0.070658123276532 | 26 | Evaluation angular loss. N=500, baseline 0.4712039435, candidate 0.4005458202. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02182162, unscored, 0.01747953, 0.0324485. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1737752484, candidate 0.1315359403. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02182162, unscored, 0.01747953, 0.0324485. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24959 and 24960. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24959

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24958](#phase-24958) · [Earlier phase 21959](../../question_series/browse/lifetime_compression.md#phase-21959) (four_fail) · Follow [24961](#phase-24961)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.048076923076923 | 26 | Clue absent 11/104, present 4/26; direction +1. |
| Evaluation rate difference | pass | 0.29545454545455 | 22 | Clue absent 10/88, present 9/22; direction +1. |
| Matched evaluation difference | pass | 0.25757575757576 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 11/104, present 4/26; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24961. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 24960

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24958](#phase-24958) · [Earlier phase 21960](../../question_series/browse/lifetime_sphere.md#phase-21960) (mixed) · Follow [24962](#phase-24962)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.60810810810811 | 74 | Clue absent 44/296, present 56/74; direction +1. |
| Evaluation rate difference | pass | 0.46153846153846 | 78 | Clue absent 56/312, present 50/78; direction +1. |
| Matched evaluation difference | pass | 0.46581196581197 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.44871794871795 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 44/296, present 56/74; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.44871794871795. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24962. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24961

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24959](#phase-24959) · [Earlier phase 21961](../../question_series/browse/lifetime_erasure.md#phase-21961) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012672375456009 | 26 | Ordinary brier. N=110, baseline 0.1431405061, candidate 0.1418732686. |
| Ordinary midpoint, log loss | pass | 0.0086532045070135 | 26 | Ordinary log. N=110, baseline 0.4608282187, candidate 0.4521750142. |
| Sphere midpoint, Brier loss | pass | 0.0015705965103519 | 26 | Sphere brier. N=110, baseline 0.1432325923, candidate 0.1416619958. |
| Sphere midpoint, log loss | pass | 0.010997442789828 | 26 | Sphere log. N=110, baseline 0.4612059784, candidate 0.4502085356. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.1431405061, candidate 0.1418732686. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=110, baseline 0.4612059784, candidate 0.4502085356. Score 0.010997442789828. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24962

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24960](#phase-24960) · [Earlier phase 21962](../../question_series/browse/lifetime_overlap.md#phase-21962) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.1557770429892e-05 | 74 | Ordinary brier. N=390, baseline 0.1679258879, candidate 0.1679474457. |
| Ordinary midpoint, log loss | fail | -6.4758939483101e-05 | 74 | Ordinary log. N=390, baseline 0.5161983457, candidate 0.5162631046. |
| Sphere midpoint, Brier loss | fail | -2.1038168982884e-05 | 74 | Sphere brier. N=390, baseline 0.1676842257, candidate 0.1677052638. |
| Sphere midpoint, log loss | fail | -6.3918132177987e-05 | 74 | Sphere log. N=390, baseline 0.5155570176, candidate 0.5156209357. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.1679258879, candidate 0.1679474457. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=390, baseline 0.5155570176, candidate 0.5156209357. Score -6.3918132177987e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24963

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21963](../../question_series/browse/lifetime_enrichment.md#phase-21963) · [Earlier phase 21963](../../question_series/browse/lifetime_enrichment.md#phase-21963) (mixed) · Follow [24964](#phase-24964) / [24965](#phase-24965)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.042434100394423 | 10 | Cross-fitted calibration. N=500, baseline 0.2422267923, candidate 0.1997926919. |
| Evaluation Brier loss | pass | 0.0602143092951 | 26 | Evaluation. N=500, baseline 0.248449984, candidate 0.1882356747. |
| Evaluation squared angular loss | pass | 0.12370498601729 | 26 | Evaluation angular loss. N=500, baseline 0.6094202957, candidate 0.4857153097. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06729617, unscored, 0.06128521, 0.052597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2422267923, candidate 0.1997926919. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06729617, unscored, 0.06128521, 0.052597. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24964 and 24965. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24964

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24963](#phase-24963) · [Earlier phase 21964](../../question_series/browse/lifetime_compression.md#phase-21964) (four_fail) · Follow [24966](#phase-24966)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.60576923076923 | 26 | Clue absent 79/104, present 4/26; direction -1. |
| Evaluation rate difference | pass | 0.60227272727273 | 22 | Clue absent 53/88, present 0/22; direction -1. |
| Matched evaluation difference | pass | 0.62121212121212 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55681818181818 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 79/104, present 4/26; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55681818181818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24966. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24965

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24963](#phase-24963) · [Earlier phase 21965](../../question_series/browse/lifetime_sphere.md#phase-21965) (mixed) · Follow [24967](#phase-24967)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.50337837837838 | 74 | Clue absent 201/296, present 13/74; direction -1. |
| Evaluation rate difference | pass | 0.63141025641026 | 78 | Clue absent 225/312, present 7/78; direction -1. |
| Matched evaluation difference | pass | 0.63675213675214 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.61858974358974 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 201/296, present 13/74; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.61858974358974. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24967. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24966

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24964](#phase-24964) · [Earlier phase 21966](../../question_series/browse/lifetime_erasure.md#phase-21966) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013954883043814 | 26 | Ordinary brier. N=110, baseline 0.2311789106, candidate 0.2325743989. |
| Ordinary midpoint, log loss | fail | -0.0035979146676799 | 26 | Ordinary log. N=110, baseline 0.6567812924, candidate 0.6603792071. |
| Sphere midpoint, Brier loss | fail | -0.0016716216276634 | 26 | Sphere brier. N=110, baseline 0.2292410213, candidate 0.2309126429. |
| Sphere midpoint, log loss | fail | -0.0043512268596249 | 26 | Sphere log. N=110, baseline 0.6527999788, candidate 0.6571512057. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.2311789106, candidate 0.2325743989. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=110, baseline 0.6527999788, candidate 0.6571512057. Score -0.0043512268596249. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24967

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24965](#phase-24965) · [Earlier phase 21967](../../question_series/browse/lifetime_overlap.md#phase-21967) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00037761878230702 | 74 | Ordinary brier. N=390, baseline 0.2008503506, candidate 0.2012279694. |
| Ordinary midpoint, log loss | fail | -0.00062733133139115 | 74 | Ordinary log. N=390, baseline 0.5930553927, candidate 0.593682724. |
| Sphere midpoint, Brier loss | fail | -0.00033493387839534 | 74 | Sphere brier. N=390, baseline 0.19940365, candidate 0.1997385838. |
| Sphere midpoint, log loss | fail | -0.00052883791572889 | 74 | Sphere log. N=390, baseline 0.5899624839, candidate 0.5904913218. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.2008503506, candidate 0.2012279694. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=390, baseline 0.5899624839, candidate 0.5904913218. Score -0.00052883791572889. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24968

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21968](../../question_series/browse/lifetime_enrichment.md#phase-21968) · [Earlier phase 21968](../../question_series/browse/lifetime_enrichment.md#phase-21968) (mixed) · Follow [24969](#phase-24969) / [24970](#phase-24970)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.035691086057389 | 10 | Cross-fitted calibration. N=500, baseline 0.1791689375, candidate 0.1434778514. |
| Evaluation Brier loss | pass | 0.023420624433672 | 26 | Evaluation. N=500, baseline 0.1890895465, candidate 0.1656689221. |
| Evaluation squared angular loss | pass | 0.065929207128132 | 26 | Evaluation angular loss. N=500, baseline 0.4771993022, candidate 0.4112700951. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.01994812, unscored, 0.01459831, 0.03130428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1791689375, candidate 0.1434778514. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.01994812, unscored, 0.01459831, 0.03130428. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24969 and 24970. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24969

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24968](#phase-24968) · [Earlier phase 21969](../../question_series/browse/lifetime_compression.md#phase-21969) (four_fail) · Follow [24971](#phase-24971)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19230769230769 | 26 | Clue absent 16/104, present 9/26; direction +1. |
| Evaluation rate difference | pass | 0.48863636363636 | 22 | Clue absent 17/88, present 15/22; direction +1. |
| Matched evaluation difference | pass | 0.43939393939394 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.44318181818182 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 16/104, present 9/26; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.44318181818182. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24971. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24970

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24968](#phase-24968) · [Earlier phase 21970](../../question_series/browse/lifetime_sphere.md#phase-21970) (mixed) · Follow [24972](#phase-24972)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.55743243243243 | 74 | Clue absent 39/296, present 51/74; direction +1. |
| Evaluation rate difference | pass | 0.40705128205128 | 78 | Clue absent 49/312, present 44/78; direction +1. |
| Matched evaluation difference | pass | 0.41452991452991 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39423076923077 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 39/296, present 51/74; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39423076923077. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24972. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24971

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24969](#phase-24969) · [Earlier phase 21971](../../question_series/browse/lifetime_erasure.md#phase-21971) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0034645228018486 | 26 | Ordinary brier. N=110, baseline 0.2017023608, candidate 0.198237838. |
| Ordinary midpoint, log loss | pass | 0.01273324884436 | 26 | Ordinary log. N=110, baseline 0.5906701909, candidate 0.5779369421. |
| Sphere midpoint, Brier loss | pass | 0.0037509515712254 | 26 | Sphere brier. N=110, baseline 0.2023113378, candidate 0.1985603863. |
| Sphere midpoint, log loss | pass | 0.014070166696555 | 26 | Sphere log. N=110, baseline 0.5922201272, candidate 0.5781499605. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.2017023608, candidate 0.198237838. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=110, baseline 0.5922201272, candidate 0.5781499605. Score 0.014070166696555. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24972

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24970](#phase-24970) · [Earlier phase 21972](../../question_series/browse/lifetime_overlap.md#phase-21972) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0040712557733238 | 36 | Ordinary brier. N=390, baseline 0.1578289702, candidate 0.1537577144. |
| Ordinary midpoint, log loss | pass | 0.0065926249603855 | 36 | Ordinary log. N=390, baseline 0.4913946871, candidate 0.4848020621. |
| Sphere midpoint, Brier loss | pass | 0.0044185981880134 | 36 | Sphere brier. N=390, baseline 0.1578376208, candidate 0.1534190226. |
| Sphere midpoint, log loss | pass | 0.0069579559987512 | 36 | Sphere log. N=390, baseline 0.4912153111, candidate 0.4842573551. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.1578289702, candidate 0.1537577144. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=390, baseline 0.4912153111, candidate 0.4842573551. Score 0.0069579559987512. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
