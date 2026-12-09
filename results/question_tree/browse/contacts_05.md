# Salt-water partner contact · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23373

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20373](../../question_series/browse/contacts_enrichment.md#phase-20373) · [Earlier phase 20373](../../question_series/browse/contacts_enrichment.md#phase-20373) (four_pass) · Follow [23374](#phase-23374) / [23375](#phase-23375)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 1.2188967599885e-05 | 6 | Cross-fitted calibration. N=231, baseline 0.0797187211, candidate 0.07970653213. |
| Evaluation Brier loss | fail | -0.0012867017032126 | 11 | Evaluation. N=248, baseline 0.08411506764, candidate 0.08540176934. |
| Evaluation squared angular loss | fail | -0.0036474839544068 | 11 | Evaluation angular loss. N=248, baseline 0.2329448358, candidate 0.2365923198. |
| Weakest evaluation block, Brier loss | fail | -0.0036800378633085 | 11 | Four block gains 0.0004237904, -0.003680038, -0.001917895, -0.0005735973. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.0797187211, candidate 0.07970653213. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [partner ranked nearest in at least two previous snapshots]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0004237904, -0.003680038, -0.001917895, -0.0005735973. Score -0.0036800378633085. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23374 and 23375. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23374

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23373](#phase-23373) · [Earlier phase 20374](../../question_series/browse/contacts_compression.md#phase-20374) (mixed) · Follow [23376](#phase-23376)

**Conclusion** · Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10869565217391 | 11 | Clue absent 5/46, present 0/11; direction -1. |
| Evaluation rate difference | fail | 0.066893424036281 | 18 | Clue absent 6/49, present 1/18; direction -1. |
| Matched evaluation difference | pass | 0.10827664399093 | 60 | Matched 60/67 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.011337868480726 | 18 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 5/46, present 0/11; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [partner ranked nearest in at least two previous snapshots], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.011337868480726. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23376. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 23375

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23373](#phase-23373) · [Earlier phase 20375](../../question_series/browse/contacts_sphere.md#phase-20375) (mixed) · Follow [23377](#phase-23377)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.080475382003396 | 19 | Clue absent 12/155, present 3/19; direction +1. |
| Evaluation rate difference | fail | -0.051458447991194 | 23 | Clue absent 15/158, present 1/23; direction +1. |
| Matched evaluation difference | fail | -0.045930293576056 | 165 | Matched 165/181 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.094936708860759 | 23 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 12/155, present 3/19; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [partner ranked nearest in at least two previous snapshots], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.094936708860759. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23377. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23376

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23374](#phase-23374) · [Earlier phase 20376](../../question_series/browse/contacts_erasure.md#phase-20376) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 67 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 67 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 67 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 67 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 67 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [another nearby sodium competing for the partner]. Third clue [partner ranked nearest in at least two previous snapshots]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 67 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23377

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23375](#phase-23375) · [Earlier phase 20377](../../question_series/browse/contacts_overlap.md#phase-20377) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014146206560612 | 19 | Ordinary brier. N=181, baseline 0.08137866769, candidate 0.07996404704. |
| Ordinary midpoint, log loss | pass | 0.0081004111854072 | 19 | Ordinary log. N=181, baseline 0.3029202866, candidate 0.2948198754. |
| Sphere midpoint, Brier loss | pass | 0.0013599363062608 | 19 | Sphere brier. N=181, baseline 0.08131109066, candidate 0.07995115435. |
| Sphere midpoint, log loss | pass | 0.0079121045592414 | 19 | Sphere log. N=181, baseline 0.3026238306, candidate 0.294711726. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=181, baseline 0.08137866769, candidate 0.07996404704. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [partner ranked nearest in at least two previous snapshots]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=181, baseline 0.3026238306, candidate 0.294711726. Score 0.0079121045592414. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23378

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20378](../../question_series/browse/contacts_enrichment.md#phase-20378) · [Earlier phase 20378](../../question_series/browse/contacts_enrichment.md#phase-20378) (mixed) · Follow [23379](#phase-23379) / [23380](#phase-23380)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 231 cases, minimum required support 4. |
| Evaluation Brier loss | fail | -0.00038740775565138 | 6 | Evaluation. N=248, baseline 0.1672472089, candidate 0.1676346167. |
| Evaluation squared angular loss | fail | -0.00094269447531808 | 6 | Evaluation angular loss. N=248, baseline 0.4339249703, candidate 0.4348676648. |
| Weakest evaluation block, Brier loss | fail | -0.0013930592144009 | 6 | Four block gains -0.001393059, 0.0004088672, 5.849429e-05, -0.0003257488. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.1672472089, candidate 0.1676346167. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001393059, 0.0004088672, 5.849429e-05, -0.0003257488. Score -0.0013930592144009. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23379 and 23380. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23379

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23378](#phase-23378) · [Earlier phase 20379](../../question_series/browse/contacts_compression.md#phase-20379) (mixed) · Follow [23381](#phase-23381)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12745098039216 | 6 | Clue absent 1/6, present 15/51; direction +1. |
| Evaluation rate difference | fail | 0.083333333333333 | 7 | Clue absent 0/7, present 5/60; direction +1. |
| Matched evaluation difference | insufficient | — | 7 | Matched 7/67 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.05952380952381 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 1/6, present 15/51; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.05952380952381. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23381. |

Ordinary decision code 33. Equivalent UAD sphere point (0.44036697247706, 0.88073394495413, -0.1743119266055).

## Phase 23380

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23378](#phase-23378) · [Earlier phase 20380](../../question_series/browse/contacts_sphere.md#phase-20380) (mixed) · Follow [23382](#phase-23382)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.029881154499151 | 19 | Clue absent 4/19, present 28/155; direction -1. |
| Evaluation rate difference | fail | 0.0075757575757576 | 16 | Clue absent 4/16, present 40/165; direction -1. |
| Matched evaluation difference | fail | 0.021697388632873 | 158 | Matched 158/181 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.054924242424242 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/19, present 28/155; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.054924242424242. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23382. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23381

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23379](#phase-23379) · [Earlier phase 20381](../../question_series/browse/contacts_erasure.md#phase-20381) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 67 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 67 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 67 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 67 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 67 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 67 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23382

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23380](#phase-23380) · [Earlier phase 20382](../../question_series/browse/contacts_overlap.md#phase-20382) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00095777902434224 | 19 | Ordinary brier. N=181, baseline 0.1872608564, candidate 0.1882186355. |
| Ordinary midpoint, log loss | fail | -0.0033406353601089 | 19 | Ordinary log. N=181, baseline 0.5646836497, candidate 0.5680242851. |
| Sphere midpoint, Brier loss | fail | -0.0009866401568687 | 19 | Sphere brier. N=181, baseline 0.1872638795, candidate 0.1882505197. |
| Sphere midpoint, log loss | fail | -0.0034434562635522 | 19 | Sphere log. N=181, baseline 0.5646929849, candidate 0.5681364411. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=181, baseline 0.1872608564, candidate 0.1882186355. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=181, baseline 0.5646929849, candidate 0.5681364411. Score -0.0034434562635522. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23383

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20383](../../question_series/browse/contacts_enrichment.md#phase-20383) · [Earlier phase 20383](../../question_series/browse/contacts_enrichment.md#phase-20383) (mixed) · Follow [23384](#phase-23384) / [23385](#phase-23385)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00064638510723947 | 18 | Cross-fitted calibration. N=231, baseline 0.08248128163, candidate 0.08183489652. |
| Evaluation Brier loss | fail | -0.00068564863934961 | 29 | Evaluation. N=248, baseline 0.08422490762, candidate 0.08491055626. |
| Evaluation squared angular loss | fail | -0.0032774716157158 | 29 | Evaluation angular loss. N=248, baseline 0.2332319848, candidate 0.2365094564. |
| Weakest evaluation block, Brier loss | fail | -0.0020899835133604 | 29 | Four block gains -0.000481872, -0.001617734, -0.002089984, 0.001096964. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08248128163, candidate 0.08183489652. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.000481872, -0.001617734, -0.002089984, 0.001096964. Score -0.0020899835133604. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23384 and 23385. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23384

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23383](#phase-23383) · [Earlier phase 20384](../../question_series/browse/contacts_compression.md#phase-20384) (mixed) · Follow [23386](#phase-23386)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.057639063679839 | 29 | Clue absent 4/29, present 11/137; direction -1. |
| Evaluation rate difference | fail | -0.026048565121413 | 30 | Clue absent 2/30, present 14/151; direction -1. |
| Matched evaluation difference | fail | -0.025601203620568 | 165 | Matched 165/181 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.059381898454746 | 30 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/29, present 11/137; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.059381898454746. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23386. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23385

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23383](#phase-23383) · [Earlier phase 20385](../../question_series/browse/contacts_sphere.md#phase-20385) (mixed) · Follow [23387](#phase-23387)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.076628352490421 | 29 | Clue absent 1/29, present 4/36; direction +1. |
| Evaluation rate difference | fail | 0.039047619047619 | 25 | Clue absent 2/25, present 5/42; direction +1. |
| Matched evaluation difference | fail | 0.091666666666667 | 60 | Matched 60/67 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.00095238095238095 | 25 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/29, present 4/36; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.00095238095238095. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23387. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23386

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23384](#phase-23384) · [Earlier phase 20386](../../question_series/browse/contacts_erasure.md#phase-20386) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010701768430597 | 29 | Ordinary brier. N=181, baseline 0.08100443125, candidate 0.07993425441. |
| Ordinary midpoint, log loss | pass | 0.0062756321402264 | 29 | Ordinary log. N=181, baseline 0.3010296023, candidate 0.2947539702. |
| Sphere midpoint, Brier loss | pass | 0.0010616314544588 | 29 | Sphere brier. N=181, baseline 0.08097847926, candidate 0.07991684781. |
| Sphere midpoint, log loss | pass | 0.006285845992217 | 29 | Sphere log. N=181, baseline 0.300907995, candidate 0.2946221491. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=181, baseline 0.08100443125, candidate 0.07993425441. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=181, baseline 0.300907995, candidate 0.2946221491. Score 0.006285845992217. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23387

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23385](#phase-23385) · [Earlier phase 20387](../../question_series/browse/contacts_overlap.md#phase-20387) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00090792460373121 | 23 | Ordinary brier. N=67, baseline 0.09344385481, candidate 0.09435177941. |
| Ordinary midpoint, log loss | fail | -0.0057043298203522 | 23 | Ordinary log. N=67, baseline 0.3342362538, candidate 0.3399405836. |
| Sphere midpoint, Brier loss | fail | -0.00089335222259691 | 23 | Sphere brier. N=67, baseline 0.09347102722, candidate 0.09436437944. |
| Sphere midpoint, log loss | fail | -0.0056243398235025 | 23 | Sphere log. N=67, baseline 0.3344112571, candidate 0.3400355969. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=67, baseline 0.09344385481, candidate 0.09435177941. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=67, baseline 0.3344112571, candidate 0.3400355969. Score -0.0056243398235025. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23388

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20388](../../question_series/browse/contacts_enrichment.md#phase-20388) · [Earlier phase 20388](../../question_series/browse/contacts_enrichment.md#phase-20388) (mixed) · Follow [23389](#phase-23389) / [23390](#phase-23390)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0006826139001003 | 18 | Cross-fitted calibration. N=231, baseline 0.1696868642, candidate 0.1703694781. |
| Evaluation Brier loss | fail | -0.0065534056149686 | 29 | Evaluation. N=248, baseline 0.1603711531, candidate 0.1669245587. |
| Evaluation squared angular loss | fail | -0.010924175295775 | 29 | Evaluation angular loss. N=248, baseline 0.4215923104, candidate 0.4325164857. |
| Weakest evaluation block, Brier loss | fail | -0.00750280665987 | 29 | Four block gains -0.005922071, -0.007098041, -0.005706767, -0.007502807. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1696868642, candidate 0.1703694781. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.005922071, -0.007098041, -0.005706767, -0.007502807. Score -0.00750280665987. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23389 and 23390. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23389

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23388](#phase-23388) · [Earlier phase 20389](../../question_series/browse/contacts_compression.md#phase-20389) (incomplete) · Follow [23391](#phase-23391)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13516234583438 | 29 | Clue absent 9/29, present 24/137; direction -1. |
| Evaluation rate difference | fail | -0.15165562913907 | 30 | Clue absent 3/30, present 38/151; direction -1. |
| Matched evaluation difference | fail | -0.14761338542551 | 165 | Matched 165/181 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.18498896247241 | 30 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 9/29, present 24/137; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.18498896247241. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23391. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23390

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23388](#phase-23388) · [Earlier phase 20390](../../question_series/browse/contacts_sphere.md#phase-20390) (mixed) · Follow [23392](#phase-23392)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.019157088122605 | 29 | Clue absent 7/29, present 8/36; direction -1. |
| Evaluation rate difference | fail | -0.062857142857143 | 25 | Clue absent 2/25, present 6/42; direction -1. |
| Matched evaluation difference | fail | -0.079166666666667 | 60 | Matched 60/67 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.10285714285714 | 25 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 7/29, present 8/36; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.10285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23392. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23391

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23389](#phase-23389) · [Earlier phase 20391](../../question_series/browse/contacts_erasure.md#phase-20391) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 181 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 181 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 181 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 181 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 181 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 181 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23392

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23390](#phase-23390) · [Earlier phase 20392](../../question_series/browse/contacts_overlap.md#phase-20392) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00091652152868503 | 7 | Ordinary brier. N=67, baseline 0.1190793613, candidate 0.1199958829. |
| Ordinary midpoint, log loss | fail | -0.0022750149608826 | 7 | Ordinary log. N=67, baseline 0.4103673324, candidate 0.4126423474. |
| Sphere midpoint, Brier loss | fail | -0.00087136631447429 | 7 | Sphere brier. N=67, baseline 0.1190739306, candidate 0.1199452969. |
| Sphere midpoint, log loss | fail | -0.0021621264704431 | 7 | Sphere log. N=67, baseline 0.4103525018, candidate 0.4125146282. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=67, baseline 0.1190793613, candidate 0.1199958829. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=67, baseline 0.4103525018, candidate 0.4125146282. Score -0.0021621264704431. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23393

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20393](../../question_series/browse/contacts_enrichment.md#phase-20393) · [Earlier phase 20393](../../question_series/browse/contacts_enrichment.md#phase-20393) (mixed) · Follow [23394](#phase-23394) / [23395](#phase-23395)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0008106983793963 | 12 | Cross-fitted calibration. N=231, baseline 0.0798757109, candidate 0.08068640928. |
| Evaluation Brier loss | fail | -0.00010835346412086 | 20 | Evaluation. N=248, baseline 0.08424348095, candidate 0.08435183442. |
| Evaluation squared angular loss | fail | -0.0020405684372027 | 20 | Evaluation angular loss. N=248, baseline 0.2331871085, candidate 0.2352276769. |
| Weakest evaluation block, Brier loss | fail | -0.00053157004098101 | 20 | Four block gains -9.072242e-05, 0.0003006629, -0.00053157, -0.0001356551. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.0798757109, candidate 0.08068640928. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -9.072242e-05, 0.0003006629, -0.00053157, -0.0001356551. Score -0.00053157004098101. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23394 and 23395. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23394

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23393](#phase-23393) · [Earlier phase 20394](../../question_series/browse/contacts_compression.md#phase-20394) (incomplete) · Follow [23396](#phase-23396)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.00625 | 20 | Clue absent 2/20, present 3/32; direction -1. |
| Evaluation rate difference | fail | -0.047008547008547 | 18 | Clue absent 1/18, present 4/39; direction -1. |
| Matched evaluation difference | fail | -0.076923076923077 | 32 | Matched 32/57 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.1025641025641 | 18 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 2/20, present 3/32; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.1025641025641. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23396. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23395

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23393](#phase-23393) · [Earlier phase 20395](../../question_series/browse/contacts_sphere.md#phase-20395) (four_pass) · Follow [23397](#phase-23397)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0061590145576708 | 38 | Clue absent 3/38, present 12/141; direction +1. |
| Evaluation rate difference | fail | 0.016321516321516 | 37 | Clue absent 3/37, present 15/154; direction +1. |
| Matched evaluation difference | fail | 0.00928995953073 | 191 | Matched 191/191 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.010705510705511 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/38, present 12/141; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.010705510705511. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23397. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23396

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23394](#phase-23394) · [Earlier phase 20396](../../question_series/browse/contacts_erasure.md#phase-20396) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 57 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 57 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 57 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 57 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 57 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 57 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23397

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23395](#phase-23395) · [Earlier phase 20397](../../question_series/browse/contacts_overlap.md#phase-20397) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00084163212559833 | 38 | Ordinary brier. N=191, baseline 0.08541306083, candidate 0.08457142871. |
| Ordinary midpoint, log loss | pass | 0.0054294447009713 | 38 | Ordinary log. N=191, baseline 0.312570414, candidate 0.3071409693. |
| Sphere midpoint, Brier loss | pass | 0.00084849289391606 | 38 | Sphere brier. N=191, baseline 0.08541307813, candidate 0.08456458524. |
| Sphere midpoint, log loss | pass | 0.0055056887206339 | 38 | Sphere log. N=191, baseline 0.312570524, candidate 0.3070648353. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=191, baseline 0.08541306083, candidate 0.08457142871. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=191, baseline 0.312570524, candidate 0.3070648353. Score 0.0055056887206339. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23398

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20398](../../question_series/browse/contacts_enrichment.md#phase-20398) · [Earlier phase 20398](../../question_series/browse/contacts_enrichment.md#phase-20398) (four_fail) · Follow [23399](#phase-23399) / [23400](#phase-23400)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0020694346000505 | 12 | Cross-fitted calibration. N=231, baseline 0.1652660262, candidate 0.1631965916. |
| Evaluation Brier loss | fail | -0.010202698435666 | 20 | Evaluation. N=248, baseline 0.1585788041, candidate 0.1687815025. |
| Evaluation squared angular loss | fail | -0.016219021598217 | 20 | Evaluation angular loss. N=248, baseline 0.418254791, candidate 0.4344738126. |
| Weakest evaluation block, Brier loss | fail | -0.013599204898192 | 20 | Four block gains -0.009591004, -0.0135992, -0.01065982, -0.007489704. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1652660262, candidate 0.1631965916. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.009591004, -0.0135992, -0.01065982, -0.007489704. Score -0.013599204898192. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23399 and 23400. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23399

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23398](#phase-23398) · [Earlier phase 20399](../../question_series/browse/contacts_compression.md#phase-20399) (incomplete) · Follow [23401](#phase-23401)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0375 | 20 | Clue absent 3/20, present 6/32; direction +1. |
| Evaluation rate difference | fail | 0.012820512820513 | 18 | Clue absent 3/18, present 7/39; direction +1. |
| Matched evaluation difference | pass | 0.23076923076923 | 32 | Matched 32/57 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.042735042735043 | 18 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 3/20, present 6/32; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.042735042735043. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23401. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 23400

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23398](#phase-23398) · [Earlier phase 20400](../../question_series/browse/contacts_sphere.md#phase-20400) (four_pass) · Follow [23402](#phase-23402)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15770810003733 | 38 | Clue absent 13/38, present 26/141; direction -1. |
| Evaluation rate difference | fail | -0.18620568620569 | 37 | Clue absent 2/37, present 37/154; direction -1. |
| Matched evaluation difference | fail | -0.17089641808743 | 191 | Matched 191/191 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.21323271323271 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 13/38, present 26/141; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.21323271323271. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23402. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23401

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23399](#phase-23399) · [Earlier phase 20401](../../question_series/browse/contacts_erasure.md#phase-20401) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 57 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 57 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 57 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 57 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 57 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 57 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23402

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23400](#phase-23400) · [Earlier phase 20402](../../question_series/browse/contacts_overlap.md#phase-20402) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00099593037989235 | 11 | Ordinary brier. N=191, baseline 0.1683335581, candidate 0.1693294885. |
| Ordinary midpoint, log loss | fail | -0.0026421169231434 | 11 | Ordinary log. N=191, baseline 0.5220134603, candidate 0.5246555773. |
| Sphere midpoint, Brier loss | fail | -0.00096929363213055 | 11 | Sphere brier. N=191, baseline 0.1681551371, candidate 0.1691244307. |
| Sphere midpoint, log loss | fail | -0.0025972509261434 | 11 | Sphere log. N=191, baseline 0.5215818375, candidate 0.5241790884. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=191, baseline 0.1683335581, candidate 0.1693294885. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=191, baseline 0.5215818375, candidate 0.5241790884. Score -0.0025972509261434. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23403

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20403](../../question_series/browse/contacts_enrichment.md#phase-20403) · [Earlier phase 20403](../../question_series/browse/contacts_enrichment.md#phase-20403) (four_fail) · Follow [23404](#phase-23404) / [23405](#phase-23405)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00045179585378777 | 14 | Cross-fitted calibration. N=231, baseline 0.08021802223, candidate 0.08066981808. |
| Evaluation Brier loss | pass | 1.8947682489348e-05 | 24 | Evaluation. N=248, baseline 0.08377110126, candidate 0.08375215358. |
| Evaluation squared angular loss | fail | -0.0023549534177572 | 24 | Evaluation angular loss. N=248, baseline 0.2319523361, candidate 0.2343072895. |
| Weakest evaluation block, Brier loss | fail | -0.0006708251990873 | 24 | Four block gains 0.0001483524, 0.0007580757, -0.0006708252, -0.0002049446. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08021802223, candidate 0.08066981808. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0001483524, 0.0007580757, -0.0006708252, -0.0002049446. Score -0.0006708251990873. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23404 and 23405. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 23404

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23403](#phase-23403) · [Earlier phase 20404](../../question_series/browse/contacts_compression.md#phase-20404) (mixed) · Follow [23406](#phase-23406)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.03 | 24 | Clue absent 2/24, present 4/75; direction -1. |
| Evaluation rate difference | fail | 0.0065065065065065 | 27 | Clue absent 2/27, present 5/74; direction -1. |
| Matched evaluation difference | fail | -0.044444444444444 | 91 | Matched 91/101 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.030530530530531 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 2/24, present 4/75; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.030530530530531. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23406. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23405

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23403](#phase-23403) · [Earlier phase 20405](../../question_series/browse/contacts_sphere.md#phase-20405) (mixed) · Follow [23407](#phase-23407)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.024009603841537 | 34 | Clue absent 3/34, present 11/98; direction +1. |
| Evaluation rate difference | fail | 0.046218487394958 | 28 | Clue absent 2/28, present 14/119; direction +1. |
| Matched evaluation difference | fail | 0.030498281786942 | 134 | Matched 134/147 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.010504201680672 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/34, present 11/98; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.010504201680672. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23407. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23406

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23404](#phase-23404) · [Earlier phase 20406](../../question_series/browse/contacts_erasure.md#phase-20406) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00070924215263049 | 11 | Ordinary brier. N=101, baseline 0.06453602805, candidate 0.0652452702. |
| Ordinary midpoint, log loss | fail | -0.006251174501811 | 11 | Ordinary log. N=101, baseline 0.2520912435, candidate 0.258342418. |
| Sphere midpoint, Brier loss | fail | -0.00074003031013468 | 11 | Sphere brier. N=101, baseline 0.06453262369, candidate 0.065272654. |
| Sphere midpoint, log loss | fail | -0.0065512435796564 | 11 | Sphere log. N=101, baseline 0.252069144, candidate 0.2586203876. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=101, baseline 0.06453602805, candidate 0.0652452702. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=101, baseline 0.252069144, candidate 0.2586203876. Score -0.0065512435796564. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23407

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23405](#phase-23405) · [Earlier phase 20407](../../question_series/browse/contacts_overlap.md#phase-20407) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.9141968856865e-05 | 14 | Ordinary brier. N=147, baseline 0.0968963935, candidate 0.09696553547. |
| Ordinary midpoint, log loss | fail | -0.00035703319295483 | 14 | Ordinary log. N=147, baseline 0.3435716069, candidate 0.3439286401. |
| Sphere midpoint, Brier loss | fail | -6.9283819368354e-05 | 14 | Sphere brier. N=147, baseline 0.09689605434, candidate 0.09696533816. |
| Sphere midpoint, log loss | fail | -0.00035785628376883 | 14 | Sphere log. N=147, baseline 0.343569726, candidate 0.3439275823. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=147, baseline 0.0968963935, candidate 0.09696553547. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=147, baseline 0.343569726, candidate 0.3439275823. Score -0.00035785628376883. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23408

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20408](../../question_series/browse/contacts_enrichment.md#phase-20408) · [Earlier phase 20408](../../question_series/browse/contacts_enrichment.md#phase-20408) (mixed) · Follow [23409](#phase-23409) / [23410](#phase-23410)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -5.6871320553403e-05 | 7 | Cross-fitted calibration. N=231, baseline 0.1674765718, candidate 0.1675334431. |
| Evaluation Brier loss | fail | -0.0046481318620104 | 11 | Evaluation. N=248, baseline 0.1589026524, candidate 0.1635507843. |
| Evaluation squared angular loss | fail | -0.0079180073450703 | 11 | Evaluation angular loss. N=248, baseline 0.4192174383, candidate 0.4271354456. |
| Weakest evaluation block, Brier loss | fail | -0.011753168319243 | 11 | Four block gains -0.003089182, 0.001354118, -0.01175317, -0.005777188. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1674765718, candidate 0.1675334431. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003089182, 0.001354118, -0.01175317, -0.005777188. Score -0.011753168319243. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23409 and 23410. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23409

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23408](#phase-23408) · [Earlier phase 20409](../../question_series/browse/contacts_compression.md#phase-20409) (mixed) · Follow [23411](#phase-23411)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19318181818182 | 11 | Clue absent 4/11, present 15/88; direction -1. |
| Evaluation rate difference | fail | -0.10879120879121 | 10 | Clue absent 1/10, present 19/91; direction -1. |
| Matched evaluation difference | fail | -0.090525793650794 | 79 | Matched 79/101 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.20879120879121 | 10 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 4/11, present 15/88; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.20879120879121. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23411. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23410

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23408](#phase-23408) · [Earlier phase 20410](../../question_series/browse/contacts_sphere.md#phase-20410) (four_pass) · Follow [23412](#phase-23412)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16585956416465 | 14 | Clue absent 1/14, present 28/118; direction +1. |
| Evaluation rate difference | fail | -0.036739380022962 | 13 | Clue absent 3/13, present 26/134; direction +1. |
| Matched evaluation difference | fail | -0.043814432989691 | 109 | Matched 109/147 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.11366245694604 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/14, present 28/118; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.11366245694604. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23412. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23411

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23409](#phase-23409) · [Earlier phase 20411](../../question_series/browse/contacts_erasure.md#phase-20411) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 101 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 101 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 101 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 101 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 101 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 101 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23412

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23410](#phase-23410) · [Earlier phase 20412](../../question_series/browse/contacts_overlap.md#phase-20412) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 147 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 147 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 147 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 147 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 147 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [decreasing distance to the named partner]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 147 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23413

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20413](../../question_series/browse/contacts_enrichment.md#phase-20413) · [Earlier phase 20413](../../question_series/browse/contacts_enrichment.md#phase-20413) (mixed) · Follow [23414](#phase-23414) / [23415](#phase-23415)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00040983289642389 | 10 | Cross-fitted calibration. N=231, baseline 0.0817198462, candidate 0.0813100133. |
| Evaluation Brier loss | fail | -0.0003259429686597 | 18 | Evaluation. N=248, baseline 0.08428205092, candidate 0.08460799388. |
| Evaluation squared angular loss | fail | -0.0034643968975114 | 18 | Evaluation angular loss. N=248, baseline 0.2322745531, candidate 0.23573895. |
| Weakest evaluation block, Brier loss | fail | -0.0021270761021615 | 18 | Four block gains 0.0004437928, -0.0009410307, -0.002127076, 0.0008635957. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.0817198462, candidate 0.0813100133. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0004437928, -0.0009410307, -0.002127076, 0.0008635957. Score -0.0021270761021615. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23414 and 23415. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23414

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23413](#phase-23413) · [Earlier phase 20414](../../question_series/browse/contacts_compression.md#phase-20414) (mixed) · Follow [23416](#phase-23416)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.056110458284371 | 23 | Clue absent 3/23, present 11/148; direction -1. |
| Evaluation rate difference | fail | 0.032454724762417 | 33 | Clue absent 4/33, present 15/169; direction -1. |
| Matched evaluation difference | fail | 0.013176801300111 | 181 | Matched 181/202 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0021516944593868 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/23, present 11/148; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0021516944593868. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23416. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23415

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23413](#phase-23413) · [Earlier phase 20415](../../question_series/browse/contacts_sphere.md#phase-20415) (four_pass) · Follow [23417](#phase-23417)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.063492063492063 | 18 | Clue absent 1/18, present 5/42; direction +1. |
| Evaluation rate difference | fail | -0.065934065934066 | 7 | Clue absent 1/7, present 3/39; direction +1. |
| Matched evaluation difference | pass | 0.125 | 30 | Matched 30/46 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.20879120879121 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 1/18, present 5/42; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.20879120879121. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23417. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 23416

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23414](#phase-23414) · [Earlier phase 20416](../../question_series/browse/contacts_erasure.md#phase-20416) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00024991835848218 | 20 | Ordinary brier. N=202, baseline 0.08512819158, candidate 0.08537810994. |
| Ordinary midpoint, log loss | fail | -0.001486969932024 | 20 | Ordinary log. N=202, baseline 0.31141827, candidate 0.3129052399. |
| Sphere midpoint, Brier loss | fail | -0.00024691801634746 | 20 | Sphere brier. N=202, baseline 0.08513288643, candidate 0.08537980445. |
| Sphere midpoint, log loss | fail | -0.0014746659952647 | 20 | Sphere log. N=202, baseline 0.3114423538, candidate 0.3129170198. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=202, baseline 0.08512819158, candidate 0.08537810994. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=202, baseline 0.3114423538, candidate 0.3129170198. Score -0.0014746659952647. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23417

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23415](#phase-23415) · [Earlier phase 20417](../../question_series/browse/contacts_overlap.md#phase-20417) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.0513275434875e-05 | 5 | Ordinary brier. N=46, baseline 0.08059380783, candidate 0.08055329456. |
| Ordinary midpoint, log loss | pass | 5.9168524322584e-05 | 5 | Ordinary log. N=46, baseline 0.3017740805, candidate 0.301714912. |
| Sphere midpoint, Brier loss | pass | 2.5645292694831e-05 | 5 | Sphere brier. N=46, baseline 0.08058651649, candidate 0.0805608712. |
| Sphere midpoint, log loss | fail | -1.5109281469083e-05 | 5 | Sphere log. N=46, baseline 0.3017467874, candidate 0.3017618967. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=46, baseline 0.08059380783, candidate 0.08055329456. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=46, baseline 0.3017467874, candidate 0.3017618967. Score -1.5109281469083e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23418

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20418](../../question_series/browse/contacts_enrichment.md#phase-20418) · [Earlier phase 20418](../../question_series/browse/contacts_enrichment.md#phase-20418) (mixed) · Follow [23419](#phase-23419) / [23420](#phase-23420)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.00065840313959878 | 5 | Evaluation. N=248, baseline 0.1652858628, candidate 0.165944266. |
| Evaluation squared angular loss | fail | -0.0017908689310663 | 5 | Evaluation angular loss. N=248, baseline 0.4268884612, candidate 0.4286793302. |
| Weakest evaluation block, Brier loss | fail | -0.0010077003579688 | 5 | Four block gains -0.0010077, -0.0007866372, -0.0001277085, -0.0005935512. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.1652858628, candidate 0.165944266. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0010077, -0.0007866372, -0.0001277085, -0.0005935512. Score -0.0010077003579688. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23419 and 23420. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23419

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23418](#phase-23418) · [Earlier phase 20419](../../question_series/browse/contacts_compression.md#phase-20419) (mixed) · Follow [23421](#phase-23421)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.021192052980132 | 20 | Clue absent 4/20, present 27/151; direction -1. |
| Evaluation rate difference | fail | -0.041568008418837 | 21 | Clue absent 4/21, present 42/181; direction -1. |
| Matched evaluation difference | fail | -0.028071540453936 | 169 | Matched 169/202 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.089187056037885 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/20, present 27/151; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.089187056037885. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23421. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23420

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23418](#phase-23418) · [Earlier phase 20420](../../question_series/browse/contacts_sphere.md#phase-20420) (mixed) · Follow [23422](#phase-23422)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.090909090909091 | 5 | Clue absent 1/5, present 16/55; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 3/44; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/46 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/5, present 16/55; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23422. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 23421

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23419](#phase-23419) · [Earlier phase 20421](../../question_series/browse/contacts_erasure.md#phase-20421) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00016143612201341 | 20 | Ordinary brier. N=202, baseline 0.1779525506, candidate 0.1777911145. |
| Ordinary midpoint, log loss | pass | 0.00053905184565017 | 20 | Ordinary log. N=202, baseline 0.5431158683, candidate 0.5425768164. |
| Sphere midpoint, Brier loss | pass | 0.00016112407823507 | 20 | Sphere brier. N=202, baseline 0.1779522801, candidate 0.177791156. |
| Sphere midpoint, log loss | pass | 0.00053808899960373 | 20 | Sphere log. N=202, baseline 0.5431150441, candidate 0.5425769551. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=202, baseline 0.1779525506, candidate 0.1777911145. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=202, baseline 0.5431150441, candidate 0.5425769551. Score 0.00053808899960373. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23422

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23420](#phase-23420) · [Earlier phase 20422](../../question_series/browse/contacts_overlap.md#phase-20422) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0016923713859866 | 5 | Ordinary brier. N=46, baseline 0.1112926708, candidate 0.1129850422. |
| Ordinary midpoint, log loss | fail | -0.0038663126056676 | 5 | Ordinary log. N=46, baseline 0.4003725313, candidate 0.4042388439. |
| Sphere midpoint, Brier loss | fail | -0.0016365098543695 | 5 | Sphere brier. N=46, baseline 0.1112847331, candidate 0.112921243. |
| Sphere midpoint, log loss | fail | -0.003727902710165 | 5 | Sphere log. N=46, baseline 0.4003527134, candidate 0.4040806161. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=46, baseline 0.1112926708, candidate 0.1129850422. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=46, baseline 0.4003527134, candidate 0.4040806161. Score -0.003727902710165. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
