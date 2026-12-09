# Identification of ion-pair lifetimes · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24873

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21873](../../question_series/browse/lifetime_enrichment.md#phase-21873) · [Earlier phase 21873](../../question_series/browse/lifetime_enrichment.md#phase-21873) (mixed) · Follow [24874](#phase-24874) / [24875](#phase-24875)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.04382496060295 | 20 | Cross-fitted calibration. N=500, baseline 0.2417774727, candidate 0.1979525121. |
| Evaluation Brier loss | pass | 0.060272108684532 | 50 | Evaluation. N=500, baseline 0.245765591, candidate 0.1854934823. |
| Evaluation squared angular loss | pass | 0.12585001861383 | 50 | Evaluation angular loss. N=500, baseline 0.6051603073, candidate 0.4793102887. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06685395, unscored, 0.06310198, 0.05227534. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2417774727, candidate 0.1979525121. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06685395, unscored, 0.06310198, 0.05227534. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24874 and 24875. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24874

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24873](#phase-24873) · [Earlier phase 21874](../../question_series/browse/lifetime_compression.md#phase-21874) (four_fail) · Follow [24876](#phase-24876)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.625 | 50 | Clue absent 145/200, present 5/50; direction -1. |
| Evaluation rate difference | pass | 0.655 | 50 | Clue absent 139/200, present 2/50; direction -1. |
| Matched evaluation difference | pass | 0.66666666666667 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.635 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 145/200, present 5/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.635. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24876. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24875

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24873](#phase-24873) · [Earlier phase 21875](../../question_series/browse/lifetime_sphere.md#phase-21875) (mixed) · Follow [24877](#phase-24877)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.435 | 50 | Clue absent 135/200, present 12/50; direction -1. |
| Evaluation rate difference | pass | 0.595 | 50 | Clue absent 139/200, present 5/50; direction -1. |
| Matched evaluation difference | pass | 0.6 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.575 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 135/200, present 12/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.575. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24877. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24876

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24874](#phase-24874) · [Earlier phase 21876](../../question_series/browse/lifetime_erasure.md#phase-21876) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00052318170658461 | 24 | Ordinary brier. N=250, baseline 0.1978292683, candidate 0.1973060866. |
| Ordinary midpoint, log loss | pass | 0.0015096286677381 | 24 | Ordinary log. N=250, baseline 0.5861709901, candidate 0.5846613614. |
| Sphere midpoint, Brier loss | pass | 0.0005274617801008 | 24 | Sphere brier. N=250, baseline 0.1946952143, candidate 0.1941677525. |
| Sphere midpoint, log loss | pass | 0.001702136535884 | 24 | Sphere log. N=250, baseline 0.5791963981, candidate 0.5774942616. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1978292683, candidate 0.1973060866. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.5791963981, candidate 0.5774942616. Score 0.001702136535884. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24877

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24875](#phase-24875) · [Earlier phase 21877](../../question_series/browse/lifetime_overlap.md#phase-21877) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00068943534309091 | 50 | Ordinary brier. N=250, baseline 0.2108866037, candidate 0.2115760391. |
| Ordinary midpoint, log loss | fail | -0.0012764556600102 | 50 | Ordinary log. N=250, baseline 0.6137445664, candidate 0.615021022. |
| Sphere midpoint, Brier loss | fail | -0.00065844195669312 | 50 | Sphere brier. N=250, baseline 0.2101325944, candidate 0.2107910364. |
| Sphere midpoint, log loss | fail | -0.0012052975112244 | 50 | Sphere log. N=250, baseline 0.6121854478, candidate 0.6133907453. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.2108866037, candidate 0.2115760391. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=250, baseline 0.6121854478, candidate 0.6133907453. Score -0.0012052975112244. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24878

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21878](../../question_series/browse/lifetime_enrichment.md#phase-21878) · [Earlier phase 21878](../../question_series/browse/lifetime_enrichment.md#phase-21878) (four_pass) · Follow [24879](#phase-24879) / [24880](#phase-24880)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.031594631236065 | 20 | Cross-fitted calibration. N=500, baseline 0.1826282329, candidate 0.1510336017. |
| Evaluation Brier loss | pass | 0.027962229348048 | 50 | Evaluation. N=500, baseline 0.1878063205, candidate 0.1598440912. |
| Evaluation squared angular loss | pass | 0.069697727198608 | 50 | Evaluation angular loss. N=500, baseline 0.4743667905, candidate 0.4046690633. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02218091, unscored, 0.02336471, 0.03604231. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1826282329, candidate 0.1510336017. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02218091, unscored, 0.02336471, 0.03604231. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24879 and 24880. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24879

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24878](#phase-24878) · [Earlier phase 21879](../../question_series/browse/lifetime_compression.md#phase-21879) (four_fail) · Follow [24881](#phase-24881)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.41 | 50 | Clue absent 30/200, present 28/50; direction +1. |
| Evaluation rate difference | pass | 0.445 | 50 | Clue absent 35/200, present 31/50; direction +1. |
| Matched evaluation difference | pass | 0.43333333333333 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.425 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/200, present 28/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.425. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24881. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24880

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24878](#phase-24878) · [Earlier phase 21880](../../question_series/browse/lifetime_sphere.md#phase-21880) (mixed) · Follow [24882](#phase-24882)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.515 | 50 | Clue absent 25/200, present 32/50; direction +1. |
| Evaluation rate difference | pass | 0.405 | 50 | Clue absent 31/200, present 28/50; direction +1. |
| Matched evaluation difference | pass | 0.40666666666667 | 200 | Matched 200/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.385 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 25/200, present 32/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.385. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24882. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24881

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24879](#phase-24879) · [Earlier phase 21881](../../question_series/browse/lifetime_erasure.md#phase-21881) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.008115986124105 | 24 | Ordinary brier. N=250, baseline 0.1729024058, candidate 0.1647864197. |
| Ordinary midpoint, log loss | pass | 0.016238763898253 | 24 | Ordinary log. N=250, baseline 0.5249740068, candidate 0.5087352429. |
| Sphere midpoint, Brier loss | pass | 0.009052597843764 | 24 | Sphere brier. N=250, baseline 0.1734345593, candidate 0.1643819614. |
| Sphere midpoint, log loss | pass | 0.018191462978422 | 24 | Sphere log. N=250, baseline 0.5260398043, candidate 0.5078483413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1729024058, candidate 0.1647864197. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.5260398043, candidate 0.5078483413. Score 0.018191462978422. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24882

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24880](#phase-24880) · [Earlier phase 21882](../../question_series/browse/lifetime_overlap.md#phase-21882) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0021834389893806 | 24 | Ordinary brier. N=250, baseline 0.1576994744, candidate 0.1555160354. |
| Ordinary midpoint, log loss | pass | 0.003035431352839 | 24 | Ordinary log. N=250, baseline 0.4901826822, candidate 0.4871472509. |
| Sphere midpoint, Brier loss | pass | 0.0020568089151676 | 24 | Sphere brier. N=250, baseline 0.1579381079, candidate 0.155881299. |
| Sphere midpoint, log loss | pass | 0.0020684584996845 | 24 | Sphere log. N=250, baseline 0.4905273864, candidate 0.4884589279. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1576994744, candidate 0.1555160354. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.4905273864, candidate 0.4884589279. Score 0.0020684584996845. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24883

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21883](../../question_series/browse/lifetime_enrichment.md#phase-21883) · [Earlier phase 21883](../../question_series/browse/lifetime_enrichment.md#phase-21883) (four_pass) · Follow [24884](#phase-24884) / [24885](#phase-24885)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.045352830094539 | 20 | Cross-fitted calibration. N=500, baseline 0.2399324004, candidate 0.1945795703. |
| Evaluation Brier loss | pass | 0.059413916163735 | 50 | Evaluation. N=500, baseline 0.2442288535, candidate 0.1848149373. |
| Evaluation squared angular loss | pass | 0.12503257126682 | 50 | Evaluation angular loss. N=500, baseline 0.6017256622, candidate 0.4766930909. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06681732, unscored, 0.05963578, 0.05189958. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2399324004, candidate 0.1945795703. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06681732, unscored, 0.05963578, 0.05189958. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24884 and 24885. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24884

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24883](#phase-24883) · [Earlier phase 21884](../../question_series/browse/lifetime_compression.md#phase-21884) (four_fail) · Follow [24886](#phase-24886)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.445 | 50 | Clue absent 145/200, present 14/50; direction -1. |
| Evaluation rate difference | pass | 0.635 | 50 | Clue absent 147/200, present 5/50; direction -1. |
| Matched evaluation difference | pass | 0.635 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.615 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 145/200, present 14/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.615. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24886. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24885

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24883](#phase-24883) · [Earlier phase 21885](../../question_series/browse/lifetime_sphere.md#phase-21885) (mixed) · Follow [24887](#phase-24887)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.615 | 50 | Clue absent 135/200, present 3/50; direction -1. |
| Evaluation rate difference | pass | 0.615 | 50 | Clue absent 131/200, present 2/50; direction -1. |
| Matched evaluation difference | pass | 0.615 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.595 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 135/200, present 3/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.595. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24887. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24886

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24884](#phase-24884) · [Earlier phase 21886](../../question_series/browse/lifetime_erasure.md#phase-21886) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.015559961155568 | 24 | Ordinary brier. N=250, baseline 0.2021727607, candidate 0.1866127995. |
| Ordinary midpoint, log loss | pass | 0.037315435833996 | 24 | Ordinary log. N=250, baseline 0.5948076687, candidate 0.5574922329. |
| Sphere midpoint, Brier loss | pass | 0.017163881336332 | 24 | Sphere brier. N=250, baseline 0.2017068802, candidate 0.1845429989. |
| Sphere midpoint, log loss | pass | 0.041434154640449 | 24 | Sphere log. N=250, baseline 0.5938491382, candidate 0.5524149835. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.2021727607, candidate 0.1866127995. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.5938491382, candidate 0.5524149835. Score 0.041434154640449. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24887

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24885](#phase-24885) · [Earlier phase 21887](../../question_series/browse/lifetime_overlap.md#phase-21887) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.011940744963766 | 24 | Ordinary brier. N=250, baseline 0.2044765198, candidate 0.1925357749. |
| Ordinary midpoint, log loss | pass | 0.025331447779846 | 24 | Ordinary log. N=250, baseline 0.5991280469, candidate 0.5737965991. |
| Sphere midpoint, Brier loss | pass | 0.012291018682115 | 24 | Sphere brier. N=250, baseline 0.2007881743, candidate 0.1884971556. |
| Sphere midpoint, log loss | pass | 0.02603129494937 | 24 | Sphere log. N=250, baseline 0.5902294211, candidate 0.5641981262. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.2044765198, candidate 0.1925357749. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.5902294211, candidate 0.5641981262. Score 0.02603129494937. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24888

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21888](../../question_series/browse/lifetime_enrichment.md#phase-21888) · [Earlier phase 21888](../../question_series/browse/lifetime_enrichment.md#phase-21888) (four_fail) · Follow [24889](#phase-24889) / [24890](#phase-24890)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.037842477037936 | 20 | Cross-fitted calibration. N=500, baseline 0.1768088651, candidate 0.1389663881. |
| Evaluation Brier loss | pass | 0.024242584386842 | 50 | Evaluation. N=500, baseline 0.1885454199, candidate 0.1643028355. |
| Evaluation squared angular loss | pass | 0.066273671056791 | 50 | Evaluation angular loss. N=500, baseline 0.4741464497, candidate 0.4078727786. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.01876658, unscored, 0.01672354, 0.03347812. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1768088651, candidate 0.1389663881. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.01876658, unscored, 0.01672354, 0.03347812. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24889 and 24890. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24889

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24888](#phase-24888) · [Earlier phase 21889](../../question_series/browse/lifetime_compression.md#phase-21889) (four_fail) · Follow [24891](#phase-24891)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.275 | 50 | Clue absent 25/200, present 20/50; direction +1. |
| Evaluation rate difference | pass | 0.41 | 50 | Clue absent 30/200, present 28/50; direction +1. |
| Matched evaluation difference | pass | 0.41 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 25/200, present 20/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24891. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24890

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24888](#phase-24888) · [Earlier phase 21890](../../question_series/browse/lifetime_sphere.md#phase-21890) (mixed) · Follow [24892](#phase-24892)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.65 | 50 | Clue absent 30/200, present 40/50; direction +1. |
| Evaluation rate difference | pass | 0.44 | 50 | Clue absent 36/200, present 31/50; direction +1. |
| Matched evaluation difference | pass | 0.44 | 250 | Matched 250/250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42 | 50 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/200, present 40/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24892. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24891

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24889](#phase-24889) · [Earlier phase 21891](../../question_series/browse/lifetime_erasure.md#phase-21891) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0053078387773474 | 24 | Ordinary brier. N=250, baseline 0.1656990503, candidate 0.1603912115. |
| Ordinary midpoint, log loss | pass | 0.0086218527660866 | 24 | Ordinary log. N=250, baseline 0.5065772273, candidate 0.4979553745. |
| Sphere midpoint, Brier loss | pass | 0.0052688545240868 | 24 | Sphere brier. N=250, baseline 0.1664015593, candidate 0.1611327048. |
| Sphere midpoint, log loss | pass | 0.0086562515630452 | 24 | Sphere log. N=250, baseline 0.5082810349, candidate 0.4996247834. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1656990503, candidate 0.1603912115. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.5082810349, candidate 0.4996247834. Score 0.0086562515630452. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24892

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24890](#phase-24890) · [Earlier phase 21892](../../question_series/browse/lifetime_overlap.md#phase-21892) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0033016734543728 | 24 | Ordinary brier. N=250, baseline 0.1676160153, candidate 0.1643143418. |
| Ordinary midpoint, log loss | pass | 0.0056550902514315 | 24 | Ordinary log. N=250, baseline 0.5159514918, candidate 0.5102964015. |
| Sphere midpoint, Brier loss | pass | 0.0042715023100479 | 24 | Sphere brier. N=250, baseline 0.1672187616, candidate 0.1629472593. |
| Sphere midpoint, log loss | pass | 0.0075012283625788 | 24 | Sphere log. N=250, baseline 0.5149621719, candidate 0.5074609435. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=250, baseline 0.1676160153, candidate 0.1643143418. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true rotation time above the calibration median]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=250, baseline 0.5149621719, candidate 0.5074609435. Score 0.0075012283625788. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24893

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21893](../../question_series/browse/lifetime_enrichment.md#phase-21893) · [Earlier phase 21893](../../question_series/browse/lifetime_enrichment.md#phase-21893) (mixed) · Follow [24894](#phase-24894) / [24895](#phase-24895)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.021039409520962 | 44 | Cross-fitted calibration. N=500, baseline 0.2420315237, candidate 0.2209921141. |
| Evaluation Brier loss | pass | 0.002675219013769 | 122 | Evaluation. N=500, baseline 0.2456509905, candidate 0.2429757715. |
| Evaluation squared angular loss | pass | 0.016015500003756 | 122 | Evaluation angular loss. N=500, baseline 0.6049947901, candidate 0.5889792901. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.000760395, unscored, 0.01634291, -0.0007230126. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2420315237, candidate 0.2209921141. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.000760395, unscored, 0.01634291, -0.0007230126. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24894 and 24895. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24894

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24893](#phase-24893) · [Earlier phase 21894](../../question_series/browse/lifetime_compression.md#phase-21894) (four_fail) · Follow [24896](#phase-24896)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28688524590164 | 122 | Clue absent 55/122, present 90/122; direction +1. |
| Evaluation rate difference | pass | 0.21641791044776 | 134 | Clue absent 64/134, present 93/134; direction +1. |
| Matched evaluation difference | pass | 0.21641791044776 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2089552238806 | 134 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 55/122, present 90/122; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2089552238806. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24896. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24895

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24893](#phase-24893) · [Earlier phase 21895](../../question_series/browse/lifetime_sphere.md#phase-21895) (mixed) · Follow [24897](#phase-24897)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.296875 | 128 | Clue absent 57/128, present 95/128; direction +1. |
| Evaluation rate difference | pass | 0.10344827586207 | 116 | Clue absent 58/116, present 70/116; direction +1. |
| Matched evaluation difference | pass | 0.10344827586207 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.094827586206897 | 116 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 57/128, present 95/128; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.094827586206897. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24897. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24896

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24894](#phase-24894) · [Earlier phase 21896](../../question_series/browse/lifetime_erasure.md#phase-21896) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.014968616070493 | 56 | Ordinary brier. N=268, baseline 0.2323617075, candidate 0.2173930914. |
| Ordinary midpoint, log loss | pass | 0.033206504855221 | 56 | Ordinary log. N=268, baseline 0.6569836347, candidate 0.6237771298. |
| Sphere midpoint, Brier loss | pass | 0.015836896480113 | 56 | Sphere brier. N=268, baseline 0.2323185649, candidate 0.2164816684. |
| Sphere midpoint, log loss | pass | 0.035472950927074 | 56 | Sphere log. N=268, baseline 0.6568841396, candidate 0.6214111887. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.2323617075, candidate 0.2173930914. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=268, baseline 0.6568841396, candidate 0.6214111887. Score 0.035472950927074. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24897

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24895](#phase-24895) · [Earlier phase 21897](../../question_series/browse/lifetime_overlap.md#phase-21897) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.011239872003322 | 54 | Ordinary brier. N=232, baseline 0.2468502801, candidate 0.2356104081. |
| Ordinary midpoint, log loss | pass | 0.023064343053569 | 54 | Ordinary log. N=232, baseline 0.6871492011, candidate 0.6640848581. |
| Sphere midpoint, Brier loss | pass | 0.01142186049145 | 54 | Sphere brier. N=232, baseline 0.2469879825, candidate 0.2355661221. |
| Sphere midpoint, log loss | pass | 0.023441404030504 | 54 | Sphere log. N=232, baseline 0.6874585313, candidate 0.6640171273. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.2468502801, candidate 0.2356104081. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [true association rate above the calibration median]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.6874585313, candidate 0.6640171273. Score 0.023441404030504. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24898

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21898](../../question_series/browse/lifetime_enrichment.md#phase-21898) · [Earlier phase 21898](../../question_series/browse/lifetime_enrichment.md#phase-21898) (four_fail) · Follow [24899](#phase-24899) / [24900](#phase-24900)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0050121482998032 | 44 | Cross-fitted calibration. N=500, baseline 0.1791138916, candidate 0.1741017433. |
| Evaluation Brier loss | pass | 0.0054366724240431 | 122 | Evaluation. N=500, baseline 0.1880897618, candidate 0.1826530893. |
| Evaluation squared angular loss | pass | 0.015770035318285 | 122 | Evaluation angular loss. N=500, baseline 0.4710997869, candidate 0.4553297515. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.007712661, unscored, 0.01585409, -0.002048028. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1791138916, candidate 0.1741017433. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.007712661, unscored, 0.01585409, -0.002048028. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24899 and 24900. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24899

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24898](#phase-24898) · [Earlier phase 21899](../../question_series/browse/lifetime_compression.md#phase-21899) (four_fail) · Follow [24901](#phase-24901)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19672131147541 | 122 | Clue absent 33/122, present 9/122; direction -1. |
| Evaluation rate difference | pass | 0.2089552238806 | 134 | Clue absent 44/134, present 16/134; direction -1. |
| Matched evaluation difference | pass | 0.2089552238806 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20149253731343 | 134 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 33/122, present 9/122; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20149253731343. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24901. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24900

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24898](#phase-24898) · [Earlier phase 21900](../../question_series/browse/lifetime_sphere.md#phase-21900) (mixed) · Follow [24902](#phase-24902)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1484375 | 128 | Clue absent 46/128, present 27/128; direction -1. |
| Evaluation rate difference | fail | 0.060344827586207 | 116 | Clue absent 36/116, present 29/116; direction -1. |
| Matched evaluation difference | fail | 0.060344827586207 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.051724137931034 | 116 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 46/128, present 27/128; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.051724137931034. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24902. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24901

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24899](#phase-24899) · [Earlier phase 21901](../../question_series/browse/lifetime_erasure.md#phase-21901) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00083021454591559 | 24 | Ordinary brier. N=268, baseline 0.1684194902, candidate 0.1692497047. |
| Ordinary midpoint, log loss | fail | -0.002576566070924 | 24 | Ordinary log. N=268, baseline 0.5140721082, candidate 0.5166486743. |
| Sphere midpoint, Brier loss | fail | -0.00074274208543332 | 24 | Sphere brier. N=268, baseline 0.1686151448, candidate 0.1693578869. |
| Sphere midpoint, log loss | fail | -0.002169848527214 | 24 | Sphere log. N=268, baseline 0.5146110663, candidate 0.5167809148. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.1684194902, candidate 0.1692497047. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=268, baseline 0.5146110663, candidate 0.5167809148. Score -0.002169848527214. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24902

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24900](#phase-24900) · [Earlier phase 21902](../../question_series/browse/lifetime_overlap.md#phase-21902) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0067426107417393 | 26 | Ordinary brier. N=232, baseline 0.2008485405, candidate 0.1941059297. |
| Ordinary midpoint, log loss | pass | 0.019013981944323 | 26 | Ordinary log. N=232, baseline 0.5910470069, candidate 0.572033025. |
| Sphere midpoint, Brier loss | pass | 0.0076142581450429 | 26 | Sphere brier. N=232, baseline 0.2008422092, candidate 0.193227951. |
| Sphere midpoint, log loss | pass | 0.022768855025944 | 26 | Sphere log. N=232, baseline 0.5910328263, candidate 0.5682639713. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.2008485405, candidate 0.1941059297. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.5910328263, candidate 0.5682639713. Score 0.022768855025944. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24903

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21903](../../question_series/browse/lifetime_enrichment.md#phase-21903) · [Earlier phase 21903](../../question_series/browse/lifetime_enrichment.md#phase-21903) (four_pass) · Follow [24904](#phase-24904) / [24905](#phase-24905)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.020511138805535 | 50 | Cross-fitted calibration. N=500, baseline 0.2365958205, candidate 0.2160846817. |
| Evaluation Brier loss | pass | 0.0029164037870517 | 122 | Evaluation. N=500, baseline 0.2285538119, candidate 0.2256374081. |
| Evaluation squared angular loss | pass | 0.017100762868724 | 122 | Evaluation angular loss. N=500, baseline 0.5734598892, candidate 0.5563591263. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.001068273, unscored, 0.01898845, -0.001134943. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2365958205, candidate 0.2160846817. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.001068273, unscored, 0.01898845, -0.001134943. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24904 and 24905. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24904

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24903](#phase-24903) · [Earlier phase 21904](../../question_series/browse/lifetime_compression.md#phase-21904) (four_fail) · Follow [24906](#phase-24906)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22950819672131 | 122 | Clue absent 68/122, present 96/122; direction +1. |
| Evaluation rate difference | pass | 0.14179104477612 | 134 | Clue absent 86/134, present 105/134; direction +1. |
| Matched evaluation difference | pass | 0.14179104477612 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13432835820896 | 134 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 68/122, present 96/122; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13432835820896. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24906. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24905

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24903](#phase-24903) · [Earlier phase 21905](../../question_series/browse/lifetime_sphere.md#phase-21905) (four_pass) · Follow [24907](#phase-24907)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.3515625 | 128 | Clue absent 44/128, present 89/128; direction +1. |
| Evaluation rate difference | pass | 0.18965517241379 | 116 | Clue absent 36/116, present 58/116; direction +1. |
| Matched evaluation difference | pass | 0.18965517241379 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18103448275862 | 116 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 44/128, present 89/128; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18103448275862. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24907. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24906

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24904](#phase-24904) · [Earlier phase 21906](../../question_series/browse/lifetime_erasure.md#phase-21906) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.003670719673605 | 24 | Ordinary brier. N=268, baseline 0.2016649228, candidate 0.1979942031. |
| Ordinary midpoint, log loss | pass | 0.0098647884731655 | 24 | Ordinary log. N=268, baseline 0.5922629859, candidate 0.5823981974. |
| Sphere midpoint, Brier loss | pass | 0.0042292386052964 | 24 | Sphere brier. N=268, baseline 0.2015408342, candidate 0.1973115956. |
| Sphere midpoint, log loss | pass | 0.011811349969599 | 24 | Sphere log. N=268, baseline 0.591958111, candidate 0.580146761. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.2016649228, candidate 0.1979942031. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=268, baseline 0.591958111, candidate 0.580146761. Score 0.011811349969599. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24907

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24905](#phase-24905) · [Earlier phase 21907](../../question_series/browse/lifetime_overlap.md#phase-21907) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010728947423038 | 26 | Ordinary brier. N=232, baseline 0.2451254469, candidate 0.2461983417. |
| Ordinary midpoint, log loss | fail | -0.0022118905910821 | 26 | Ordinary log. N=232, baseline 0.6835481497, candidate 0.6857600403. |
| Sphere midpoint, Brier loss | fail | -0.0012840100169142 | 26 | Sphere brier. N=232, baseline 0.2451820377, candidate 0.2464660477. |
| Sphere midpoint, log loss | fail | -0.0027018251437551 | 26 | Sphere log. N=232, baseline 0.6836745103, candidate 0.6863763355. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.2451254469, candidate 0.2461983417. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=232, baseline 0.6836745103, candidate 0.6863763355. Score -0.0027018251437551. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24908

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21908](../../question_series/browse/lifetime_enrichment.md#phase-21908) · [Earlier phase 21908](../../question_series/browse/lifetime_enrichment.md#phase-21908) (four_fail) · Follow [24909](#phase-24909) / [24910](#phase-24910)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0043849510787799 | 50 | Cross-fitted calibration. N=500, baseline 0.1781314348, candidate 0.1737464838. |
| Evaluation Brier loss | pass | 0.0041264730680821 | 122 | Evaluation. N=500, baseline 0.1830346834, candidate 0.1789082103. |
| Evaluation squared angular loss | pass | 0.013207471316863 | 122 | Evaluation angular loss. N=500, baseline 0.4623956822, candidate 0.4491882109. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.007040075, unscored, 0.01095665, -0.002202217. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.1781314348, candidate 0.1737464838. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.007040075, unscored, 0.01095665, -0.002202217. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24909 and 24910. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24909

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24908](#phase-24908) · [Earlier phase 21909](../../question_series/browse/lifetime_compression.md#phase-21909) (four_fail) · Follow [24911](#phase-24911)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21311475409836 | 122 | Clue absent 35/122, present 9/122; direction -1. |
| Evaluation rate difference | pass | 0.13432835820896 | 134 | Clue absent 33/134, present 15/134; direction -1. |
| Matched evaluation difference | pass | 0.13432835820896 | 268 | Matched 268/268 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12686567164179 | 134 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 35/122, present 9/122; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12686567164179. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24911. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24910

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24908](#phase-24908) · [Earlier phase 21910](../../question_series/browse/lifetime_sphere.md#phase-21910) (mixed) · Follow [24912](#phase-24912)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1328125 | 128 | Clue absent 44/128, present 27/128; direction -1. |
| Evaluation rate difference | pass | 0.14655172413793 | 116 | Clue absent 47/116, present 30/116; direction -1. |
| Matched evaluation difference | pass | 0.14655172413793 | 232 | Matched 232/232 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13793103448276 | 116 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 44/128, present 27/128; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [concentration span reaching at least 0.5 M], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13793103448276. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24912. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24911

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24909](#phase-24909) · [Earlier phase 21911](../../question_series/browse/lifetime_erasure.md#phase-21911) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00081419526072715 | 24 | Ordinary brier. N=268, baseline 0.1427301428, candidate 0.1419159476. |
| Ordinary midpoint, log loss | pass | 0.0037576834483944 | 24 | Ordinary log. N=268, baseline 0.4552535074, candidate 0.4514958239. |
| Sphere midpoint, Brier loss | pass | 0.0010966703192996 | 24 | Sphere brier. N=268, baseline 0.1426850244, candidate 0.1415883541. |
| Sphere midpoint, log loss | pass | 0.0055489210409199 | 24 | Sphere log. N=268, baseline 0.4550053213, candidate 0.4494564003. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=268, baseline 0.1427301428, candidate 0.1419159476. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=268, baseline 0.4550053213, candidate 0.4494564003. Score 0.0055489210409199. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24912

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24910](#phase-24910) · [Earlier phase 21912](../../question_series/browse/lifetime_overlap.md#phase-21912) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0036799200704122 | 26 | Ordinary brier. N=232, baseline 0.2208346642, candidate 0.2171547441. |
| Ordinary midpoint, log loss | pass | 0.010436872000885 | 26 | Ordinary log. N=232, baseline 0.6333030794, candidate 0.6228662074. |
| Sphere midpoint, Brier loss | pass | 0.0040380133549214 | 26 | Sphere brier. N=232, baseline 0.2208904922, candidate 0.2168524788. |
| Sphere midpoint, log loss | pass | 0.011810944511308 | 26 | Sphere log. N=232, baseline 0.6334368475, candidate 0.621625903. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [strong spectral masking] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.2208346642, candidate 0.2171547441. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [concentration span reaching at least 0.5 M]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.6334368475, candidate 0.621625903. Score 0.011810944511308. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24913

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21913](../../question_series/browse/lifetime_enrichment.md#phase-21913) · [Earlier phase 21913](../../question_series/browse/lifetime_enrichment.md#phase-21913) (four_pass) · Follow [24914](#phase-24914) / [24915](#phase-24915)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.043861431330145 | 20 | Cross-fitted calibration. N=500, baseline 0.2370918123, candidate 0.193230381. |
| Evaluation Brier loss | pass | 0.060659215686265 | 40 | Evaluation. N=500, baseline 0.2487034967, candidate 0.1880442811. |
| Evaluation squared angular loss | pass | 0.12560105726387 | 40 | Evaluation angular loss. N=500, baseline 0.6068568245, candidate 0.4812557673. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.06811041, unscored, 0.0609235, 0.05307588. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.2370918123, candidate 0.193230381. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.06811041, unscored, 0.0609235, 0.05307588. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24914 and 24915. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24914

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24913](#phase-24913) · [Earlier phase 21914](../../question_series/browse/lifetime_compression.md#phase-21914) (four_fail) · Follow [24916](#phase-24916)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.54375 | 40 | Clue absent 127/160, present 10/40; direction -1. |
| Evaluation rate difference | pass | 0.58125 | 40 | Clue absent 113/160, present 5/40; direction -1. |
| Matched evaluation difference | pass | 0.60833333333333 | 160 | Matched 160/200 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55625 | 40 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 127/160, present 10/40; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55625. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24916. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24915

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24913](#phase-24913) · [Earlier phase 21915](../../question_series/browse/lifetime_sphere.md#phase-21915) (mixed) · Follow [24917](#phase-24917)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.52083333333333 | 60 | Clue absent 153/240, present 7/60; direction -1. |
| Evaluation rate difference | pass | 0.65416666666667 | 60 | Clue absent 165/240, present 2/60; direction -1. |
| Matched evaluation difference | pass | 0.65 | 240 | Matched 240/300 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.6375 | 60 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 153/240, present 7/60; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.6375. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24917. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24916

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24914](#phase-24914) · [Earlier phase 21916](../../question_series/browse/lifetime_erasure.md#phase-21916) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0040636381622949 | 20 | Ordinary brier. N=200, baseline 0.2124675545, candidate 0.2084039164. |
| Ordinary midpoint, log loss | pass | 0.010117699828065 | 20 | Ordinary log. N=200, baseline 0.6164191388, candidate 0.6063014389. |
| Sphere midpoint, Brier loss | pass | 0.0058316247206356 | 20 | Sphere brier. N=200, baseline 0.2121228292, candidate 0.2062912044. |
| Sphere midpoint, log loss | pass | 0.014018017526474 | 20 | Sphere log. N=200, baseline 0.6157824102, candidate 0.6017643927. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.2124675545, candidate 0.2084039164. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=200, baseline 0.6157824102, candidate 0.6017643927. Score 0.014018017526474. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24917

Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24915](#phase-24915) · [Earlier phase 21917](../../question_series/browse/lifetime_overlap.md#phase-21917) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0094116083789765 | 30 | Ordinary brier. N=300, baseline 0.2040878909, candidate 0.1946762825. |
| Ordinary midpoint, log loss | pass | 0.020754203372101 | 30 | Ordinary log. N=300, baseline 0.5990266112, candidate 0.5782724078. |
| Sphere midpoint, Brier loss | pass | 0.010288409633784 | 30 | Sphere brier. N=300, baseline 0.2017343807, candidate 0.191445971. |
| Sphere midpoint, log loss | pass | 0.022921781029493 | 30 | Sphere log. N=300, baseline 0.5936203359, candidate 0.5706985549. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · ordinary lifetime recovery within a factor of two · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.2040878909, candidate 0.1946762825. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.5936203359, candidate 0.5706985549. Score 0.022921781029493. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24918

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21918](../../question_series/browse/lifetime_enrichment.md#phase-21918) · [Earlier phase 21918](../../question_series/browse/lifetime_enrichment.md#phase-21918) (four_fail) · Follow [24919](#phase-24919) / [24920](#phase-24920)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.032164552207508 | 20 | Cross-fitted calibration. N=500, baseline 0.179506284, candidate 0.1473417318. |
| Evaluation Brier loss | pass | 0.026836818520694 | 40 | Evaluation. N=500, baseline 0.1867905983, candidate 0.1599537798. |
| Evaluation squared angular loss | pass | 0.066876370185396 | 40 | Evaluation angular loss. N=500, baseline 0.4717850314, candidate 0.4049086612. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.02049849, unscored, 0.02145262, 0.03586725. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Insufficient — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=500, baseline 0.179506284, candidate 0.1473417318. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [strong spectral masking]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.02049849, unscored, 0.02145262, 0.03586725. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24919 and 24920. |

Ordinary decision code 41. Equivalent UAD sphere point (0.60952380952381, 0.76190476190476, -0.21904761904762).

## Phase 24919

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24918](#phase-24918) · [Earlier phase 21919](../../question_series/browse/lifetime_compression.md#phase-21919) (four_fail) · Follow [24921](#phase-24921)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.5125 | 40 | Clue absent 14/160, present 24/40; direction +1. |
| Evaluation rate difference | pass | 0.26875 | 40 | Clue absent 25/160, present 17/40; direction +1. |
| Matched evaluation difference | pass | 0.26666666666667 | 160 | Matched 160/200 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.24375 | 40 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 14/160, present 24/40; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.24375. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24921. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24920

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24918](#phase-24918) · [Earlier phase 21920](../../question_series/browse/lifetime_sphere.md#phase-21920) (mixed) · Follow [24922](#phase-24922)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.42916666666667 | 60 | Clue absent 41/240, present 36/60; direction +1. |
| Evaluation rate difference | pass | 0.52916666666667 | 60 | Clue absent 41/240, present 42/60; direction +1. |
| Matched evaluation difference | pass | 0.52222222222222 | 240 | Matched 240/300 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.5125 | 60 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 41/240, present 36/60; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [strong spectral masking], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.5125. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24922. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24921

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24919](#phase-24919) · [Earlier phase 21921](../../question_series/browse/lifetime_erasure.md#phase-21921) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 3.8914050414007e-05 | 40 | Ordinary brier. N=200, baseline 0.1547200782, candidate 0.1546811642. |
| Ordinary midpoint, log loss | pass | 0.00015910630702998 | 40 | Ordinary log. N=200, baseline 0.4842411162, candidate 0.4840820099. |
| Sphere midpoint, Brier loss | pass | 5.4697041870527e-05 | 40 | Sphere brier. N=200, baseline 0.1549825873, candidate 0.1549278903. |
| Sphere midpoint, log loss | pass | 0.00022827950183746 | 40 | Sphere log. N=200, baseline 0.4850244813, candidate 0.4847962018. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=200, baseline 0.1547200782, candidate 0.1546811642. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a biased equilibrium input]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=200, baseline 0.4850244813, candidate 0.4847962018. Score 0.00022827950183746. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24922

Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24920](#phase-24920) · [Earlier phase 21922](../../question_series/browse/lifetime_overlap.md#phase-21922) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0030844705088479 | 30 | Ordinary brier. N=300, baseline 0.1716742487, candidate 0.1685897782. |
| Ordinary midpoint, log loss | pass | 0.0098216874999351 | 30 | Ordinary log. N=300, baseline 0.5229565044, candidate 0.5131348169. |
| Sphere midpoint, Brier loss | pass | 0.0042826937590928 | 30 | Sphere brier. N=300, baseline 0.1720840703, candidate 0.1678013765. |
| Sphere midpoint, log loss | pass | 0.012957189560635 | 30 | Sphere log. N=300, baseline 0.5236949263, candidate 0.5107377367. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Synthetic ion-pair spectra with known generating lifetimes. |
| **What** | What specific proposition does this phase test? | Identification of ion-pair lifetimes · an unresolved spherical lifetime fit · exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The known-lifetime spectral simulations. Source `results/pair_lifetime/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=300, baseline 0.1716742487, candidate 0.1685897782. |
| **When** | When were the measurements or evaluation partitions defined? | Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [concentration span reaching at least 0.5 M]. Third clue [strong spectral masking]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=300, baseline 0.5236949263, candidate 0.5107377367. Score 0.012957189560635. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
