# Identification of ion-pair lifetimes · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24773

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21773](../../question_series/browse/lifetime_enrichment.md#phase-21773) · [Earlier phase 21773](../../question_series/browse/lifetime_enrichment.md#phase-21773) (four_pass) · Follow [24774](#phase-24774) / [24775](#phase-24775)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044662720210071 | 8 | Cross-fitted calibration. N=500, baseline 0.2331900786, candidate 0.1885273584. |
| Evaluation Brier loss | pass | 0.060936603849265 | 26 | Evaluation. N=500, baseline 0.2503135227, candidate 0.1893769189. |
| Evaluation squared angular loss | pass | 0.12605714959307 | 26 | Evaluation angular loss. N=500, baseline 0.6067036519, candidate 0.4806465023. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06829334, unscored, 0.06082597, 0.05363518. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2331900786, candidate 0.1885273584. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06829334, unscored, 0.06082597, 0.05363518. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24774 and 24775. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24774

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24773](#phase-24773) · [Earlier phase 21774](../../question_series/browse/lifetime_compression.md#phase-21774) (four_fail) · Follow [24776](#phase-24776)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.54391891891892 | 74 | Clue absent 225/296, present 16/74; direction -1. |
| Evaluation rate difference | pass | 0.63141025641026 | 78 | Clue absent 221/312, present 6/78; direction -1. |
| Matched evaluation difference | pass | 0.64102564102564 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.61858974358974 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 225/296, present 16/74; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.61858974358974. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24776. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24775

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24773](#phase-24773) · [Earlier phase 21775](../../question_series/browse/lifetime_sphere.md#phase-21775) (four_fail) · Follow [24777](#phase-24777)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.49038461538462 | 26 | Clue absent 55/104, present 1/26; direction -1. |
| Evaluation rate difference | pass | 0.60227272727273 | 22 | Clue absent 57/88, present 1/22; direction -1. |
| Matched evaluation difference | pass | 0.60606060606061 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55681818181818 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 55/104, present 1/26; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55681818181818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24777. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24776

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24774](#phase-24774) · [Earlier phase 21776](../../question_series/browse/lifetime_erasure.md#phase-21776) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0058693788728377 | 36 | Ordinary brier. N=390, baseline 0.2051987406, candidate 0.1993293618. |
| Ordinary midpoint, log loss | pass | 0.014369688094721 | 36 | Ordinary log. N=390, baseline 0.6012761326, candidate 0.5869064445. |
| Sphere midpoint, Brier loss | pass | 0.0064522683775545 | 36 | Sphere brier. N=390, baseline 0.2041772992, candidate 0.1977250308. |
| Sphere midpoint, log loss | pass | 0.01581785778581 | 36 | Sphere log. N=390, baseline 0.599192438, candidate 0.5833745802. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.2051987406, candidate 0.1993293618. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=390, baseline 0.599192438, candidate 0.5833745802. Score 0.01581785778581. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24777

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24775](#phase-24775) · [Earlier phase 21777](../../question_series/browse/lifetime_overlap.md#phase-21777) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.042163985364902 | 10 | Ordinary brier. N=110, baseline 0.2215811108, candidate 0.1794171254. |
| Ordinary midpoint, log loss | pass | 0.085475074783329 | 10 | Ordinary log. N=110, baseline 0.6307531298, candidate 0.545278055. |
| Sphere midpoint, Brier loss | pass | 0.044826529280309 | 10 | Sphere brier. N=110, baseline 0.2192465518, candidate 0.1744200225. |
| Sphere midpoint, log loss | pass | 0.090887310869374 | 10 | Sphere log. N=110, baseline 0.6240841661, candidate 0.5331968553. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.2215811108, candidate 0.1794171254. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=110, baseline 0.6240841661, candidate 0.5331968553. Score 0.090887310869374. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24778

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21778](../../question_series/browse/lifetime_enrichment.md#phase-21778) · [Earlier phase 21778](../../question_series/browse/lifetime_enrichment.md#phase-21778) (mixed) · Follow [24779](#phase-24779) / [24780](#phase-24780)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.031879447191262 | 8 | Cross-fitted calibration. N=500, baseline 0.1779995753, candidate 0.1461201281. |
| Evaluation Brier loss | pass | 0.028895000659332 | 26 | Evaluation. N=500, baseline 0.1941027967, candidate 0.165207796. |
| Evaluation squared angular loss | pass | 0.070594537948427 | 26 | Evaluation angular loss. N=500, baseline 0.4822266822, candidate 0.4116321443. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02251263, unscored, 0.02524166, 0.03710404. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1779995753, candidate 0.1461201281. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02251263, unscored, 0.02524166, 0.03710404. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24779 and 24780. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24779

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24778](#phase-24778) · [Earlier phase 21779](../../question_series/browse/lifetime_compression.md#phase-21779) (four_fail) · Follow [24781](#phase-24781)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.46283783783784 | 74 | Clue absent 31/296, present 42/74; direction +1. |
| Evaluation rate difference | pass | 0.48397435897436 | 78 | Clue absent 53/312, present 51/78; direction +1. |
| Matched evaluation difference | pass | 0.47863247863248 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.47115384615385 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 31/296, present 42/74; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.47115384615385. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24781. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24780

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24778](#phase-24778) · [Earlier phase 21780](../../question_series/browse/lifetime_sphere.md#phase-21780) (mixed) · Follow [24782](#phase-24782)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.46153846153846 | 26 | Clue absent 24/104, present 18/26; direction +1. |
| Evaluation rate difference | pass | 0.21590909090909 | 22 | Clue absent 13/88, present 8/22; direction +1. |
| Matched evaluation difference | pass | 0.21212121212121 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17045454545455 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 24/104, present 18/26; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17045454545455. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24782. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24781

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24779](#phase-24779) · [Earlier phase 21781](../../question_series/browse/lifetime_erasure.md#phase-21781) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0019279915377041 | 36 | Ordinary brier. N=390, baseline 0.173069304, candidate 0.1711413125. |
| Ordinary midpoint, log loss | pass | 0.0079162179927463 | 36 | Ordinary log. N=390, baseline 0.5245703229, candidate 0.5166541049. |
| Sphere midpoint, Brier loss | pass | 0.0022776979255947 | 36 | Sphere brier. N=390, baseline 0.1742206965, candidate 0.1719429986. |
| Sphere midpoint, log loss | pass | 0.0092372863166171 | 36 | Sphere log. N=390, baseline 0.5271815156, candidate 0.5179442293. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.173069304, candidate 0.1711413125. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=390, baseline 0.5271815156, candidate 0.5179442293. Score 0.0092372863166171. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24782

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24780](#phase-24780) · [Earlier phase 21782](../../question_series/browse/lifetime_overlap.md#phase-21782) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.013749429049809 | 10 | Ordinary brier. N=110, baseline 0.16475084, candidate 0.151001411. |
| Ordinary midpoint, log loss | pass | 0.034748263182821 | 10 | Ordinary log. N=110, baseline 0.5129985696, candidate 0.4782503065. |
| Sphere midpoint, Brier loss | pass | 0.015283138042115 | 10 | Sphere brier. N=110, baseline 0.1645297111, candidate 0.149246573. |
| Sphere midpoint, log loss | pass | 0.039308777132559 | 10 | Sphere log. N=110, baseline 0.5124384905, candidate 0.4731297133. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.16475084, candidate 0.151001411. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=110, baseline 0.5124384905, candidate 0.4731297133. Score 0.039308777132559. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24783

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21783](../../question_series/browse/lifetime_enrichment.md#phase-21783) · [Earlier phase 21783](../../question_series/browse/lifetime_enrichment.md#phase-21783) (four_pass) · Follow [24784](#phase-24784) / [24785](#phase-24785)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.046300234996436 | 10 | Cross-fitted calibration. N=500, baseline 0.2200278848, candidate 0.1737276498. |
| Evaluation Brier loss | pass | 0.063618920840635 | 26 | Evaluation. N=500, baseline 0.227289435, candidate 0.1636705142. |
| Evaluation squared angular loss | pass | 0.13441950205448 | 26 | Evaluation angular loss. N=500, baseline 0.5632907862, candidate 0.4288712842. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.07041146, unscored, 0.06543102, 0.05592033. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2200278848, candidate 0.1737276498. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.07041146, unscored, 0.06543102, 0.05592033. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24784 and 24785. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24784

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24783](#phase-24783) · [Earlier phase 21784](../../question_series/browse/lifetime_compression.md#phase-21784) (four_fail) · Follow [24786](#phase-24786)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.59797297297297 | 74 | Clue absent 237/296, present 15/74; direction -1. |
| Evaluation rate difference | pass | 0.69230769230769 | 78 | Clue absent 244/312, present 7/78; direction -1. |
| Matched evaluation difference | pass | 0.6965811965812 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.67948717948718 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 237/296, present 15/74; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.67948717948718. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24786. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24785

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24783](#phase-24783) · [Earlier phase 21785](../../question_series/browse/lifetime_sphere.md#phase-21785) (four_pass) · Follow [24787](#phase-24787)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33653846153846 | 26 | Clue absent 43/104, present 2/26; direction -1. |
| Evaluation rate difference | pass | 0.38636363636364 | 22 | Clue absent 34/88, present 0/22; direction -1. |
| Matched evaluation difference | pass | 0.40909090909091 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.34090909090909 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 43/104, present 2/26; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.34090909090909. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24787. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24786

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24784](#phase-24784) · [Earlier phase 21786](../../question_series/browse/lifetime_erasure.md#phase-21786) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00024913760393111 | 36 | Ordinary brier. N=390, baseline 0.1791487286, candidate 0.178899591. |
| Ordinary midpoint, log loss | pass | 0.0010236684229068 | 36 | Ordinary log. N=390, baseline 0.5445643572, candidate 0.5435406888. |
| Sphere midpoint, Brier loss | pass | 0.00025045049305852 | 36 | Sphere brier. N=390, baseline 0.1779092565, candidate 0.1776588061. |
| Sphere midpoint, log loss | pass | 0.0011074139396381 | 36 | Sphere log. N=390, baseline 0.5419637841, candidate 0.5408563701. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.1791487286, candidate 0.178899591. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=390, baseline 0.5419637841, candidate 0.5408563701. Score 0.0011074139396381. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24787

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24785](#phase-24785) · [Earlier phase 21787](../../question_series/browse/lifetime_overlap.md#phase-21787) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00038823820066994 | 26 | Ordinary brier. N=110, baseline 0.1993706398, candidate 0.1989824016. |
| Ordinary midpoint, log loss | pass | 0.00058023072196955 | 26 | Ordinary log. N=110, baseline 0.5834093445, candidate 0.5828291138. |
| Sphere midpoint, Brier loss | pass | 0.00026739938582809 | 26 | Sphere brier. N=110, baseline 0.198091935, candidate 0.1978245356. |
| Sphere midpoint, log loss | pass | 0.00025096245913092 | 26 | Sphere log. N=110, baseline 0.5795853405, candidate 0.5793343781. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.1993706398, candidate 0.1989824016. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=110, baseline 0.5795853405, candidate 0.5793343781. Score 0.00025096245913092. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24788

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21788](../../question_series/browse/lifetime_enrichment.md#phase-21788) · [Earlier phase 21788](../../question_series/browse/lifetime_enrichment.md#phase-21788) (four_fail) · Follow [24789](#phase-24789) / [24790](#phase-24790)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.032448672071987 | 10 | Cross-fitted calibration. N=500, baseline 0.1767134958, candidate 0.1442648237. |
| Evaluation Brier loss | pass | 0.027413025255244 | 26 | Evaluation. N=500, baseline 0.1805824174, candidate 0.1531693922. |
| Evaluation squared angular loss | pass | 0.070272035301515 | 26 | Evaluation angular loss. N=500, baseline 0.4560961011, candidate 0.3858240658. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02094939, unscored, 0.02189909, 0.03663363. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1767134958, candidate 0.1442648237. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02094939, unscored, 0.02189909, 0.03663363. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24789 and 24790. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24789

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24788](#phase-24788) · [Earlier phase 21789](../../question_series/browse/lifetime_compression.md#phase-21789) (four_fail) · Follow [24791](#phase-24791)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.42567567567568 | 74 | Clue absent 30/296, present 39/74; direction +1. |
| Evaluation rate difference | pass | 0.45192307692308 | 78 | Clue absent 35/312, present 44/78; direction +1. |
| Matched evaluation difference | pass | 0.44444444444444 | 312 | Matched 312/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.43910256410256 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/296, present 39/74; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.43910256410256. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24791. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24790

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24788](#phase-24788) · [Earlier phase 21790](../../question_series/browse/lifetime_sphere.md#phase-21790) (mixed) · Follow [24792](#phase-24792)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.56730769230769 | 26 | Clue absent 25/104, present 21/26; direction +1. |
| Evaluation rate difference | pass | 0.32954545454545 | 22 | Clue absent 31/88, present 15/22; direction +1. |
| Matched evaluation difference | pass | 0.33333333333333 | 88 | Matched 88/110 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28409090909091 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 25/104, present 21/26; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28409090909091. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24792. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24791

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24789](#phase-24789) · [Earlier phase 21791](../../question_series/browse/lifetime_erasure.md#phase-21791) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0083873439407421 | 36 | Ordinary brier. N=390, baseline 0.13829515, candidate 0.1299078061. |
| Ordinary midpoint, log loss | pass | 0.017010714965995 | 36 | Ordinary log. N=390, baseline 0.4392707115, candidate 0.4222599966. |
| Sphere midpoint, Brier loss | pass | 0.008817298211192 | 36 | Sphere brier. N=390, baseline 0.1390154502, candidate 0.1301981519. |
| Sphere midpoint, log loss | pass | 0.017986915651762 | 36 | Sphere log. N=390, baseline 0.4406015564, candidate 0.4226146408. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.13829515, candidate 0.1299078061. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=390, baseline 0.4406015564, candidate 0.4226146408. Score 0.017986915651762. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24792

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24790](#phase-24790) · [Earlier phase 21792](../../question_series/browse/lifetime_overlap.md#phase-21792) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0073918250800095 | 10 | Ordinary brier. N=110, baseline 0.2304630861, candidate 0.2378549112. |
| Ordinary midpoint, log loss | fail | -0.018952866825646 | 10 | Ordinary log. N=110, baseline 0.6542018112, candidate 0.6731546781. |
| Sphere midpoint, Brier loss | fail | -0.0083445200867303 | 10 | Sphere brier. N=110, baseline 0.2302312251, candidate 0.2385757452. |
| Sphere midpoint, log loss | fail | -0.021779992597975 | 10 | Sphere log. N=110, baseline 0.6537704809, candidate 0.6755504735. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=110, baseline 0.2304630861, candidate 0.2378549112. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=110, baseline 0.6537704809, candidate 0.6755504735. Score -0.021779992597975. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24793

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21793](../../question_series/browse/lifetime_enrichment.md#phase-21793) · [Earlier phase 21793](../../question_series/browse/lifetime_enrichment.md#phase-21793) (four_pass) · Follow [24794](#phase-24794) / [24795](#phase-24795)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.040286158960438 | 20 | Cross-fitted calibration. N=500, baseline 0.2307200817, candidate 0.1904339228. |
| Evaluation Brier loss | pass | 0.056669933416619 | 50 | Evaluation. N=500, baseline 0.2395384338, candidate 0.1828685004. |
| Evaluation squared angular loss | pass | 0.11823913285391 | 50 | Evaluation angular loss. N=500, baseline 0.5889542925, candidate 0.4707151597. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06374327, unscored, 0.05576748, 0.05004783. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2307200817, candidate 0.1904339228. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06374327, unscored, 0.05576748, 0.05004783. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24794 and 24795. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24794

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24793](#phase-24793) · [Earlier phase 21794](../../question_series/browse/lifetime_compression.md#phase-21794) (four_fail) · Follow [24796](#phase-24796)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.48 | 50 | Clue absent 190/250, present 14/50; direction -1. |
| Evaluation rate difference | pass | 0.644 | 50 | Clue absent 186/250, present 5/50; direction -1. |
| Matched evaluation difference | pass | 0.644 | 300 | Matched 300/300 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.624 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 190/250, present 14/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.624. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24796. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24795

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24793](#phase-24793) · [Earlier phase 21795](../../question_series/browse/lifetime_sphere.md#phase-21795) (mixed) · Follow [24797](#phase-24797)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.54 | 50 | Clue absent 90/150, present 3/50; direction -1. |
| Evaluation rate difference | pass | 0.57333333333333 | 50 | Clue absent 92/150, present 2/50; direction -1. |
| Matched evaluation difference | pass | 0.57333333333333 | 200 | Matched 200/200 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55333333333333 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 90/150, present 3/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24797. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24796

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24794](#phase-24794) · [Earlier phase 21796](../../question_series/browse/lifetime_erasure.md#phase-21796) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.014990881126182 | 24 | Ordinary brier. N=300, baseline 0.1985358042, candidate 0.1835449231. |
| Ordinary midpoint, log loss | pass | 0.038286657186969 | 24 | Ordinary log. N=300, baseline 0.5861151686, candidate 0.5478285115. |
| Sphere midpoint, Brier loss | pass | 0.016457002156905 | 24 | Sphere brier. N=300, baseline 0.1982961888, candidate 0.1818391866. |
| Sphere midpoint, log loss | pass | 0.042279419525697 | 24 | Sphere log. N=300, baseline 0.5856185344, candidate 0.5433391148. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.1985358042, candidate 0.1835449231. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.5856185344, candidate 0.5433391148. Score 0.042279419525697. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24797

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24795](#phase-24795) · [Earlier phase 21797](../../question_series/browse/lifetime_overlap.md#phase-21797) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.012322931386963 | 24 | Ordinary brier. N=200, baseline 0.2052678167, candidate 0.1929448853. |
| Ordinary midpoint, log loss | pass | 0.0246903316147 | 24 | Ordinary log. N=200, baseline 0.5981646389, candidate 0.5734743073. |
| Sphere midpoint, Brier loss | pass | 0.012499539827963 | 24 | Sphere brier. N=200, baseline 0.2020088224, candidate 0.1895092826. |
| Sphere midpoint, log loss | pass | 0.02486326488285 | 24 | Sphere log. N=200, baseline 0.5895358049, candidate 0.56467254. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.2052678167, candidate 0.1929448853. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=200, baseline 0.5895358049, candidate 0.56467254. Score 0.02486326488285. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24798

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21798](../../question_series/browse/lifetime_enrichment.md#phase-21798) · [Earlier phase 21798](../../question_series/browse/lifetime_enrichment.md#phase-21798) (four_fail) · Follow [24799](#phase-24799) / [24800](#phase-24800)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.032862191506955 | 20 | Cross-fitted calibration. N=500, baseline 0.1705526304, candidate 0.1376904389. |
| Evaluation Brier loss | pass | 0.022090210253794 | 50 | Evaluation. N=500, baseline 0.1844003982, candidate 0.162310188. |
| Evaluation squared angular loss | pass | 0.059955237562262 | 50 | Evaluation angular loss. N=500, baseline 0.4623892324, candidate 0.4024339948. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.01601868, unscored, 0.01344785, 0.03248293. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1705526304, candidate 0.1376904389. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.01601868, unscored, 0.01344785, 0.03248293. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24799 and 24800. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24799

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24798](#phase-24798) · [Earlier phase 21799](../../question_series/browse/lifetime_compression.md#phase-21799) (four_fail) · Follow [24801](#phase-24801)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.296 | 50 | Clue absent 26/250, present 20/50; direction +1. |
| Evaluation rate difference | pass | 0.436 | 50 | Clue absent 31/250, present 28/50; direction +1. |
| Matched evaluation difference | pass | 0.436 | 300 | Matched 300/300 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.416 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 26/250, present 20/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.416. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24801. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24800

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24798](#phase-24798) · [Earlier phase 21800](../../question_series/browse/lifetime_sphere.md#phase-21800) (mixed) · Follow [24802](#phase-24802)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.60666666666667 | 50 | Clue absent 29/150, present 40/50; direction +1. |
| Evaluation rate difference | pass | 0.38666666666667 | 50 | Clue absent 35/150, present 31/50; direction +1. |
| Matched evaluation difference | pass | 0.38666666666667 | 200 | Matched 200/200 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36666666666667 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 29/150, present 40/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24802. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24801

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24799](#phase-24799) · [Earlier phase 21801](../../question_series/browse/lifetime_erasure.md#phase-21801) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0045544768157416 | 24 | Ordinary brier. N=300, baseline 0.1448500353, candidate 0.1402955584. |
| Ordinary midpoint, log loss | pass | 0.0071433532278739 | 24 | Ordinary log. N=300, baseline 0.4557994189, candidate 0.4486560657. |
| Sphere midpoint, Brier loss | pass | 0.0045707435974993 | 24 | Sphere brier. N=300, baseline 0.1457164598, candidate 0.1411457162. |
| Sphere midpoint, log loss | pass | 0.0074379920555842 | 24 | Sphere log. N=300, baseline 0.457961784, candidate 0.450523792. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.1448500353, candidate 0.1402955584. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.457961784, candidate 0.450523792. Score 0.0074379920555842. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24802

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24800](#phase-24800) · [Earlier phase 21802](../../question_series/browse/lifetime_overlap.md#phase-21802) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0032520585095408 | 24 | Ordinary brier. N=200, baseline 0.1947328556, candidate 0.1914807971. |
| Ordinary midpoint, log loss | pass | 0.0056665672570519 | 24 | Ordinary log. N=200, baseline 0.5774802019, candidate 0.5718136346. |
| Sphere midpoint, Brier loss | pass | 0.0041894143069832 | 24 | Sphere brier. N=200, baseline 0.1943564588, candidate 0.1901670445. |
| Sphere midpoint, log loss | pass | 0.0075614120603327 | 24 | Sphere log. N=200, baseline 0.5766204912, candidate 0.5690590792. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.1947328556, candidate 0.1914807971. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=200, baseline 0.5766204912, candidate 0.5690590792. Score 0.0075614120603327. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24803

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21803](../../question_series/browse/lifetime_enrichment.md#phase-21803) · [Earlier phase 21803](../../question_series/browse/lifetime_enrichment.md#phase-21803) (four_fail) · Follow [24804](#phase-24804) / [24805](#phase-24805)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.021150724795963 | 32 | Cross-fitted calibration. N=500, baseline 0.2356850804, candidate 0.2145343556. |
| Evaluation Brier loss | pass | 0.0026237073543204 | 104 | Evaluation. N=500, baseline 0.2347039517, candidate 0.2320802443. |
| Evaluation squared angular loss | pass | 0.016379700766179 | 104 | Evaluation angular loss. N=500, baseline 0.5850626343, candidate 0.5686829335. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.000939853, unscored, 0.01573284, -0.0003672965. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2356850804, candidate 0.2145343556. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.000939853, unscored, 0.01573284, -0.0003672965. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24804 and 24805. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24804

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24803](#phase-24803) · [Earlier phase 21804](../../question_series/browse/lifetime_compression.md#phase-21804) (four_fail) · Follow [24806](#phase-24806)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27397260273973 | 146 | Clue absent 57/146, present 97/146; direction +1. |
| Evaluation rate difference | pass | 0.17901234567901 | 162 | Clue absent 65/162, present 94/162; direction +1. |
| Matched evaluation difference | pass | 0.17901234567901 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17283950617284 | 162 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 57/146, present 97/146; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17283950617284. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24806. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24805

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24803](#phase-24803) · [Earlier phase 21805](../../question_series/browse/lifetime_sphere.md#phase-21805) (four_pass) · Follow [24807](#phase-24807)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31730769230769 | 104 | Clue absent 55/104, present 88/104; direction +1. |
| Evaluation rate difference | pass | 0.13636363636364 | 88 | Clue absent 57/88, present 69/88; direction +1. |
| Matched evaluation difference | pass | 0.13636363636364 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.125 | 88 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 55/104, present 88/104; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.125. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24807. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24806

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24804](#phase-24804) · [Earlier phase 21806](../../question_series/browse/lifetime_erasure.md#phase-21806) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0026928834048411 | 24 | Ordinary brier. N=324, baseline 0.2436977175, candidate 0.2410048341. |
| Ordinary midpoint, log loss | pass | 0.0056662223108778 | 24 | Ordinary log. N=324, baseline 0.680509945, candidate 0.6748437227. |
| Sphere midpoint, Brier loss | pass | 0.0028200044592131 | 24 | Sphere brier. N=324, baseline 0.2436897992, candidate 0.2408697947. |
| Sphere midpoint, log loss | pass | 0.005954716354948 | 24 | Sphere log. N=324, baseline 0.6804949024, candidate 0.674540186. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.2436977175, candidate 0.2410048341. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.6804949024, candidate 0.674540186. Score 0.005954716354948. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24807

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24805](#phase-24805) · [Earlier phase 21807](../../question_series/browse/lifetime_overlap.md#phase-21807) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.033421665281102 | 40 | Ordinary brier. N=176, baseline 0.1997275411, candidate 0.1663058759. |
| Ordinary midpoint, log loss | pass | 0.08102019382599 | 40 | Ordinary log. N=176, baseline 0.5875051851, candidate 0.5064849913. |
| Sphere midpoint, Brier loss | pass | 0.035861717613756 | 40 | Sphere brier. N=176, baseline 0.1995912395, candidate 0.1637295219. |
| Sphere midpoint, log loss | pass | 0.090968839674094 | 40 | Sphere log. N=176, baseline 0.5871635273, candidate 0.4961946877. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.1997275411, candidate 0.1663058759. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=176, baseline 0.5871635273, candidate 0.4961946877. Score 0.090968839674094. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24808

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21808](../../question_series/browse/lifetime_enrichment.md#phase-21808) · [Earlier phase 21808](../../question_series/browse/lifetime_enrichment.md#phase-21808) (four_pass) · Follow [24809](#phase-24809) / [24810](#phase-24810)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0064404543561501 | 32 | Cross-fitted calibration. N=500, baseline 0.1756381512, candidate 0.1691976969. |
| Evaluation Brier loss | pass | 0.0057031400435446 | 104 | Evaluation. N=500, baseline 0.1813470847, candidate 0.1756439447. |
| Evaluation squared angular loss | pass | 0.014781800491529 | 104 | Evaluation angular loss. N=500, baseline 0.4626404269, candidate 0.4478586264. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.007728638, unscored, 0.01700487, -0.001973223. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1756381512, candidate 0.1691976969. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.007728638, unscored, 0.01700487, -0.001973223. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24809 and 24810. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24809

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24808](#phase-24808) · [Earlier phase 21809](../../question_series/browse/lifetime_compression.md#phase-21809) (four_fail) · Follow [24811](#phase-24811)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20547945205479 | 146 | Clue absent 55/146, present 25/146; direction -1. |
| Evaluation rate difference | pass | 0.19753086419753 | 162 | Clue absent 67/162, present 35/162; direction -1. |
| Matched evaluation difference | pass | 0.19753086419753 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19135802469136 | 162 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 55/146, present 25/146; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19135802469136. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24811. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24810

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24808](#phase-24808) · [Earlier phase 21810](../../question_series/browse/lifetime_sphere.md#phase-21810) (four_pass) · Follow [24812](#phase-24812)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.125 | 104 | Clue absent 24/104, present 11/104; direction -1. |
| Evaluation rate difference | fail | 0.034090909090909 | 88 | Clue absent 13/88, present 10/88; direction -1. |
| Matched evaluation difference | fail | 0.034090909090909 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022727272727273 | 88 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 24/104, present 11/104; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022727272727273. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24812. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24811

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24809](#phase-24809) · [Earlier phase 21811](../../question_series/browse/lifetime_erasure.md#phase-21811) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012204284035657 | 24 | Ordinary brier. N=324, baseline 0.2098065374, candidate 0.208586109. |
| Ordinary midpoint, log loss | pass | 0.0037139686127462 | 24 | Ordinary log. N=324, baseline 0.6084568596, candidate 0.604742891. |
| Sphere midpoint, Brier loss | pass | 0.0014686211042982 | 24 | Sphere brier. N=324, baseline 0.2098849187, candidate 0.2084162976. |
| Sphere midpoint, log loss | pass | 0.004738504562768 | 24 | Sphere log. N=324, baseline 0.6086264961, candidate 0.6038879916. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.2098065374, candidate 0.208586109. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.6086264961, candidate 0.6038879916. Score 0.004738504562768. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24812

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24810](#phase-24810) · [Earlier phase 21812](../../question_series/browse/lifetime_overlap.md#phase-21812) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.009388397317894 | 40 | Ordinary brier. N=176, baseline 0.115103793, candidate 0.1057153957. |
| Ordinary midpoint, log loss | pass | 0.036290408134882 | 40 | Ordinary log. N=176, baseline 0.3927513955, candidate 0.3564609874. |
| Sphere midpoint, Brier loss | pass | 0.010096558015456 | 40 | Sphere brier. N=176, baseline 0.1150184309, candidate 0.1049218729. |
| Sphere midpoint, log loss | pass | 0.041377843906237 | 40 | Sphere log. N=176, baseline 0.3924483574, candidate 0.3510705135. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.115103793, candidate 0.1057153957. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=176, baseline 0.3924483574, candidate 0.3510705135. Score 0.041377843906237. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24813

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21813](../../question_series/browse/lifetime_enrichment.md#phase-21813) · [Earlier phase 21813](../../question_series/browse/lifetime_enrichment.md#phase-21813) (four_pass) · Follow [24814](#phase-24814) / [24815](#phase-24815)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.02079997596994 | 40 | Cross-fitted calibration. N=500, baseline 0.2428162915, candidate 0.2220163155. |
| Evaluation Brier loss | pass | 0.0035167671832798 | 104 | Evaluation. N=500, baseline 0.2450508502, candidate 0.241534083. |
| Evaluation squared angular loss | pass | 0.017040164756554 | 104 | Evaluation angular loss. N=500, baseline 0.6039272465, candidate 0.5868870818. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.0002509836, unscored, 0.01861641, -0.0002653058. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2428162915, candidate 0.2220163155. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.0002509836, unscored, 0.01861641, -0.0002653058. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24814 and 24815. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24814

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24813](#phase-24813) · [Earlier phase 21814](../../question_series/browse/lifetime_compression.md#phase-21814) (four_fail) · Follow [24816](#phase-24816)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25342465753425 | 146 | Clue absent 69/146, present 106/146; direction +1. |
| Evaluation rate difference | pass | 0.1358024691358 | 162 | Clue absent 88/162, present 110/162; direction +1. |
| Matched evaluation difference | pass | 0.1358024691358 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12962962962963 | 162 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 69/146, present 106/146; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12962962962963. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24816. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24815

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24813](#phase-24813) · [Earlier phase 21815](../../question_series/browse/lifetime_sphere.md#phase-21815) (mixed) · Follow [24817](#phase-24817)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.34615384615385 | 104 | Clue absent 43/104, present 79/104; direction +1. |
| Evaluation rate difference | pass | 0.21590909090909 | 88 | Clue absent 34/88, present 53/88; direction +1. |
| Matched evaluation difference | pass | 0.21590909090909 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20454545454545 | 88 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 43/104, present 79/104; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20454545454545. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24817. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24816

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24814](#phase-24814) · [Earlier phase 21816](../../question_series/browse/lifetime_erasure.md#phase-21816) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0078202898136751 | 24 | Ordinary brier. N=324, baseline 0.2332198764, candidate 0.2253995866. |
| Ordinary midpoint, log loss | pass | 0.017986741607285 | 24 | Ordinary log. N=324, baseline 0.6589003697, candidate 0.6409136281. |
| Sphere midpoint, Brier loss | pass | 0.008661220000835 | 24 | Sphere brier. N=324, baseline 0.233193865, candidate 0.224532645. |
| Sphere midpoint, log loss | pass | 0.020494642441459 | 24 | Sphere log. N=324, baseline 0.6588426786, candidate 0.6383480362. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.2332198764, candidate 0.2253995866. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.6588426786, candidate 0.6383480362. Score 0.020494642441459. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24817

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24815](#phase-24815) · [Earlier phase 21817](../../question_series/browse/lifetime_overlap.md#phase-21817) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00080915061667797 | 26 | Ordinary brier. N=176, baseline 0.2471989351, candidate 0.2480080857. |
| Ordinary midpoint, log loss | fail | -0.0018853629425906 | 26 | Ordinary log. N=176, baseline 0.6879448205, candidate 0.6898301834. |
| Sphere midpoint, Brier loss | fail | -0.00084336342249156 | 26 | Sphere brier. N=176, baseline 0.2474069348, candidate 0.2482502982. |
| Sphere midpoint, log loss | fail | -0.0020411468729178 | 26 | Sphere log. N=176, baseline 0.6884173824, candidate 0.6904585293. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.2471989351, candidate 0.2480080857. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.6884173824, candidate 0.6904585293. Score -0.0020411468729178. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24818

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21818](../../question_series/browse/lifetime_enrichment.md#phase-21818) · [Earlier phase 21818](../../question_series/browse/lifetime_enrichment.md#phase-21818) (mixed) · Follow [24819](#phase-24819) / [24820](#phase-24820)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0053844524410567 | 40 | Cross-fitted calibration. N=500, baseline 0.1811272485, candidate 0.1757427961. |
| Evaluation Brier loss | pass | 0.0028571369032933 | 104 | Evaluation. N=500, baseline 0.1893342714, candidate 0.1864771345. |
| Evaluation squared angular loss | pass | 0.011599487117105 | 104 | Evaluation angular loss. N=500, baseline 0.4779486172, candidate 0.4663491301. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.005655304, unscored, 0.006944877, -0.0019849. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1811272485, candidate 0.1757427961. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.005655304, unscored, 0.006944877, -0.0019849. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24819 and 24820. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24819

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24818](#phase-24818) · [Earlier phase 21819](../../question_series/browse/lifetime_compression.md#phase-21819) (four_fail) · Follow [24821](#phase-24821)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23287671232877 | 146 | Clue absent 54/146, present 20/146; direction -1. |
| Evaluation rate difference | pass | 0.12962962962963 | 162 | Clue absent 49/162, present 28/162; direction -1. |
| Matched evaluation difference | pass | 0.12962962962963 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12345679012346 | 162 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 54/146, present 20/146; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12345679012346. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24821. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24820

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24818](#phase-24818) · [Earlier phase 21820](../../question_series/browse/lifetime_sphere.md#phase-21820) (mixed) · Follow [24822](#phase-24822)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.086538461538462 | 104 | Clue absent 25/104, present 16/104; direction -1. |
| Evaluation rate difference | pass | 0.15909090909091 | 88 | Clue absent 31/88, present 17/88; direction -1. |
| Matched evaluation difference | pass | 0.15909090909091 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14772727272727 | 88 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 25/104, present 16/104; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14772727272727. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24822. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 24821

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24819](#phase-24819) · [Earlier phase 21821](../../question_series/browse/lifetime_erasure.md#phase-21821) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.002590742615728 | 24 | Ordinary brier. N=324, baseline 0.1773126824, candidate 0.1747219398. |
| Ordinary midpoint, log loss | pass | 0.0084059045945846 | 24 | Ordinary log. N=324, baseline 0.5377113988, candidate 0.5293054942. |
| Sphere midpoint, Brier loss | pass | 0.0031387216650023 | 24 | Sphere brier. N=324, baseline 0.1772259304, candidate 0.1740872087. |
| Sphere midpoint, log loss | pass | 0.011040222402794 | 24 | Sphere log. N=324, baseline 0.5374472428, candidate 0.5264070204. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.1773126824, candidate 0.1747219398. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.5374472428, candidate 0.5264070204. Score 0.011040222402794. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24822

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24820](#phase-24820) · [Earlier phase 21822](../../question_series/browse/lifetime_overlap.md#phase-21822) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0064289976028925 | 80 | Ordinary brier. N=176, baseline 0.2007913647, candidate 0.2072203623. |
| Ordinary midpoint, log loss | fail | -0.020890610005842 | 80 | Ordinary log. N=176, baseline 0.5926826209, candidate 0.6135732309. |
| Sphere midpoint, Brier loss | fail | -0.0065774097826423 | 80 | Sphere brier. N=176, baseline 0.2008513999, candidate 0.2074288096. |
| Sphere midpoint, log loss | fail | -0.021468351057873 | 80 | Sphere log. N=176, baseline 0.5928610553, candidate 0.6143294064. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.2007913647, candidate 0.2072203623. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [true rotation time above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.5928610553, candidate 0.6143294064. Score -0.021468351057873. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
