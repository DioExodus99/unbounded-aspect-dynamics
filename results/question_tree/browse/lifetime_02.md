# Identification of ion-pair lifetimes · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24723

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21723](../../question_series/browse/lifetime_enrichment.md#phase-21723) · [Earlier phase 21723](../../question_series/browse/lifetime_enrichment.md#phase-21723) (four_fail) · Follow [24724](#phase-24724) / [24725](#phase-24725)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.020543726566928 | 10 | Cross-fitted calibration. N=500, baseline 0.2282995279, candidate 0.2077558013. |
| Evaluation Brier loss | pass | 0.002181574839646 | 24 | Evaluation. N=500, baseline 0.2215070576, candidate 0.2193254827. |
| Evaluation squared angular loss | pass | 0.016911825344998 | 24 | Evaluation angular loss. N=500, baseline 0.557499564, candidate 0.5405877386. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.001497997, unscored, 0.01648704, -0.001291587. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2282995279, candidate 0.2077558013. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.001497997, unscored, 0.01648704, -0.001291587. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24724 and 24725. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24724

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24723](#phase-24723) · [Earlier phase 21724](../../question_series/browse/lifetime_compression.md#phase-21724) (four_fail) · Follow [24726](#phase-24726)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.375 | 24 | Clue absent 1/24, present 10/24; direction +1. |
| Evaluation rate difference | pass | 0.10714285714286 | 28 | Clue absent 2/28, present 5/28; direction +1. |
| Matched evaluation difference | pass | 0.10714285714286 | 56 | Matched 56/56 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.071428571428571 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 1/24, present 10/24; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.071428571428571. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24726. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24725

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24723](#phase-24723) · [Earlier phase 21725](../../question_series/browse/lifetime_sphere.md#phase-21725) (four_pass) · Follow [24727](#phase-24727)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28318584070796 | 226 | Clue absent 111/226, present 175/226; direction +1. |
| Evaluation rate difference | pass | 0.17117117117117 | 222 | Clue absent 120/222, present 158/222; direction +1. |
| Matched evaluation difference | pass | 0.17117117117117 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16666666666667 | 222 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 111/226, present 175/226; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24727. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24726

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24724](#phase-24724) · [Earlier phase 21726](../../question_series/browse/lifetime_erasure.md#phase-21726) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0090443461918416 | 10 | Ordinary brier. N=56, baseline 0.1204539775, candidate 0.1114096313. |
| Ordinary midpoint, log loss | pass | 0.019861259282734 | 10 | Ordinary log. N=56, baseline 0.4049671232, candidate 0.3851058639. |
| Sphere midpoint, Brier loss | pass | 0.0083761535319915 | 10 | Sphere brier. N=56, baseline 0.1190959989, candidate 0.1107198453. |
| Sphere midpoint, log loss | pass | 0.017721935078987 | 10 | Sphere log. N=56, baseline 0.4003182135, candidate 0.3825962785. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.1204539775, candidate 0.1114096313. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=56, baseline 0.4003182135, candidate 0.3825962785. Score 0.017721935078987. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24727

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24725](#phase-24725) · [Earlier phase 21727](../../question_series/browse/lifetime_overlap.md#phase-21727) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -7.1062953125728e-05 | 50 | Ordinary brier. N=444, baseline 0.22703352, candidate 0.2271045829. |
| Ordinary midpoint, log loss | pass | 0.00018223450011479 | 50 | Ordinary log. N=444, baseline 0.6457884085, candidate 0.645606174. |
| Sphere midpoint, Brier loss | fail | -5.0037393318048e-05 | 50 | Sphere brier. N=444, baseline 0.2270283558, candidate 0.2270783932. |
| Sphere midpoint, log loss | pass | 0.0002451998670695 | 50 | Sphere log. N=444, baseline 0.6457709639, candidate 0.645525764. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.22703352, candidate 0.2271045829. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.6457709639, candidate 0.645525764. Score 0.0002451998670695. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 24728

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21728](../../question_series/browse/lifetime_enrichment.md#phase-21728) · [Earlier phase 21728](../../question_series/browse/lifetime_enrichment.md#phase-21728) (four_pass) · Follow [24729](#phase-24729) / [24730](#phase-24730)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0080698970746888 | 10 | Cross-fitted calibration. N=500, baseline 0.1637087509, candidate 0.1556388538. |
| Evaluation Brier loss | pass | 0.0037327709307061 | 24 | Evaluation. N=500, baseline 0.1803462957, candidate 0.1766135248. |
| Evaluation squared angular loss | pass | 0.012496418125161 | 24 | Evaluation angular loss. N=500, baseline 0.4520381672, candidate 0.4395417491. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.005698153, unscored, 0.01112446, -0.001928458. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1637087509, candidate 0.1556388538. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.005698153, unscored, 0.01112446, -0.001928458. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24729 and 24730. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24729

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24728](#phase-24728) · [Earlier phase 21729](../../question_series/browse/lifetime_compression.md#phase-21729) (four_fail) · Follow [24731](#phase-24731)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33333333333333 | 24 | Clue absent 19/24, present 11/24; direction -1. |
| Evaluation rate difference | pass | 0.10714285714286 | 28 | Clue absent 16/28, present 13/28; direction -1. |
| Matched evaluation difference | pass | 0.10714285714286 | 56 | Matched 56/56 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.071428571428571 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 19/24, present 11/24; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.071428571428571. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24731. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24730

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24728](#phase-24728) · [Earlier phase 21730](../../question_series/browse/lifetime_sphere.md#phase-21730) (four_fail) · Follow [24732](#phase-24732)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15486725663717 | 226 | Clue absent 60/226, present 25/226; direction -1. |
| Evaluation rate difference | pass | 0.14414414414414 | 222 | Clue absent 64/222, present 32/222; direction -1. |
| Matched evaluation difference | pass | 0.14414414414414 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13963963963964 | 222 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 60/226, present 25/226; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13963963963964. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24732. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24731

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24729](#phase-24729) · [Earlier phase 21731](../../question_series/browse/lifetime_erasure.md#phase-21731) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.043136640724767 | 10 | Ordinary brier. N=56, baseline 0.2581945023, candidate 0.2150578616. |
| Ordinary midpoint, log loss | pass | 0.092983961980055 | 10 | Ordinary log. N=56, baseline 0.711508527, candidate 0.618524565. |
| Sphere midpoint, Brier loss | pass | 0.045015276409701 | 10 | Sphere brier. N=56, baseline 0.258640397, candidate 0.2136251205. |
| Sphere midpoint, log loss | pass | 0.097471958916413 | 10 | Sphere log. N=56, baseline 0.7125594541, candidate 0.6150874952. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.2581945023, candidate 0.2150578616. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=56, baseline 0.7125594541, candidate 0.6150874952. Score 0.097471958916413. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24732

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24730](#phase-24730) · [Earlier phase 21732](../../question_series/browse/lifetime_overlap.md#phase-21732) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012233230801298 | 50 | Ordinary brier. N=444, baseline 0.16613249, candidate 0.1649091669. |
| Ordinary midpoint, log loss | pass | 0.0052277821563792 | 50 | Ordinary log. N=444, baseline 0.5115413024, candidate 0.5063135203. |
| Sphere midpoint, Brier loss | pass | 0.0014844424056807 | 50 | Sphere brier. N=444, baseline 0.1661940365, candidate 0.1647095941. |
| Sphere midpoint, log loss | pass | 0.0067061571908632 | 50 | Sphere log. N=444, baseline 0.5117048282, candidate 0.504998671. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.16613249, candidate 0.1649091669. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.5117048282, candidate 0.504998671. Score 0.0067061571908632. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24733

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21733](../../question_series/browse/lifetime_enrichment.md#phase-21733) · [Earlier phase 21733](../../question_series/browse/lifetime_enrichment.md#phase-21733) (four_pass) · Follow [24734](#phase-24734) / [24735](#phase-24735)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044684764611094 | 12 | Cross-fitted calibration. N=500, baseline 0.241384527, candidate 0.1966997624. |
| Evaluation Brier loss | pass | 0.061501877476611 | 28 | Evaluation. N=500, baseline 0.2433518939, candidate 0.1818500164. |
| Evaluation squared angular loss | pass | 0.12731623527133 | 28 | Evaluation angular loss. N=500, baseline 0.6003725347, candidate 0.4730562994. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06854111, unscored, 0.06117378, 0.0546267. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.241384527, candidate 0.1966997624. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06854111, unscored, 0.06117378, 0.0546267. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24734 and 24735. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24734

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24733](#phase-24733) · [Earlier phase 21734](../../question_series/browse/lifetime_compression.md#phase-21734) (four_fail) · Follow [24736](#phase-24736)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.57142857142857 | 28 | Clue absent 84/112, present 5/28; direction -1. |
| Evaluation rate difference | pass | 0.74305555555556 | 36 | Clue absent 115/144, present 2/36; direction -1. |
| Matched evaluation difference | pass | 0.74074074074074 | 144 | Matched 144/180 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.71527777777778 | 36 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 84/112, present 5/28; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.71527777777778. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24736. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24735

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24733](#phase-24733) · [Earlier phase 21735](../../question_series/browse/lifetime_sphere.md#phase-21735) (four_pass) · Follow [24737](#phase-24737)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.51388888888889 | 72 | Clue absent 196/288, present 12/72; direction -1. |
| Evaluation rate difference | pass | 0.55859375 | 64 | Clue absent 163/256, present 5/64; direction -1. |
| Matched evaluation difference | pass | 0.57291666666667 | 256 | Matched 256/320 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.54296875 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 196/288, present 12/72; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.54296875. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24737. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24736

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24734](#phase-24734) · [Earlier phase 21736](../../question_series/browse/lifetime_erasure.md#phase-21736) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0089826209045372 | 14 | Ordinary brier. N=180, baseline 0.1738162422, candidate 0.1648336213. |
| Ordinary midpoint, log loss | pass | 0.024878125080419 | 14 | Ordinary log. N=180, baseline 0.5354635423, candidate 0.5105854172. |
| Sphere midpoint, Brier loss | pass | 0.011089730411571 | 14 | Sphere brier. N=180, baseline 0.1720594966, candidate 0.1609697662. |
| Sphere midpoint, log loss | pass | 0.031205840331744 | 14 | Sphere log. N=180, baseline 0.5317557641, candidate 0.5005499237. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.1738162422, candidate 0.1648336213. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=180, baseline 0.5317557641, candidate 0.5005499237. Score 0.031205840331744. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24737

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24735](#phase-24735) · [Earlier phase 21737](../../question_series/browse/lifetime_overlap.md#phase-21737) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0054701728423956 | 36 | Ordinary brier. N=320, baseline 0.2170570191, candidate 0.2115868463. |
| Ordinary midpoint, log loss | pass | 0.012259295792976 | 36 | Ordinary log. N=320, baseline 0.6261653298, candidate 0.613906034. |
| Sphere midpoint, Brier loss | pass | 0.0062897163672041 | 36 | Sphere brier. N=320, baseline 0.2155407711, candidate 0.2092510547. |
| Sphere midpoint, log loss | pass | 0.014461120718128 | 36 | Sphere log. N=320, baseline 0.6229052465, candidate 0.6084441257. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.2170570191, candidate 0.2115868463. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=320, baseline 0.6229052465, candidate 0.6084441257. Score 0.014461120718128. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24738

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21738](../../question_series/browse/lifetime_enrichment.md#phase-21738) · [Earlier phase 21738](../../question_series/browse/lifetime_enrichment.md#phase-21738) (four_fail) · Follow [24739](#phase-24739) / [24740](#phase-24740)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.035553379270203 | 12 | Cross-fitted calibration. N=500, baseline 0.1804464188, candidate 0.1448930395. |
| Evaluation Brier loss | pass | 0.031957416014132 | 28 | Evaluation. N=500, baseline 0.187860695, candidate 0.155903279. |
| Evaluation squared angular loss | pass | 0.080880777404607 | 28 | Evaluation angular loss. N=500, baseline 0.4744496513, candidate 0.3935688739. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02902532, unscored, 0.03114448, 0.03529598. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1804464188, candidate 0.1448930395. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02902532, unscored, 0.03114448, 0.03529598. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24739 and 24740. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24739

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24738](#phase-24738) · [Earlier phase 21739](../../question_series/browse/lifetime_compression.md#phase-21739) (four_fail) · Follow [24741](#phase-24741)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.69642857142857 | 28 | Clue absent 10/112, present 22/28; direction +1. |
| Evaluation rate difference | pass | 0.625 | 36 | Clue absent 18/144, present 27/36; direction +1. |
| Matched evaluation difference | pass | 0.63888888888889 | 144 | Matched 144/180 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.59722222222222 | 36 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 10/112, present 22/28; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.59722222222222. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24741. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24740

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24738](#phase-24738) · [Earlier phase 21740](../../question_series/browse/lifetime_sphere.md#phase-21740) (mixed) · Follow [24742](#phase-24742)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37152777777778 | 72 | Clue absent 45/288, present 38/72; direction +1. |
| Evaluation rate difference | pass | 0.3125 | 64 | Clue absent 48/256, present 32/64; direction +1. |
| Matched evaluation difference | pass | 0.296875 | 256 | Matched 256/320 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.296875 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 45/288, present 38/72; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.296875. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24742. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24741

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24739](#phase-24739) · [Earlier phase 21741](../../question_series/browse/lifetime_erasure.md#phase-21741) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.008000762033314 | 14 | Ordinary brier. N=180, baseline 0.1382621009, candidate 0.1302613389. |
| Ordinary midpoint, log loss | pass | 0.029410879404348 | 14 | Ordinary log. N=180, baseline 0.4436661632, candidate 0.4142552838. |
| Sphere midpoint, Brier loss | pass | 0.011278015790747 | 14 | Sphere brier. N=180, baseline 0.137864941, candidate 0.1265869252. |
| Sphere midpoint, log loss | pass | 0.044930353385407 | 14 | Sphere log. N=180, baseline 0.442284113, candidate 0.3973537596. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.1382621009, candidate 0.1302613389. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=180, baseline 0.442284113, candidate 0.3973537596. Score 0.044930353385407. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24742

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24740](#phase-24740) · [Earlier phase 21742](../../question_series/browse/lifetime_overlap.md#phase-21742) (four_fail)

**Conclusion** · Supported — Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00079388065460739 | 36 | Ordinary brier. N=320, baseline 0.174824069, candidate 0.1756179496. |
| Ordinary midpoint, log loss | fail | -0.00079909807625345 | 36 | Ordinary log. N=320, baseline 0.5308121757, candidate 0.5316112737. |
| Sphere midpoint, Brier loss | fail | -0.00043366981429102 | 36 | Sphere brier. N=320, baseline 0.1751116761, candidate 0.1755453459. |
| Sphere midpoint, log loss | pass | 0.00010916514241943 | 36 | Sphere log. N=320, baseline 0.5314106135, candidate 0.5313014483. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.174824069, candidate 0.1756179496. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=320, baseline 0.5314106135, candidate 0.5313014483. Score 0.00010916514241943. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 1. Equivalent UAD sphere point (0, 0.24615384615385, -0.96923076923077).

## Phase 24743

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21743](../../question_series/browse/lifetime_enrichment.md#phase-21743) · [Earlier phase 21743](../../question_series/browse/lifetime_enrichment.md#phase-21743) (mixed) · Follow [24744](#phase-24744) / [24745](#phase-24745)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044872656439903 | 24 | Cross-fitted calibration. N=500, baseline 0.241349827, candidate 0.1964771705. |
| Evaluation Brier loss | pass | 0.061189247570209 | 48 | Evaluation. N=500, baseline 0.2453197625, candidate 0.1841305149. |
| Evaluation squared angular loss | pass | 0.12606346133375 | 48 | Evaluation angular loss. N=500, baseline 0.6042094553, candidate 0.478145994. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06588186, unscored, 0.06194529, 0.05611862. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.241349827, candidate 0.1964771705. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06588186, unscored, 0.06194529, 0.05611862. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24744 and 24745. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24744

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24743](#phase-24743) · [Earlier phase 21744](../../question_series/browse/lifetime_compression.md#phase-21744) (mixed) · Follow [24746](#phase-24746)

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
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24746. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24745

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24743](#phase-24743) · [Earlier phase 21745](../../question_series/browse/lifetime_sphere.md#phase-21745) (four_pass) · Follow [24747](#phase-24747)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.53738636363636 | 100 | Clue absent 249/352, present 17/100; direction -1. |
| Evaluation rate difference | pass | 0.63639534883721 | 100 | Clue absent 243/344, present 7/100; direction -1. |
| Matched evaluation difference | pass | 0.6410147299509 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.62639534883721 | 100 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 249/352, present 17/100; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.62639534883721. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24747. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24746

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24744](#phase-24744) · [Earlier phase 21746](../../question_series/browse/lifetime_erasure.md#phase-21746) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.014448979591837 | 24 | Ordinary brier. N=56, baseline 0.2346938776, candidate 0.220244898. |
| Ordinary midpoint, log loss | pass | 0.031406985160759 | 24 | Ordinary log. N=56, baseline 0.6622527516, candidate 0.6308457665. |
| Sphere midpoint, Brier loss | pass | 0.014480623480847 | 24 | Sphere brier. N=56, baseline 0.2346938776, candidate 0.2202132541. |
| Sphere midpoint, log loss | pass | 0.031512839003284 | 24 | Sphere log. N=56, baseline 0.6622527516, candidate 0.6307399126. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.2346938776, candidate 0.220244898. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=56, baseline 0.6622527516, candidate 0.6307399126. Score 0.031512839003284. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24747

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24745](#phase-24745) · [Earlier phase 21747](../../question_series/browse/lifetime_overlap.md#phase-21747) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0059338660897984 | 50 | Ordinary brier. N=444, baseline 0.199787835, candidate 0.1938539689. |
| Ordinary midpoint, log loss | pass | 0.014286770970462 | 50 | Ordinary log. N=444, baseline 0.590673593, candidate 0.576386822. |
| Sphere midpoint, Brier loss | pass | 0.007179840556602 | 50 | Sphere brier. N=444, baseline 0.1979218735, candidate 0.1907420329. |
| Sphere midpoint, log loss | pass | 0.01760909622963 | 50 | Sphere log. N=444, baseline 0.5866840579, candidate 0.5690749616. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.199787835, candidate 0.1938539689. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.5866840579, candidate 0.5690749616. Score 0.01760909622963. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24748

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21748](../../question_series/browse/lifetime_enrichment.md#phase-21748) · [Earlier phase 21748](../../question_series/browse/lifetime_enrichment.md#phase-21748) (mixed) · Follow [24749](#phase-24749) / [24750](#phase-24750)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.031111485165139 | 24 | Cross-fitted calibration. N=500, baseline 0.178599317, candidate 0.1474878318. |
| Evaluation Brier loss | pass | 0.029005284309549 | 48 | Evaluation. N=500, baseline 0.1886046139, candidate 0.1595993296. |
| Evaluation squared angular loss | pass | 0.069717156152162 | 48 | Evaluation angular loss. N=500, baseline 0.4743548915, candidate 0.4046377354. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02215226, unscored, 0.02769245, 0.03651473. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.178599317, candidate 0.1474878318. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02215226, unscored, 0.02769245, 0.03651473. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24749 and 24750. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24749

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24748](#phase-24748) · [Earlier phase 21749](../../question_series/browse/lifetime_compression.md#phase-21749) (four_fail) · Follow [24751](#phase-24751)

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
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24751. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24750

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24748](#phase-24748) · [Earlier phase 21750](../../question_series/browse/lifetime_sphere.md#phase-21750) (mixed) · Follow [24752](#phase-24752)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.45795454545455 | 100 | Clue absent 50/352, present 60/100; direction +1. |
| Evaluation rate difference | pass | 0.43302325581395 | 100 | Clue absent 54/344, present 59/100; direction +1. |
| Matched evaluation difference | pass | 0.4357937806874 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42302325581395 | 100 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 50/352, present 60/100; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42302325581395. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24752. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24751

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24749](#phase-24749) · [Earlier phase 21751](../../question_series/browse/lifetime_erasure.md#phase-21751) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.01059058725531 | 24 | Ordinary brier. N=56, baseline 0.1787796751, candidate 0.1681890879. |
| Ordinary midpoint, log loss | pass | 0.049250856664118 | 24 | Ordinary log. N=56, baseline 0.5622049698, candidate 0.5129541132. |
| Sphere midpoint, Brier loss | pass | 0.010272138138762 | 24 | Sphere brier. N=56, baseline 0.1787796751, candidate 0.168507537. |
| Sphere midpoint, log loss | pass | 0.048186394448095 | 24 | Sphere log. N=56, baseline 0.5622049698, candidate 0.5140185754. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.1787796751, candidate 0.1681890879. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=56, baseline 0.5622049698, candidate 0.5140185754. Score 0.048186394448095. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24752

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24750](#phase-24750) · [Earlier phase 21752](../../question_series/browse/lifetime_overlap.md#phase-21752) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012755898696745 | 50 | Ordinary brier. N=444, baseline 0.1644419875, candidate 0.1631663977. |
| Ordinary midpoint, log loss | pass | 0.0048420609940267 | 50 | Ordinary log. N=444, baseline 0.5055687627, candidate 0.5007267018. |
| Sphere midpoint, Brier loss | pass | 0.0019415277606508 | 50 | Sphere brier. N=444, baseline 0.1647386853, candidate 0.1627971576. |
| Sphere midpoint, log loss | pass | 0.0067026803653541 | 50 | Sphere log. N=444, baseline 0.5060156813, candidate 0.499313001. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.1644419875, candidate 0.1631663977. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.5060156813, candidate 0.499313001. Score 0.0067026803653541. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24753

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21753](../../question_series/browse/lifetime_enrichment.md#phase-21753) · [Earlier phase 21753](../../question_series/browse/lifetime_enrichment.md#phase-21753) (four_pass) · Follow [24754](#phase-24754) / [24755](#phase-24755)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.041622274241496 | 20 | Cross-fitted calibration. N=500, baseline 0.2372445539, candidate 0.1956222796. |
| Evaluation Brier loss | pass | 0.054514851903523 | 48 | Evaluation. N=500, baseline 0.2366272783, candidate 0.1821124263. |
| Evaluation squared angular loss | pass | 0.11327098729141 | 48 | Evaluation angular loss. N=500, baseline 0.5868479275, candidate 0.4735769402. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06285747, unscored, 0.05539322, 0.04573305. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2372445539, candidate 0.1956222796. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06285747, unscored, 0.05539322, 0.04573305. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24754 and 24755. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24754

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24753](#phase-24753) · [Earlier phase 21754](../../question_series/browse/lifetime_compression.md#phase-21754) (four_fail) · Follow [24756](#phase-24756)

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
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24756. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24755

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24753](#phase-24753) · [Earlier phase 21755](../../question_series/browse/lifetime_sphere.md#phase-21755) (four_pass) · Follow [24757](#phase-24757)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.5175 | 100 | Clue absent 242/352, present 17/100; direction -1. |
| Evaluation rate difference | pass | 0.59860465116279 | 100 | Clue absent 230/344, present 7/100; direction -1. |
| Matched evaluation difference | pass | 0.59817785051828 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.58860465116279 | 100 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 242/352, present 17/100; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.58860465116279. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24757. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24756

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24754](#phase-24754) · [Earlier phase 21756](../../question_series/browse/lifetime_erasure.md#phase-21756) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.010326530612245 | 24 | Ordinary brier. N=56, baseline 0.1275510204, candidate 0.1172244898. |
| Ordinary midpoint, log loss | pass | 0.03625913271987 | 24 | Ordinary log. N=56, baseline 0.4267739117, candidate 0.390514779. |
| Sphere midpoint, Brier loss | pass | 0.011460799051666 | 24 | Sphere brier. N=56, baseline 0.1275510204, candidate 0.1160902214. |
| Sphere midpoint, log loss | pass | 0.040899737651645 | 24 | Sphere log. N=56, baseline 0.4267739117, candidate 0.385874174. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.1275510204, candidate 0.1172244898. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=56, baseline 0.4267739117, candidate 0.385874174. Score 0.040899737651645. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24757

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24755](#phase-24755) · [Earlier phase 21757](../../question_series/browse/lifetime_overlap.md#phase-21757) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0063256628301024 | 50 | Ordinary brier. N=444, baseline 0.208176632, candidate 0.2018509692. |
| Ordinary midpoint, log loss | pass | 0.014553492592778 | 50 | Ordinary log. N=444, baseline 0.6079775871, candidate 0.5934240945. |
| Sphere midpoint, Brier loss | pass | 0.0073809345198681 | 50 | Sphere brier. N=444, baseline 0.2064299336, candidate 0.1990489991. |
| Sphere midpoint, log loss | pass | 0.017381210348767 | 50 | Sphere log. N=444, baseline 0.6042173128, candidate 0.5868361024. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.208176632, candidate 0.2018509692. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.6042173128, candidate 0.5868361024. Score 0.017381210348767. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24758

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21758](../../question_series/browse/lifetime_enrichment.md#phase-21758) · [Earlier phase 21758](../../question_series/browse/lifetime_enrichment.md#phase-21758) (four_fail) · Follow [24759](#phase-24759) / [24760](#phase-24760)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.029946051691627 | 20 | Cross-fitted calibration. N=500, baseline 0.1772918127, candidate 0.147345761. |
| Evaluation Brier loss | pass | 0.026611011520149 | 48 | Evaluation. N=500, baseline 0.1853773974, candidate 0.1587663859. |
| Evaluation squared angular loss | pass | 0.064664956831107 | 48 | Evaluation angular loss. N=500, baseline 0.4670189593, candidate 0.4023540024. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02065065, unscored, 0.02326539, 0.03424418. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1772918127, candidate 0.147345761. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02065065, unscored, 0.02326539, 0.03424418. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24759 and 24760. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24759

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24758](#phase-24758) · [Earlier phase 21759](../../question_series/browse/lifetime_compression.md#phase-21759) (four_fail) · Follow [24761](#phase-24761)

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
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24761. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24760

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24758](#phase-24758) · [Earlier phase 21760](../../question_series/browse/lifetime_sphere.md#phase-21760) (four_pass) · Follow [24762](#phase-24762)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.45511363636364 | 100 | Clue absent 51/352, present 60/100; direction +1. |
| Evaluation rate difference | pass | 0.41558139534884 | 100 | Clue absent 60/344, present 59/100; direction +1. |
| Matched evaluation difference | pass | 0.41491543917076 | 444 | Matched 444/444 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.40558139534884 | 100 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 51/352, present 60/100; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.40558139534884. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24762. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24761

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24759](#phase-24759) · [Earlier phase 21761](../../question_series/browse/lifetime_erasure.md#phase-21761) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.007079716784673 | 24 | Ordinary brier. N=56, baseline 0.09589754269, candidate 0.08881782591. |
| Ordinary midpoint, log loss | pass | 0.041851380430115 | 24 | Ordinary log. N=56, baseline 0.3418395153, candidate 0.2999881348. |
| Sphere midpoint, Brier loss | pass | 0.0071580053102681 | 24 | Sphere brier. N=56, baseline 0.09589754269, candidate 0.08873953738. |
| Sphere midpoint, log loss | pass | 0.044049451367315 | 24 | Sphere log. N=56, baseline 0.3418395153, candidate 0.2977900639. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.09589754269, candidate 0.08881782591. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=56, baseline 0.3418395153, candidate 0.2977900639. Score 0.044049451367315. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24762

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24760](#phase-24760) · [Earlier phase 21762](../../question_series/browse/lifetime_overlap.md#phase-21762) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0016914691032348 | 50 | Ordinary brier. N=444, baseline 0.1727218202, candidate 0.1710303511. |
| Ordinary midpoint, log loss | pass | 0.0059688176111816 | 50 | Ordinary log. N=444, baseline 0.5249407665, candidate 0.5189719489. |
| Sphere midpoint, Brier loss | pass | 0.0023608519469498 | 50 | Sphere brier. N=444, baseline 0.1730645404, candidate 0.1707036885. |
| Sphere midpoint, log loss | pass | 0.0078064350736952 | 50 | Sphere log. N=444, baseline 0.5255556536, candidate 0.5177492185. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · both [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=444, baseline 0.1727218202, candidate 0.1710303511. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=444, baseline 0.5255556536, candidate 0.5177492185. Score 0.0078064350736952. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24763

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21763](../../question_series/browse/lifetime_enrichment.md#phase-21763) · [Earlier phase 21763](../../question_series/browse/lifetime_enrichment.md#phase-21763) (mixed) · Follow [24764](#phase-24764) / [24765](#phase-24765)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.012322122946601 | 20 | Cross-fitted calibration. N=500, baseline 0.2401867774, candidate 0.2278646545. |
| Evaluation Brier loss | pass | 0.0045041996327588 | 50 | Evaluation. N=500, baseline 0.2492079283, candidate 0.2447037287. |
| Evaluation squared angular loss | pass | 0.014142364852801 | 50 | Evaluation angular loss. N=500, baseline 0.6097647521, candidate 0.5956223873. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.006231693, unscored, 0.008365137, 0.0008462375. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2401867774, candidate 0.2278646545. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a biased equilibrium input]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.006231693, unscored, 0.008365137, 0.0008462375. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24764 and 24765. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24764

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24763](#phase-24763) · [Earlier phase 21764](../../question_series/browse/lifetime_compression.md#phase-21764) (four_fail) · Follow [24766](#phase-24766)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.328 | 50 | Clue absent 143/250, present 45/50; direction +1. |
| Evaluation rate difference | pass | 0.276 | 50 | Clue absent 126/250, present 39/50; direction +1. |
| Matched evaluation difference | pass | 0.276 | 300 | Matched 300/300 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.256 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 143/250, present 45/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.256. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24766. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24765

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24763](#phase-24763) · [Earlier phase 21765](../../question_series/browse/lifetime_sphere.md#phase-21765) (four_fail) · Follow [24767](#phase-24767)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22 | 50 | Clue absent 90/150, present 19/50; direction -1. |
| Evaluation rate difference | fail | 0.053333333333333 | 50 | Clue absent 92/150, present 28/50; direction -1. |
| Matched evaluation difference | fail | 0.053333333333333 | 200 | Matched 200/200 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.033333333333333 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 90/150, present 19/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.033333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24767. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24766

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24764](#phase-24764) · [Earlier phase 21766](../../question_series/browse/lifetime_erasure.md#phase-21766) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0075781707554904 | 24 | Ordinary brier. N=300, baseline 0.2445096847, candidate 0.2369315139. |
| Ordinary midpoint, log loss | pass | 0.01664960098861 | 24 | Ordinary log. N=300, baseline 0.6809613072, candidate 0.6643117062. |
| Sphere midpoint, Brier loss | pass | 0.0080797530125336 | 24 | Sphere brier. N=300, baseline 0.2444692811, candidate 0.2363895281. |
| Sphere midpoint, log loss | pass | 0.018368259329358 | 24 | Sphere log. N=300, baseline 0.6808318453, candidate 0.662463586. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.2445096847, candidate 0.2369315139. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.6808318453, candidate 0.662463586. Score 0.018368259329358. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24767

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24765](#phase-24765) · [Earlier phase 21767](../../question_series/browse/lifetime_overlap.md#phase-21767) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.022062423656837 | 24 | Ordinary brier. N=200, baseline 0.2430694225, candidate 0.2210069988. |
| Ordinary midpoint, log loss | pass | 0.045072892304512 | 24 | Ordinary log. N=200, baseline 0.6792019377, candidate 0.6341290454. |
| Sphere midpoint, Brier loss | pass | 0.022396894705117 | 24 | Sphere brier. N=200, baseline 0.2430864698, candidate 0.2206895751. |
| Sphere midpoint, log loss | pass | 0.045789808961039 | 24 | Sphere log. N=200, baseline 0.6792360018, candidate 0.6334461929. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.2430694225, candidate 0.2210069988. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=200, baseline 0.6792360018, candidate 0.6334461929. Score 0.045789808961039. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24768

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21768](../../question_series/browse/lifetime_enrichment.md#phase-21768) · [Earlier phase 21768](../../question_series/browse/lifetime_enrichment.md#phase-21768) (mixed) · Follow [24769](#phase-24769) / [24770](#phase-24770)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0059643341531199 | 20 | Cross-fitted calibration. N=500, baseline 0.1787233567, candidate 0.1727590226. |
| Evaluation Brier loss | pass | 0.0066462803068579 | 50 | Evaluation. N=500, baseline 0.1884239608, candidate 0.1817776805. |
| Evaluation squared angular loss | pass | 0.018394928376258 | 50 | Evaluation angular loss. N=500, baseline 0.4750224763, candidate 0.456627548. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.006638293, unscored, 0.006767933, 0.006593442. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1787233567, candidate 0.1727590226. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a biased equilibrium input]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.006638293, unscored, 0.006767933, 0.006593442. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24769 and 24770. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24769

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24768](#phase-24768) · [Earlier phase 21769](../../question_series/browse/lifetime_compression.md#phase-21769) (four_fail) · Follow [24771](#phase-24771)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28 | 50 | Clue absent 75/250, present 1/50; direction -1. |
| Evaluation rate difference | pass | 0.28 | 50 | Clue absent 75/250, present 1/50; direction -1. |
| Matched evaluation difference | pass | 0.28 | 300 | Matched 300/300 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 75/250, present 1/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24771. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24770

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24768](#phase-24768) · [Earlier phase 21770](../../question_series/browse/lifetime_sphere.md#phase-21770) (mixed) · Follow [24772](#phase-24772)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0066666666666667 | 50 | Clue absent 29/150, present 10/50; direction +1. |
| Evaluation rate difference | fail | 0.046666666666667 | 50 | Clue absent 35/150, present 14/50; direction +1. |
| Matched evaluation difference | fail | 0.046666666666667 | 200 | Matched 200/200 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.026666666666667 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 29/150, present 10/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.026666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24772. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24771

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24769](#phase-24769) · [Earlier phase 21771](../../question_series/browse/lifetime_erasure.md#phase-21771) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013716429820286 | 24 | Ordinary brier. N=300, baseline 0.1811613077, candidate 0.1797896647. |
| Ordinary midpoint, log loss | pass | 0.0030847466709072 | 24 | Ordinary log. N=300, baseline 0.5415761567, candidate 0.53849141. |
| Sphere midpoint, Brier loss | pass | 0.0012934568616668 | 24 | Sphere brier. N=300, baseline 0.180295543, candidate 0.1790020862. |
| Sphere midpoint, log loss | pass | 0.0027918710110982 | 24 | Sphere log. N=300, baseline 0.5377230454, candidate 0.5349311744. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.1811613077, candidate 0.1797896647. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.5377230454, candidate 0.5349311744. Score 0.0027918710110982. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24772

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24770](#phase-24770) · [Earlier phase 21772](../../question_series/browse/lifetime_overlap.md#phase-21772) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0038549593177589 | 50 | Ordinary brier. N=200, baseline 0.187167681, candidate 0.1910226403. |
| Ordinary midpoint, log loss | fail | -0.012436289817558 | 50 | Ordinary log. N=200, baseline 0.563315303, candidate 0.5757515929. |
| Sphere midpoint, Brier loss | fail | -0.0038969452784434 | 50 | Sphere brier. N=200, baseline 0.1871685023, candidate 0.1910654476. |
| Sphere midpoint, log loss | fail | -0.012587707455752 | 50 | Sphere log. N=200, baseline 0.5633178593, candidate 0.5759055667. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.187167681, candidate 0.1910226403. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [true rotation time above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=200, baseline 0.5633178593, candidate 0.5759055667. Score -0.012587707455752. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
