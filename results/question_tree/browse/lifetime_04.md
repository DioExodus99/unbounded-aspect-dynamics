# Identification of ion-pair lifetimes · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24823

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21823](../../question_series/browse/lifetime_enrichment.md#phase-21823) · [Earlier phase 21823](../../question_series/browse/lifetime_enrichment.md#phase-21823) (four_pass) · Follow [24824](#phase-24824) / [24825](#phase-24825)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.045164007199805 | 8 | Cross-fitted calibration. N=500, baseline 0.2322982856, candidate 0.1871342784. |
| Evaluation Brier loss | pass | 0.061444459385516 | 32 | Evaluation. N=500, baseline 0.2394503847, candidate 0.1780059253. |
| Evaluation squared angular loss | pass | 0.12860601407078 | 32 | Evaluation angular loss. N=500, baseline 0.5880517754, candidate 0.4594457614. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06882793, unscored, 0.06217537, 0.05369553. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2322982856, candidate 0.1871342784. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06882793, unscored, 0.06217537, 0.05369553. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24824 and 24825. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24824

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24823](#phase-24823) · [Earlier phase 21824](../../question_series/browse/lifetime_compression.md#phase-21824) (four_fail) · Follow [24826](#phase-24826)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.55514705882353 | 68 | Clue absent 211/272, present 15/68; direction -1. |
| Evaluation rate difference | pass | 0.65789473684211 | 76 | Clue absent 228/304, present 7/76; direction -1. |
| Matched evaluation difference | pass | 0.67105263157895 | 304 | Matched 304/380 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.64473684210526 | 76 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 211/272, present 15/68; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.64473684210526. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24826. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24825

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24823](#phase-24823) · [Earlier phase 21825](../../question_series/browse/lifetime_sphere.md#phase-21825) (mixed) · Follow [24827](#phase-24827)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.4765625 | 32 | Clue absent 69/128, present 2/32; direction -1. |
| Evaluation rate difference | pass | 0.52083333333333 | 24 | Clue absent 50/96, present 0/24; direction -1. |
| Matched evaluation difference | pass | 0.51388888888889 | 96 | Matched 96/120 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.47916666666667 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 69/128, present 2/32; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.47916666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24827. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24826

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24824](#phase-24824) · [Earlier phase 21826](../../question_series/browse/lifetime_erasure.md#phase-21826) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0058521128205866 | 34 | Ordinary brier. N=380, baseline 0.1922964256, candidate 0.1864443128. |
| Ordinary midpoint, log loss | pass | 0.015697729599499 | 34 | Ordinary log. N=380, baseline 0.573422527, candidate 0.5577247974. |
| Sphere midpoint, Brier loss | pass | 0.007605104110558 | 34 | Sphere brier. N=380, baseline 0.1913206892, candidate 0.1837155851. |
| Sphere midpoint, log loss | pass | 0.02015100539905 | 34 | Sphere log. N=380, baseline 0.5714073718, candidate 0.5512563664. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=380, baseline 0.1922964256, candidate 0.1864443128. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=380, baseline 0.5714073718, candidate 0.5512563664. Score 0.02015100539905. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24827

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24825](#phase-24825) · [Earlier phase 21827](../../question_series/browse/lifetime_overlap.md#phase-21827) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0080169946259101 | 16 | Ordinary brier. N=120, baseline 0.2138570072, candidate 0.2058400125. |
| Ordinary midpoint, log loss | pass | 0.015749853312107 | 16 | Ordinary log. N=120, baseline 0.6154083957, candidate 0.5996585424. |
| Sphere midpoint, Brier loss | pass | 0.007840578809593 | 16 | Sphere brier. N=120, baseline 0.2112336009, candidate 0.2033930221. |
| Sphere midpoint, log loss | pass | 0.015085958869722 | 16 | Sphere log. N=120, baseline 0.6083466413, candidate 0.5932606824. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=120, baseline 0.2138570072, candidate 0.2058400125. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=120, baseline 0.6083466413, candidate 0.5932606824. Score 0.015085958869722. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24828

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21828](../../question_series/browse/lifetime_enrichment.md#phase-21828) · [Earlier phase 21828](../../question_series/browse/lifetime_enrichment.md#phase-21828) (four_fail) · Follow [24829](#phase-24829) / [24830](#phase-24830)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.038764843845442 | 8 | Cross-fitted calibration. N=500, baseline 0.1792779023, candidate 0.1405130584. |
| Evaluation Brier loss | pass | 0.024978383998467 | 32 | Evaluation. N=500, baseline 0.1867495209, candidate 0.1617711369. |
| Evaluation squared angular loss | pass | 0.070564004197199 | 32 | Evaluation angular loss. N=500, baseline 0.4697307972, candidate 0.399166793. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.0220986, unscored, 0.0158571, 0.03241881. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1792779023, candidate 0.1405130584. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.0220986, unscored, 0.0158571, 0.03241881. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24829 and 24830. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24829

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24828](#phase-24828) · [Earlier phase 21829](../../question_series/browse/lifetime_compression.md#phase-21829) (four_fail) · Follow [24831](#phase-24831)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.58823529411765 | 68 | Clue absent 24/272, present 46/68; direction +1. |
| Evaluation rate difference | pass | 0.4375 | 76 | Clue absent 43/304, present 44/76; direction +1. |
| Matched evaluation difference | pass | 0.44298245614035 | 304 | Matched 304/380 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42434210526316 | 76 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 24/272, present 46/68; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42434210526316. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24831. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24830

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24828](#phase-24828) · [Earlier phase 21830](../../question_series/browse/lifetime_sphere.md#phase-21830) (mixed) · Follow [24832](#phase-24832)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1953125 | 32 | Clue absent 31/128, present 14/32; direction +1. |
| Evaluation rate difference | pass | 0.38541666666667 | 24 | Clue absent 23/96, present 15/24; direction +1. |
| Matched evaluation difference | pass | 0.34722222222222 | 96 | Matched 96/120 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.34375 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 31/128, present 14/32; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.34375. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24832. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24831

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24829](#phase-24829) · [Earlier phase 21831](../../question_series/browse/lifetime_erasure.md#phase-21831) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0037827833816339 | 34 | Ordinary brier. N=380, baseline 0.1497854416, candidate 0.1460026582. |
| Ordinary midpoint, log loss | pass | 0.014169906632619 | 34 | Ordinary log. N=380, baseline 0.4700646758, candidate 0.4558947691. |
| Sphere midpoint, Brier loss | pass | 0.0047432404033089 | 34 | Sphere brier. N=380, baseline 0.1502070486, candidate 0.1454638082. |
| Sphere midpoint, log loss | pass | 0.018187974848085 | 34 | Sphere log. N=380, baseline 0.4708539726, candidate 0.4526659977. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=380, baseline 0.1497854416, candidate 0.1460026582. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=380, baseline 0.4708539726, candidate 0.4526659977. Score 0.018187974848085. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24832

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24830](#phase-24830) · [Earlier phase 21832](../../question_series/browse/lifetime_overlap.md#phase-21832) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0059483557031902 | 16 | Ordinary brier. N=120, baseline 0.2070142754, candidate 0.2129626311. |
| Ordinary midpoint, log loss | fail | -0.016632610124876 | 16 | Ordinary log. N=120, baseline 0.60262062, candidate 0.6192532301. |
| Sphere midpoint, Brier loss | fail | -0.0060667849120259 | 16 | Sphere brier. N=120, baseline 0.2072064228, candidate 0.2132732077. |
| Sphere midpoint, log loss | fail | -0.017168949485718 | 16 | Sphere log. N=120, baseline 0.6030340935, candidate 0.6202030429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=120, baseline 0.2070142754, candidate 0.2129626311. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=120, baseline 0.6030340935, candidate 0.6202030429. Score -0.017168949485718. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24833

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21833](../../question_series/browse/lifetime_enrichment.md#phase-21833) · [Earlier phase 21833](../../question_series/browse/lifetime_enrichment.md#phase-21833) (mixed) · Follow [24834](#phase-24834) / [24835](#phase-24835)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044468876058407 | 16 | Cross-fitted calibration. N=500, baseline 0.2413607641, candidate 0.1968918881. |
| Evaluation Brier loss | pass | 0.060795381790589 | 48 | Evaluation. N=500, baseline 0.2460397169, candidate 0.1852443351. |
| Evaluation squared angular loss | pass | 0.124274739379 | 48 | Evaluation angular loss. N=500, baseline 0.6050275167, candidate 0.4807527773. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06657529, unscored, 0.0614459, 0.05469022. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2413607641, candidate 0.1968918881. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06657529, unscored, 0.0614459, 0.05469022. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24834 and 24835. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24834

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24833](#phase-24833) · [Earlier phase 21834](../../question_series/browse/lifetime_compression.md#phase-21834) (mixed) · Follow [24836](#phase-24836)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.50922131147541 | 48 | Clue absent 170/244, present 9/48; direction -1. |
| Evaluation rate difference | pass | 0.65085287846482 | 56 | Clue absent 184/268, present 2/56; direction -1. |
| Matched evaluation difference | pass | 0.66125033503082 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.63299573560768 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 170/244, present 9/48; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.63299573560768. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24836. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24835

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24833](#phase-24833) · [Earlier phase 21835](../../question_series/browse/lifetime_sphere.md#phase-21835) (mixed) · Follow [24837](#phase-24837)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.55128205128205 | 52 | Clue absent 110/156, present 8/52; direction -1. |
| Evaluation rate difference | pass | 0.59848484848485 | 44 | Clue absent 94/132, present 5/44; direction -1. |
| Matched evaluation difference | pass | 0.59848484848485 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.57575757575758 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 110/156, present 8/52; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.57575757575758. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24837. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24836

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24834](#phase-24834) · [Earlier phase 21836](../../question_series/browse/lifetime_erasure.md#phase-21836) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0092393936151654 | 24 | Ordinary brier. N=324, baseline 0.208161867, candidate 0.1989224733. |
| Ordinary midpoint, log loss | pass | 0.021793542144902 | 24 | Ordinary log. N=324, baseline 0.6079315531, candidate 0.586138011. |
| Sphere midpoint, Brier loss | pass | 0.010048945775236 | 24 | Sphere brier. N=324, baseline 0.2068352009, candidate 0.1967862551. |
| Sphere midpoint, log loss | pass | 0.023962318361825 | 24 | Sphere log. N=324, baseline 0.6051592118, candidate 0.5811968935. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.208161867, candidate 0.1989224733. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.6051592118, candidate 0.5811968935. Score 0.023962318361825. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24837

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24835](#phase-24835) · [Earlier phase 21837](../../question_series/browse/lifetime_overlap.md#phase-21837) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.026026907258441 | 20 | Ordinary brier. N=176, baseline 0.1989790596, candidate 0.1729521524. |
| Ordinary midpoint, log loss | pass | 0.059955501242756 | 20 | Ordinary log. N=176, baseline 0.5889586979, candidate 0.5290031966. |
| Sphere midpoint, Brier loss | pass | 0.030460425733978 | 20 | Sphere brier. N=176, baseline 0.1970730445, candidate 0.1666126188. |
| Sphere midpoint, log loss | pass | 0.072038249407525 | 20 | Sphere log. N=176, baseline 0.5848074655, candidate 0.5127692161. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.1989790596, candidate 0.1729521524. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=176, baseline 0.5848074655, candidate 0.5127692161. Score 0.072038249407525. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24838

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21838](../../question_series/browse/lifetime_enrichment.md#phase-21838) · [Earlier phase 21838](../../question_series/browse/lifetime_enrichment.md#phase-21838) (mixed) · Follow [24839](#phase-24839) / [24840](#phase-24840)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.041658211230132 | 16 | Cross-fitted calibration. N=500, baseline 0.180135569, candidate 0.1384773578. |
| Evaluation Brier loss | pass | 0.034025831713543 | 48 | Evaluation. N=500, baseline 0.1888181361, candidate 0.1547923044. |
| Evaluation squared angular loss | pass | 0.084727805126322 | 48 | Evaluation angular loss. N=500, baseline 0.475590281, candidate 0.3908624759. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.0328136, unscored, 0.02872543, 0.03788826. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.180135569, candidate 0.1384773578. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.0328136, unscored, 0.02872543, 0.03788826. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24839 and 24840. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24839

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24838](#phase-24838) · [Earlier phase 21839](../../question_series/browse/lifetime_compression.md#phase-21839) (four_fail) · Follow [24841](#phase-24841)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.68510928961749 | 48 | Clue absent 26/244, present 38/48; direction +1. |
| Evaluation rate difference | pass | 0.57835820895522 | 56 | Clue absent 46/268, present 42/56; direction +1. |
| Matched evaluation difference | pass | 0.58328866255696 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.56050106609808 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 26/244, present 38/48; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.56050106609808. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24841. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24840

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24838](#phase-24838) · [Earlier phase 21840](../../question_series/browse/lifetime_sphere.md#phase-21840) (mixed) · Follow [24842](#phase-24842)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23717948717949 | 52 | Clue absent 29/156, present 22/52; direction +1. |
| Evaluation rate difference | pass | 0.23484848484848 | 44 | Clue absent 20/132, present 17/44; direction +1. |
| Matched evaluation difference | pass | 0.23484848484848 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21212121212121 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 29/156, present 22/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21212121212121. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24842. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24841

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24839](#phase-24839) · [Earlier phase 21841](../../question_series/browse/lifetime_erasure.md#phase-21841) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0061721567009986 | 24 | Ordinary brier. N=324, baseline 0.1606113829, candidate 0.1544392262. |
| Ordinary midpoint, log loss | pass | 0.021511632591535 | 24 | Ordinary log. N=324, baseline 0.498704219, candidate 0.4771925864. |
| Sphere midpoint, Brier loss | pass | 0.0077085366554805 | 24 | Sphere brier. N=324, baseline 0.1606208189, candidate 0.1529122822. |
| Sphere midpoint, log loss | pass | 0.026901339736383 | 24 | Sphere log. N=324, baseline 0.4988282401, candidate 0.4719269004. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.1606113829, candidate 0.1544392262. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.4988282401, candidate 0.4719269004. Score 0.026901339736383. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24842

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24840](#phase-24840) · [Earlier phase 21842](../../question_series/browse/lifetime_overlap.md#phase-21842) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0061223701541472 | 26 | Ordinary brier. N=176, baseline 0.1595693915, candidate 0.1656917617. |
| Ordinary midpoint, log loss | fail | -0.015283864697874 | 26 | Ordinary log. N=176, baseline 0.4975272117, candidate 0.5128110764. |
| Sphere midpoint, Brier loss | fail | -0.0060062089238417 | 26 | Sphere brier. N=176, baseline 0.1595783957, candidate 0.1655846046. |
| Sphere midpoint, log loss | fail | -0.015076846738839 | 26 | Sphere log. N=176, baseline 0.4974985683, candidate 0.512575415. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.1595693915, candidate 0.1656917617. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.4974985683, candidate 0.512575415. Score -0.015076846738839. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24843

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21843](../../question_series/browse/lifetime_enrichment.md#phase-21843) · [Earlier phase 21843](../../question_series/browse/lifetime_enrichment.md#phase-21843) (four_pass) · Follow [24844](#phase-24844) / [24845](#phase-24845)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.041029469622577 | 20 | Cross-fitted calibration. N=500, baseline 0.2350314195, candidate 0.1940019499. |
| Evaluation Brier loss | pass | 0.055728898367361 | 48 | Evaluation. N=500, baseline 0.2305979511, candidate 0.1748690528. |
| Evaluation squared angular loss | pass | 0.11679221476252 | 48 | Evaluation angular loss. N=500, baseline 0.5755941368, candidate 0.4588019221. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06456838, unscored, 0.05461274, 0.0474475. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2350314195, candidate 0.1940019499. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06456838, unscored, 0.05461274, 0.0474475. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24844 and 24845. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24844

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24843](#phase-24843) · [Earlier phase 21844](../../question_series/browse/lifetime_compression.md#phase-21844) (four_fail) · Follow [24846](#phase-24846)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.52493169398907 | 48 | Clue absent 184/244, present 11/48; direction -1. |
| Evaluation rate difference | pass | 0.65858208955224 | 56 | Clue absent 210/268, present 7/56; direction -1. |
| Matched evaluation difference | pass | 0.65493500402037 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.6407249466951 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 184/244, present 11/48; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.6407249466951. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24846. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24845

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24843](#phase-24843) · [Earlier phase 21845](../../question_series/browse/lifetime_sphere.md#phase-21845) (mixed) · Follow [24847](#phase-24847)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.5 | 52 | Clue absent 96/156, present 6/52; direction -1. |
| Evaluation rate difference | pass | 0.51515151515152 | 44 | Clue absent 68/132, present 0/44; direction -1. |
| Matched evaluation difference | pass | 0.51515151515152 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.49242424242424 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 96/156, present 6/52; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.49242424242424. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24847. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24846

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24844](#phase-24844) · [Earlier phase 21846](../../question_series/browse/lifetime_erasure.md#phase-21846) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.006537288555223 | 24 | Ordinary brier. N=324, baseline 0.1820003743, candidate 0.1754630858. |
| Ordinary midpoint, log loss | pass | 0.018984870785054 | 24 | Ordinary log. N=324, baseline 0.5514199925, candidate 0.5324351218. |
| Sphere midpoint, Brier loss | pass | 0.0088056857842092 | 24 | Sphere brier. N=324, baseline 0.1812795985, candidate 0.1724739128. |
| Sphere midpoint, log loss | pass | 0.025166303506573 | 24 | Sphere log. N=324, baseline 0.5499159216, candidate 0.5247496181. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.1820003743, candidate 0.1754630858. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.5499159216, candidate 0.5247496181. Score 0.025166303506573. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24847

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24845](#phase-24845) · [Earlier phase 21847](../../question_series/browse/lifetime_overlap.md#phase-21847) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0060245714673482 | 26 | Ordinary brier. N=176, baseline 0.2118673462, candidate 0.2058427747. |
| Ordinary midpoint, log loss | pass | 0.012063715347352 | 26 | Ordinary log. N=176, baseline 0.613141091, candidate 0.6010773757. |
| Sphere midpoint, Brier loss | pass | 0.006026280739933 | 26 | Sphere brier. N=176, baseline 0.2091797711, candidate 0.2031534904. |
| Sphere midpoint, log loss | pass | 0.012115515888684 | 26 | Sphere log. N=176, baseline 0.6067012847, candidate 0.5945857688. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.2118673462, candidate 0.2058427747. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=176, baseline 0.6067012847, candidate 0.5945857688. Score 0.012115515888684. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24848

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21848](../../question_series/browse/lifetime_enrichment.md#phase-21848) · [Earlier phase 21848](../../question_series/browse/lifetime_enrichment.md#phase-21848) (four_fail) · Follow [24849](#phase-24849) / [24850](#phase-24850)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.031088313783585 | 20 | Cross-fitted calibration. N=500, baseline 0.1763173725, candidate 0.1452290588. |
| Evaluation Brier loss | pass | 0.024601969547084 | 48 | Evaluation. N=500, baseline 0.1789955555, candidate 0.1543935859. |
| Evaluation squared angular loss | pass | 0.065221411138897 | 48 | Evaluation angular loss. N=500, baseline 0.4526693795, candidate 0.3874479683. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02079155, unscored, 0.02037041, 0.03052817. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1763173725, candidate 0.1452290588. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02079155, unscored, 0.02037041, 0.03052817. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24849 and 24850. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24849

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24848](#phase-24848) · [Earlier phase 21849](../../question_series/browse/lifetime_compression.md#phase-21849) (mixed) · Follow [24851](#phase-24851)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.53893442622951 | 48 | Clue absent 21/244, present 30/48; direction +1. |
| Evaluation rate difference | pass | 0.41711087420043 | 56 | Clue absent 27/268, present 29/56; direction +1. |
| Matched evaluation difference | pass | 0.41347829000268 | 324 | Matched 324/324 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39925373134328 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 21/244, present 30/48; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39925373134328. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24851. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24850

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24848](#phase-24848) · [Earlier phase 21850](../../question_series/browse/lifetime_sphere.md#phase-21850) (mixed) · Follow [24852](#phase-24852)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.35897435897436 | 52 | Clue absent 34/156, present 30/52; direction +1. |
| Evaluation rate difference | pass | 0.38636363636364 | 44 | Clue absent 39/132, present 30/44; direction +1. |
| Matched evaluation difference | pass | 0.38636363636364 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36363636363636 | 44 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 34/156, present 30/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36363636363636. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24852. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24851

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24849](#phase-24849) · [Earlier phase 21851](../../question_series/browse/lifetime_erasure.md#phase-21851) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0050071848861607 | 24 | Ordinary brier. N=324, baseline 0.1213255094, candidate 0.1163183245. |
| Ordinary midpoint, log loss | pass | 0.022389103569497 | 24 | Ordinary log. N=324, baseline 0.3986497557, candidate 0.3762606521. |
| Sphere midpoint, Brier loss | pass | 0.0064337665904957 | 24 | Sphere brier. N=324, baseline 0.1217154314, candidate 0.1152816648. |
| Sphere midpoint, log loss | pass | 0.031110986696928 | 24 | Sphere log. N=324, baseline 0.3991035097, candidate 0.367992523. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=324, baseline 0.1213255094, candidate 0.1163183245. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=324, baseline 0.3991035097, candidate 0.367992523. Score 0.031110986696928. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24852

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24850](#phase-24850) · [Earlier phase 21852](../../question_series/browse/lifetime_overlap.md#phase-21852) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 9.1073394960645e-05 | 20 | Ordinary brier. N=176, baseline 0.2254631787, candidate 0.2253721053. |
| Ordinary midpoint, log loss | fail | -0.0015180541813825 | 20 | Ordinary log. N=176, baseline 0.6426283052, candidate 0.6441463594. |
| Sphere midpoint, Brier loss | pass | 0.0002456447832517 | 20 | Sphere brier. N=176, baseline 0.2257878167, candidate 0.2255421719. |
| Sphere midpoint, log loss | fail | -0.0015256283287171 | 20 | Sphere log. N=176, baseline 0.643318472, candidate 0.6448441003. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.2254631787, candidate 0.2253721053. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.643318472, candidate 0.6448441003. Score -0.0015256283287171. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24853

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21853](../../question_series/browse/lifetime_enrichment.md#phase-21853) · [Earlier phase 21853](../../question_series/browse/lifetime_enrichment.md#phase-21853) (four_pass) · Follow [24854](#phase-24854) / [24855](#phase-24855)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0088539976457172 | 50 | Cross-fitted calibration. N=500, baseline 0.2318022803, candidate 0.2229482826. |
| Evaluation Brier loss | pass | 0.020634530341741 | 120 | Evaluation. N=500, baseline 0.2417563213, candidate 0.221121791. |
| Evaluation squared angular loss | pass | 0.04164814722154 | 120 | Evaluation angular loss. N=500, baseline 0.5928888527, candidate 0.5512407055. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.00755067, unscored, 0.02628944, 0.03089093. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2318022803, candidate 0.2229482826. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [true association rate above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.00755067, unscored, 0.02628944, 0.03089093. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24854 and 24855. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24854

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24853](#phase-24853) · [Earlier phase 21854](../../question_series/browse/lifetime_compression.md#phase-21854) (four_fail) · Follow [24856](#phase-24856)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15192307692308 | 120 | Clue absent 81/130, present 93/120; direction +1. |
| Evaluation rate difference | pass | 0.28246753246753 | 110 | Clue absent 53/110, present 107/140; direction +1. |
| Matched evaluation difference | pass | 0.29222222222222 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27337662337662 | 110 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 81/130, present 93/120; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true association rate above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27337662337662. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24856. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24855

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24853](#phase-24853) · [Earlier phase 21855](../../question_series/browse/lifetime_sphere.md#phase-21855) (mixed) · Follow [24857](#phase-24857)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27179487179487 | 120 | Clue absent 47/130, present 76/120; direction +1. |
| Evaluation rate difference | pass | 0.34090909090909 | 110 | Clue absent 34/110, present 91/140; direction +1. |
| Matched evaluation difference | pass | 0.38111111111111 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33181818181818 | 110 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 47/130, present 76/120; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [true association rate above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33181818181818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24857. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24856

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24854](#phase-24854) · [Earlier phase 21856](../../question_series/browse/lifetime_erasure.md#phase-21856) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0041078014524152 | 24 | Ordinary brier. N=250, baseline 0.22501779, candidate 0.2209099885. |
| Ordinary midpoint, log loss | pass | 0.010534125118198 | 24 | Ordinary log. N=250, baseline 0.6407601463, candidate 0.6302260212. |
| Sphere midpoint, Brier loss | pass | 0.0044571845236059 | 24 | Sphere brier. N=250, baseline 0.2250612694, candidate 0.2206040849. |
| Sphere midpoint, log loss | pass | 0.011973554557747 | 24 | Sphere log. N=250, baseline 0.6408466001, candidate 0.6288730455. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.22501779, candidate 0.2209099885. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [true association rate above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.6408466001, candidate 0.6288730455. Score 0.011973554557747. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24857

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24855](#phase-24855) · [Earlier phase 21857](../../question_series/browse/lifetime_overlap.md#phase-21857) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025512563787803 | 50 | Ordinary brier. N=250, baseline 0.2318370226, candidate 0.2292857662. |
| Ordinary midpoint, log loss | pass | 0.0057618690018735 | 50 | Ordinary log. N=250, baseline 0.6566220682, candidate 0.6508601992. |
| Sphere midpoint, Brier loss | pass | 0.003031946627538 | 50 | Sphere brier. N=250, baseline 0.2317098529, candidate 0.2286779062. |
| Sphere midpoint, log loss | pass | 0.0068281988093845 | 50 | Sphere log. N=250, baseline 0.6563629222, candidate 0.6495347233. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.2318370226, candidate 0.2292857662. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [true association rate above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.6563629222, candidate 0.6495347233. Score 0.0068281988093845. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24858

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21858](../../question_series/browse/lifetime_enrichment.md#phase-21858) · [Earlier phase 21858](../../question_series/browse/lifetime_enrichment.md#phase-21858) (four_fail) · Follow [24859](#phase-24859) / [24860](#phase-24860)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0049832766789012 | 20 | Cross-fitted calibration. N=500, baseline 0.1792306092, candidate 0.1742473325. |
| Evaluation Brier loss | pass | 0.0037364940306329 | 50 | Evaluation. N=500, baseline 0.1872006159, candidate 0.1834641218. |
| Evaluation squared angular loss | pass | 0.012361735499231 | 50 | Evaluation angular loss. N=500, baseline 0.4732174416, candidate 0.4608557061. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.003967975, unscored, 0.002969371, 0.003888574. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1792306092, candidate 0.1742473325. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a biased equilibrium input]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.003967975, unscored, 0.002969371, 0.003888574. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24859 and 24860. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24859

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24858](#phase-24858) · [Earlier phase 21859](../../question_series/browse/lifetime_compression.md#phase-21859) (four_fail) · Follow [24861](#phase-24861)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.255 | 50 | Clue absent 55/200, present 1/50; direction -1. |
| Evaluation rate difference | pass | 0.215 | 50 | Clue absent 47/200, present 1/50; direction -1. |
| Matched evaluation difference | pass | 0.215 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.195 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 55/200, present 1/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.195. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24861. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24860

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24858](#phase-24858) · [Earlier phase 21860](../../question_series/browse/lifetime_sphere.md#phase-21860) (mixed) · Follow [24862](#phase-24862)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.045 | 50 | Clue absent 49/200, present 10/50; direction -1. |
| Evaluation rate difference | fail | 0.035 | 50 | Clue absent 63/200, present 14/50; direction -1. |
| Matched evaluation difference | fail | 0.035 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.015 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 49/200, present 10/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a biased equilibrium input], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.015. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24862. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24861

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24859](#phase-24859) · [Earlier phase 21861](../../question_series/browse/lifetime_erasure.md#phase-21861) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0050304659363918 | 24 | Ordinary brier. N=250, baseline 0.1502356816, candidate 0.1452052156. |
| Ordinary midpoint, log loss | pass | 0.013501392082496 | 24 | Ordinary log. N=250, baseline 0.4716488426, candidate 0.4581474505. |
| Sphere midpoint, Brier loss | pass | 0.0049488011308255 | 24 | Sphere brier. N=250, baseline 0.1494402131, candidate 0.1444914119. |
| Sphere midpoint, log loss | pass | 0.013401915168028 | 24 | Sphere log. N=250, baseline 0.4678282013, candidate 0.4544262862. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1502356816, candidate 0.1452052156. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.4678282013, candidate 0.4544262862. Score 0.013401915168028. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24862

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24860](#phase-24860) · [Earlier phase 21862](../../question_series/browse/lifetime_overlap.md#phase-21862) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0019897929913962 | 50 | Ordinary brier. N=250, baseline 0.2179281988, candidate 0.2159384058. |
| Ordinary midpoint, log loss | pass | 0.0054565348665818 | 50 | Ordinary log. N=250, baseline 0.6299543887, candidate 0.6244978538. |
| Sphere midpoint, Brier loss | pass | 0.0019832024097708 | 50 | Sphere brier. N=250, baseline 0.2179345645, candidate 0.2159513621. |
| Sphere midpoint, log loss | pass | 0.0054403244521362 | 50 | Sphere log. N=250, baseline 0.6299725515, candidate 0.6245322271. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.2179281988, candidate 0.2159384058. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [true rotation time above the calibration median]. Third clue [a biased equilibrium input]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.6299725515, candidate 0.6245322271. Score 0.0054403244521362. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24863

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21863](../../question_series/browse/lifetime_enrichment.md#phase-21863) · [Earlier phase 21863](../../question_series/browse/lifetime_enrichment.md#phase-21863) (mixed) · Follow [24864](#phase-24864) / [24865](#phase-24865)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.044692824197319 | 20 | Cross-fitted calibration. N=500, baseline 0.2438918752, candidate 0.199199051. |
| Evaluation Brier loss | pass | 0.060777590642775 | 50 | Evaluation. N=500, baseline 0.2461956159, candidate 0.1854180253. |
| Evaluation squared angular loss | pass | 0.12524761451439 | 50 | Evaluation angular loss. N=500, baseline 0.6058118908, candidate 0.4805642763. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06807528, unscored, 0.06074247, 0.05349746. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2438918752, candidate 0.199199051. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06807528, unscored, 0.06074247, 0.05349746. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24864 and 24865. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24864

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24863](#phase-24863) · [Earlier phase 21864](../../question_series/browse/lifetime_compression.md#phase-21864) (four_fail) · Follow [24866](#phase-24866)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.53 | 50 | Clue absent 142/200, present 9/50; direction -1. |
| Evaluation rate difference | pass | 0.56 | 50 | Clue absent 132/200, present 5/50; direction -1. |
| Matched evaluation difference | pass | 0.56666666666667 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.54 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 142/200, present 9/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.54. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24866. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24865

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24863](#phase-24863) · [Earlier phase 21865](../../question_series/browse/lifetime_sphere.md#phase-21865) (mixed) · Follow [24867](#phase-24867)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.53 | 50 | Clue absent 138/200, present 8/50; direction -1. |
| Evaluation rate difference | pass | 0.69 | 50 | Clue absent 146/200, present 2/50; direction -1. |
| Matched evaluation difference | pass | 0.7 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.67 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 138/200, present 8/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.67. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24867. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24866

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24864](#phase-24864) · [Earlier phase 21866](../../question_series/browse/lifetime_erasure.md#phase-21866) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0039501141141175 | 24 | Ordinary brier. N=250, baseline 0.2149278785, candidate 0.2109777644. |
| Ordinary midpoint, log loss | pass | 0.0090614675119171 | 24 | Ordinary log. N=250, baseline 0.6218680479, candidate 0.6128065804. |
| Sphere midpoint, Brier loss | pass | 0.0047091540320536 | 24 | Sphere brier. N=250, baseline 0.213620676, candidate 0.2089115219. |
| Sphere midpoint, log loss | pass | 0.010938335634844 | 24 | Sphere log. N=250, baseline 0.6191182614, candidate 0.6081799257. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.2149278785, candidate 0.2109777644. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.6191182614, candidate 0.6081799257. Score 0.010938335634844. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24867

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24865](#phase-24865) · [Earlier phase 21867](../../question_series/browse/lifetime_overlap.md#phase-21867) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.027349626605858 | 24 | Ordinary brier. N=250, baseline 0.1948420047, candidate 0.1674923781. |
| Ordinary midpoint, log loss | pass | 0.062084936005747 | 24 | Ordinary log. N=250, baseline 0.5806010689, candidate 0.5185161328. |
| Sphere midpoint, Brier loss | pass | 0.029742605563648 | 24 | Sphere brier. N=250, baseline 0.1929157539, candidate 0.1631731484. |
| Sphere midpoint, log loss | pass | 0.068498582731239 | 24 | Sphere log. N=250, baseline 0.5764596714, candidate 0.5079610887. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1948420047, candidate 0.1674923781. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.5764596714, candidate 0.5079610887. Score 0.068498582731239. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24868

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21868](../../question_series/browse/lifetime_enrichment.md#phase-21868) · [Earlier phase 21868](../../question_series/browse/lifetime_enrichment.md#phase-21868) (mixed) · Follow [24869](#phase-24869) / [24870](#phase-24870)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030935006206716 | 20 | Cross-fitted calibration. N=500, baseline 0.1789513131, candidate 0.1480163069. |
| Evaluation Brier loss | pass | 0.028294640968777 | 50 | Evaluation. N=500, baseline 0.1910554118, candidate 0.1627607709. |
| Evaluation squared angular loss | pass | 0.070632945882537 | 50 | Evaluation angular loss. N=500, baseline 0.4801167433, candidate 0.4094837975. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.0219337, unscored, 0.02603601, 0.0357849. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1789513131, candidate 0.1480163069. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.0219337, unscored, 0.02603601, 0.0357849. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24869 and 24870. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24869

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24868](#phase-24868) · [Earlier phase 21869](../../question_series/browse/lifetime_compression.md#phase-21869) (four_fail) · Follow [24871](#phase-24871)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.39 | 50 | Clue absent 26/200, present 26/50; direction +1. |
| Evaluation rate difference | pass | 0.41 | 50 | Clue absent 46/200, present 32/50; direction +1. |
| Matched evaluation difference | pass | 0.40666666666667 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 26/200, present 26/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24871. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24870

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24868](#phase-24868) · [Earlier phase 21870](../../question_series/browse/lifetime_sphere.md#phase-21870) (mixed) · Follow [24872](#phase-24872)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.535 | 50 | Clue absent 29/200, present 34/50; direction +1. |
| Evaluation rate difference | pass | 0.44 | 50 | Clue absent 20/200, present 27/50; direction +1. |
| Matched evaluation difference | pass | 0.43333333333333 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 29/200, present 34/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24872. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24871

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24869](#phase-24869) · [Earlier phase 21871](../../question_series/browse/lifetime_erasure.md#phase-21871) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 7.6182091030275e-05 | 50 | Ordinary brier. N=250, baseline 0.2057846629, candidate 0.2057084808. |
| Ordinary midpoint, log loss | pass | 0.00011860734335667 | 50 | Ordinary log. N=250, baseline 0.6024984036, candidate 0.6023797962. |
| Sphere midpoint, Brier loss | pass | 2.3431194246387e-05 | 50 | Sphere brier. N=250, baseline 0.2068203684, candidate 0.2067969372. |
| Sphere midpoint, log loss | fail | -0.00013230500458361 | 50 | Sphere log. N=250, baseline 0.6049808877, candidate 0.6051131927. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.2057846629, candidate 0.2057084808. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=250, baseline 0.6049808877, candidate 0.6051131927. Score -0.00013230500458361. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24872

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24870](#phase-24870) · [Earlier phase 21872](../../question_series/browse/lifetime_overlap.md#phase-21872) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00013307392773654 | 50 | Ordinary brier. N=250, baseline 0.1307934846, candidate 0.1309265585. |
| Ordinary midpoint, log loss | fail | -0.00041521497669772 | 50 | Ordinary log. N=250, baseline 0.429615794, candidate 0.430031009. |
| Sphere midpoint, Brier loss | fail | -0.00014517547280288 | 50 | Sphere brier. N=250, baseline 0.1304800422, candidate 0.1306252176. |
| Sphere midpoint, log loss | fail | -0.00045751906978836 | 50 | Sphere log. N=250, baseline 0.4285020694, candidate 0.4289595884. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1307934846, candidate 0.1309265585. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=250, baseline 0.4285020694, candidate 0.4289595884. Score -0.00045751906978836. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
