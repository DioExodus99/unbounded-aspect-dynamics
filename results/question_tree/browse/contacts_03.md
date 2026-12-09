# Salt-water partner contact · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23273

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20273](../../question_series/browse/contacts_enrichment.md#phase-20273) · [Earlier phase 20273](../../question_series/browse/contacts_enrichment.md#phase-20273) (mixed) · Follow [23274](#phase-23274) / [23275](#phase-23275)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | pass | 0.00016131201108534 | 6 | Evaluation. N=248, baseline 0.08425217833, candidate 0.08409086632. |
| Evaluation squared angular loss | fail | -0.00089448805262501 | 6 | Evaluation angular loss. N=248, baseline 0.232638345, candidate 0.2335328331. |
| Weakest evaluation block, Brier loss | fail | -0.0008410702338034 | 6 | Four block gains 0.002004777, -0.00078612, -0.0001427042, -0.0008410702. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.08425217833, candidate 0.08409086632. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002004777, -0.00078612, -0.0001427042, -0.0008410702. Score -0.0008410702338034. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23274 and 23275. |

Ordinary decision code 63. Equivalent UAD sphere point (0.99115044247788, 0, -0.13274336283186).

## Phase 23274

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23273](#phase-23273) · [Earlier phase 20274](../../question_series/browse/contacts_compression.md#phase-20274) (mixed) · Follow [23276](#phase-23276)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.054778554778555 | 78 | Clue absent 4/78, present 14/132; direction +1. |
| Evaluation rate difference | fail | 0.035238095238095 | 84 | Clue absent 6/84, present 16/150; direction +1. |
| Matched evaluation difference | fail | 0.045004217467986 | 230 | Matched 230/234 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.023333333333333 | 84 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/78, present 14/132; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.023333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23276. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23275

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23273](#phase-23273) · [Earlier phase 20275](../../question_series/browse/contacts_sphere.md#phase-20275) (four_pass) · Follow [23277](#phase-23277)

**Conclusion** · Supported — Calibration rate difference. Failed — Matched evaluation difference. Insufficient — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13333333333333 | 6 | Clue absent 0/6, present 2/15; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 1/11; direction +1. |
| Matched evaluation difference | fail | 0 | 7 | Matched 7/14 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Matched evaluation difference. Insufficient — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 0/6, present 2/15; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23277. |

Ordinary decision code 47. Equivalent UAD sphere point (0.86021505376344, 0.34408602150538, -0.37634408602151).

## Phase 23276

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23274](#phase-23274) · [Earlier phase 20276](../../question_series/browse/contacts_erasure.md#phase-20276) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00039277719510927 | 22 | Ordinary brier. N=234, baseline 0.08493676635, candidate 0.08532954355. |
| Ordinary midpoint, log loss | fail | -0.0024866075894376 | 22 | Ordinary log. N=234, baseline 0.3102380092, candidate 0.3127246168. |
| Sphere midpoint, Brier loss | fail | -0.00039454099108931 | 22 | Sphere brier. N=234, baseline 0.0849392896, candidate 0.08533383059. |
| Sphere midpoint, log loss | fail | -0.0025033193252653 | 22 | Sphere log. N=234, baseline 0.310251741, candidate 0.3127550603. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=234, baseline 0.08493676635, candidate 0.08532954355. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=234, baseline 0.310251741, candidate 0.3127550603. Score -0.0025033193252653. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23277

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23275](#phase-23275) · [Earlier phase 20277](../../question_series/browse/contacts_overlap.md#phase-20277) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 14 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 14 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 14 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 14 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 14 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [another nearby sodium competing for the partner]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 14 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23278

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20278](../../question_series/browse/contacts_enrichment.md#phase-20278) · [Earlier phase 20278](../../question_series/browse/contacts_enrichment.md#phase-20278) (mixed) · Follow [23279](#phase-23279) / [23280](#phase-23280)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 248 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 248 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, -0.0002326577, -0.0005438705, 0.0003079517. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, -0.0002326577, -0.0005438705, 0.0003079517. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23279 and 23280. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23279

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23278](#phase-23278) · [Earlier phase 20279](../../question_series/browse/contacts_compression.md#phase-20279) (four_fail) · Follow [23281](#phase-23281)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.030947775628627 | 22 | Clue absent 4/22, present 40/188; direction +1. |
| Evaluation rate difference | fail | 0.016295025728988 | 22 | Clue absent 4/22, present 42/212; direction +1. |
| Matched evaluation difference | fail | -0.0030561478322672 | 213 | Matched 213/234 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.029159519725557 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/22, present 40/188; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.029159519725557. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23281. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23280

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23278](#phase-23278) · [Earlier phase 20280](../../question_series/browse/contacts_sphere.md#phase-20280) (four_pass) · Follow [23282](#phase-23282)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 1/3, present 3/18; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 3/13; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/14 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/3, present 3/18; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23282. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23281

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23279](#phase-23279) · [Earlier phase 20281](../../question_series/browse/contacts_erasure.md#phase-20281) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00061556423615519 | 22 | Ordinary brier. N=234, baseline 0.1581476578, candidate 0.158763222. |
| Ordinary midpoint, log loss | fail | -0.0017583268962563 | 22 | Ordinary log. N=234, baseline 0.4962679198, candidate 0.4980262467. |
| Sphere midpoint, Brier loss | fail | -0.00060019748914586 | 22 | Sphere brier. N=234, baseline 0.1581473786, candidate 0.1587475761. |
| Sphere midpoint, log loss | fail | -0.0017161680502686 | 22 | Sphere log. N=234, baseline 0.4962670642, candidate 0.4979832323. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=234, baseline 0.1581476578, candidate 0.158763222. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=234, baseline 0.4962670642, candidate 0.4979832323. Score -0.0017161680502686. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23282

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23280](#phase-23280) · [Earlier phase 20282](../../question_series/browse/contacts_overlap.md#phase-20282) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 14 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 14 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 14 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 14 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 14 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 14 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23283

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20283](../../question_series/browse/contacts_enrichment.md#phase-20283) · [Earlier phase 20283](../../question_series/browse/contacts_enrichment.md#phase-20283) (mixed) · Follow [23284](#phase-23284) / [23285](#phase-23285)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0003353681329256 | 10 | Cross-fitted calibration. N=231, baseline 0.08068754071, candidate 0.08102290884. |
| Evaluation Brier loss | fail | -1.8499227632487e-05 | 18 | Evaluation. N=248, baseline 0.08415487515, candidate 0.08417337437. |
| Evaluation squared angular loss | fail | -0.0026403265221898 | 18 | Evaluation angular loss. N=248, baseline 0.2329950108, candidate 0.2356353373. |
| Weakest evaluation block, Brier loss | fail | -0.0011423200356595 | 18 | Four block gains -0.0001051797, 0.0003725496, -0.00114232, 0.0006803167. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08068754071, candidate 0.08102290884. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001051797, 0.0003725496, -0.00114232, 0.0006803167. Score -0.0011423200356595. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23284 and 23285. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23284

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23283](#phase-23283) · [Earlier phase 20284](../../question_series/browse/contacts_compression.md#phase-20284) (incomplete) · Follow [23286](#phase-23286)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.015032679738562 | 40 | Clue absent 4/40, present 13/153; direction -1. |
| Evaluation rate difference | fail | -0.027320359281437 | 48 | Clue absent 3/48, present 15/167; direction -1. |
| Matched evaluation difference | fail | -0.027031294568274 | 202 | Matched 202/215 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.04815369261477 | 48 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/40, present 13/153; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.04815369261477. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23286. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23285

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23283](#phase-23283) · [Earlier phase 20285](../../question_series/browse/contacts_sphere.md#phase-20285) (four_pass) · Follow [23287](#phase-23287)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.044444444444444 | 18 | Clue absent 1/18, present 2/20; direction +1. |
| Evaluation rate difference | fail | 0.010989010989011 | 7 | Clue absent 1/7, present 4/26; direction +1. |
| Matched evaluation difference | fail | 0.071428571428571 | 20 | Matched 20/33 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.13186813186813 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/18, present 2/20; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.13186813186813. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23287. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23286

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23284](#phase-23284) · [Earlier phase 20286](../../question_series/browse/contacts_erasure.md#phase-20286) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00063457713988377 | 40 | Ordinary brier. N=215, baseline 0.07689654819, candidate 0.07626197105. |
| Ordinary midpoint, log loss | pass | 0.0040801362407923 | 40 | Ordinary log. N=215, baseline 0.2888548028, candidate 0.2847746666. |
| Sphere midpoint, Brier loss | pass | 0.00064999128460966 | 40 | Sphere brier. N=215, baseline 0.07689300007, candidate 0.07624300879. |
| Sphere midpoint, log loss | pass | 0.0042055692087551 | 40 | Sphere log. N=215, baseline 0.2888350725, candidate 0.2846295033. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=215, baseline 0.07689654819, candidate 0.07626197105. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=215, baseline 0.2888350725, candidate 0.2846295033. Score 0.0042055692087551. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23287

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23285](#phase-23285) · [Earlier phase 20287](../../question_series/browse/contacts_overlap.md#phase-20287) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0025333153605913 | 7 | Ordinary brier. N=33, baseline 0.1311909946, candidate 0.13372431. |
| Ordinary midpoint, log loss | fail | -0.015669500781475 | 7 | Ordinary log. N=33, baseline 0.4383468023, candidate 0.454016303. |
| Sphere midpoint, Brier loss | fail | -0.0025564284986139 | 7 | Sphere brier. N=33, baseline 0.1312286985, candidate 0.133785127. |
| Sphere midpoint, log loss | fail | -0.015898826634058 | 7 | Sphere log. N=33, baseline 0.4385510061, candidate 0.4544498328. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=33, baseline 0.1311909946, candidate 0.13372431. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=33, baseline 0.4385510061, candidate 0.4544498328. Score -0.015898826634058. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23288

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20288](../../question_series/browse/contacts_enrichment.md#phase-20288) · [Earlier phase 20288](../../question_series/browse/contacts_enrichment.md#phase-20288) (mixed) · Follow [23289](#phase-23289) / [23290](#phase-23290)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0008060828101055 | 10 | Cross-fitted calibration. N=231, baseline 0.1660890903, candidate 0.1668951731. |
| Evaluation Brier loss | fail | -0.0073957311836974 | 18 | Evaluation. N=248, baseline 0.1589669116, candidate 0.1663626428. |
| Evaluation squared angular loss | fail | -0.013032033847586 | 18 | Evaluation angular loss. N=248, baseline 0.4191412224, candidate 0.4321732563. |
| Weakest evaluation block, Brier loss | fail | -0.012195908973252 | 18 | Four block gains -0.005240931, -0.01219591, -0.007192861, -0.005749563. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1660890903, candidate 0.1668951731. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.005240931, -0.01219591, -0.007192861, -0.005749563. Score -0.012195908973252. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23289 and 23290. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23289

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23288](#phase-23288) · [Earlier phase 20289](../../question_series/browse/contacts_compression.md#phase-20289) (incomplete) · Follow [23291](#phase-23291)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11699346405229 | 40 | Clue absent 12/40, present 28/153; direction -1. |
| Evaluation rate difference | fail | -0.14134231536926 | 48 | Clue absent 5/48, present 41/167; direction -1. |
| Matched evaluation difference | fail | -0.14003096858319 | 202 | Matched 202/215 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.16217564870259 | 48 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 12/40, present 28/153; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.16217564870259. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23291. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23290

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23288](#phase-23288) · [Earlier phase 20290](../../question_series/browse/contacts_sphere.md#phase-20290) (mixed) · Follow [23292](#phase-23292)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.022222222222222 | 18 | Clue absent 4/18, present 4/20; direction -1. |
| Evaluation rate difference | fail | -0.11538461538462 | 7 | Clue absent 0/7, present 3/26; direction -1. |
| Matched evaluation difference | fail | -0.21428571428571 | 20 | Matched 20/33 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.15384615384615 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/18, present 4/20; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.15384615384615. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23292. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23291

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23289](#phase-23289) · [Earlier phase 20291](../../question_series/browse/contacts_erasure.md#phase-20291) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 215 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 215 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 215 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 215 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 215 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 215 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23292

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23290](#phase-23290) · [Earlier phase 20292](../../question_series/browse/contacts_overlap.md#phase-20292) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.2016574357143e-05 | 7 | Ordinary brier. N=33, baseline 0.09938273771, candidate 0.09932072114. |
| Ordinary midpoint, log loss | pass | 0.00061847854734476 | 7 | Ordinary log. N=33, baseline 0.3637006432, candidate 0.3630821647. |
| Sphere midpoint, Brier loss | pass | 0.0001300377461559 | 7 | Sphere brier. N=33, baseline 0.09937560951, candidate 0.09924557176. |
| Sphere midpoint, log loss | pass | 0.00079548649913636 | 7 | Sphere log. N=33, baseline 0.3636803075, candidate 0.362884821. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=33, baseline 0.09938273771, candidate 0.09932072114. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=33, baseline 0.3636803075, candidate 0.362884821. Score 0.00079548649913636. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23293

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20293](../../question_series/browse/contacts_enrichment.md#phase-20293) · [Earlier phase 20293](../../question_series/browse/contacts_enrichment.md#phase-20293) (incomplete) · Follow [23294](#phase-23294) / [23295](#phase-23295)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 231 cases, minimum required support 0. |
| Evaluation Brier loss | fail | -6.0192974948289e-05 | 6 | Evaluation. N=248, baseline 0.08455183287, candidate 0.08461202585. |
| Evaluation squared angular loss | fail | -0.00072372626932202 | 6 | Evaluation angular loss. N=248, baseline 0.2345159299, candidate 0.2352396562. |
| Weakest evaluation block, Brier loss | fail | -0.00096905391657002 | 6 | Four block gains 0.001156142, -0.0008455314, 0.0002016392, -0.0009690539. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.08455183287, candidate 0.08461202585. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001156142, -0.0008455314, 0.0002016392, -0.0009690539. Score -0.00096905391657002. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23294 and 23295. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23294

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23293](#phase-23293) · [Earlier phase 20294](../../question_series/browse/contacts_compression.md#phase-20294) (mixed) · Follow [23296](#phase-23296)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.065282406220627 | 83 | Clue absent 4/83, present 16/141; direction +1. |
| Evaluation rate difference | fail | 0.02597119161938 | 87 | Clue absent 6/87, present 15/158; direction +1. |
| Matched evaluation difference | fail | 0.023954836740922 | 245 | Matched 245/245 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.014476938745817 | 87 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/83, present 16/141; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.014476938745817. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23296. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23295

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23293](#phase-23293) · [Earlier phase 20295](../../question_series/browse/contacts_sphere.md#phase-20295) (incomplete) · Follow [23297](#phase-23297)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 0/1, present 0/6; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 2/3; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/3 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/1, present 0/6; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23297. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23296

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23294](#phase-23294) · [Earlier phase 20296](../../question_series/browse/contacts_erasure.md#phase-20296) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00018882234962021 | 55 | Ordinary brier. N=245, baseline 0.07826593755, candidate 0.0784547599. |
| Ordinary midpoint, log loss | fail | -0.0012401591598363 | 55 | Ordinary log. N=245, baseline 0.2917931988, candidate 0.293033358. |
| Sphere midpoint, Brier loss | fail | -0.00019430131664509 | 55 | Sphere brier. N=245, baseline 0.07825994436, candidate 0.07845424568. |
| Sphere midpoint, log loss | fail | -0.0012742690943464 | 55 | Sphere log. N=245, baseline 0.2917560884, candidate 0.2930303575. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=245, baseline 0.07826593755, candidate 0.0784547599. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=245, baseline 0.2917560884, candidate 0.2930303575. Score -0.0012742690943464. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23297

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23295](#phase-23295) · [Earlier phase 20297](../../question_series/browse/contacts_overlap.md#phase-20297) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23298

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20298](../../question_series/browse/contacts_enrichment.md#phase-20298) · [Earlier phase 20298](../../question_series/browse/contacts_enrichment.md#phase-20298) (incomplete) · Follow [23299](#phase-23299) / [23300](#phase-23300)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 248 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 248 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, -0.009253934, -0.00555342, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, -0.009253934, -0.00555342, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23299 and 23300. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23299

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23298](#phase-23298) · [Earlier phase 20299](../../question_series/browse/contacts_compression.md#phase-20299) (mixed) · Follow [23301](#phase-23301)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.089295320064551 | 55 | Clue absent 15/55, present 31/169; direction -1. |
| Evaluation rate difference | fail | -0.137773899554 | 54 | Clue absent 5/54, present 44/191; direction -1. |
| Matched evaluation difference | fail | -0.14620420591874 | 245 | Matched 245/245 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.15629241807252 | 54 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 15/55, present 31/169; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.15629241807252. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23301. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23300

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23298](#phase-23298) · [Earlier phase 20300](../../question_series/browse/contacts_sphere.md#phase-20300) (incomplete) · Follow [23302](#phase-23302)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 1/3, present 1/4; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 0/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/3 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/3, present 1/4; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23302. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23301

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23299](#phase-23299) · [Earlier phase 20301](../../question_series/browse/contacts_erasure.md#phase-20301) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0024135643762106 | 30 | Ordinary brier. N=245, baseline 0.1625622667, candidate 0.1601487023. |
| Ordinary midpoint, log loss | pass | 0.0070433764466492 | 30 | Ordinary log. N=245, baseline 0.5078878032, candidate 0.5008444268. |
| Sphere midpoint, Brier loss | pass | 0.0023647174427513 | 30 | Sphere brier. N=245, baseline 0.1625109956, candidate 0.1601462782. |
| Sphere midpoint, log loss | pass | 0.0069129391024939 | 30 | Sphere log. N=245, baseline 0.5077503922, candidate 0.5008374531. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=245, baseline 0.1625622667, candidate 0.1601487023. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=245, baseline 0.5077503922, candidate 0.5008374531. Score 0.0069129391024939. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23302

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23300](#phase-23300) · [Earlier phase 20302](../../question_series/browse/contacts_overlap.md#phase-20302) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23303

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20303](../../question_series/browse/contacts_enrichment.md#phase-20303) · [Earlier phase 20303](../../question_series/browse/contacts_enrichment.md#phase-20303) (mixed) · Follow [23304](#phase-23304) / [23305](#phase-23305)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | pass | 0.00028193028912023 | 6 | Evaluation. N=248, baseline 0.08404875676, candidate 0.08376682647. |
| Evaluation squared angular loss | fail | -0.0013892694964353 | 6 | Evaluation angular loss. N=248, baseline 0.2326079978, candidate 0.2339972673. |
| Weakest evaluation block, Brier loss | fail | -0.0013238845091065 | 6 | Four block gains -0.000872661, 0.0009123116, -0.001323885, 0.002392359. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.08404875676, candidate 0.08376682647. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.000872661, 0.0009123116, -0.001323885, 0.002392359. Score -0.0013238845091065. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23304 and 23305. |

Ordinary decision code 63. Equivalent UAD sphere point (0.99115044247788, 0, -0.13274336283186).

## Phase 23304

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23303](#phase-23303) · [Earlier phase 20304](../../question_series/browse/contacts_compression.md#phase-20304) (mixed) · Follow [23306](#phase-23306)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.011816496756256 | 52 | Clue absent 5/52, present 14/166; direction -1. |
| Evaluation rate difference | fail | -0.015973097940311 | 52 | Clue absent 4/52, present 17/183; direction -1. |
| Matched evaluation difference | fail | -0.036666666666667 | 212 | Matched 212/235 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.03520386717108 | 52 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/52, present 14/166; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.03520386717108. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23306. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23305

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23303](#phase-23303) · [Earlier phase 20305](../../question_series/browse/contacts_sphere.md#phase-20305) (mixed) · Follow [23307](#phase-23307)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14285714285714 | 6 | Clue absent 0/6, present 1/7; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 2/10; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/13 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/6, present 1/7; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23307. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 23306

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23304](#phase-23304) · [Earlier phase 20306](../../question_series/browse/contacts_erasure.md#phase-20306) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00025698599274579 | 24 | Ordinary brier. N=235, baseline 0.08143540581, candidate 0.08169239181. |
| Ordinary midpoint, log loss | fail | -0.0017282330661683 | 24 | Ordinary log. N=235, baseline 0.3014117722, candidate 0.3031400053. |
| Sphere midpoint, Brier loss | fail | -0.00027043211483876 | 24 | Sphere brier. N=235, baseline 0.08143434805, candidate 0.08170478016. |
| Sphere midpoint, log loss | fail | -0.0018250447538002 | 24 | Sphere log. N=235, baseline 0.3014057094, candidate 0.3032307541. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=235, baseline 0.08143540581, candidate 0.08169239181. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=235, baseline 0.3014057094, candidate 0.3032307541. Score -0.0018250447538002. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23307

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23305](#phase-23305) · [Earlier phase 20307](../../question_series/browse/contacts_overlap.md#phase-20307) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 13 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 13 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23308

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20308](../../question_series/browse/contacts_enrichment.md#phase-20308) · [Earlier phase 20308](../../question_series/browse/contacts_enrichment.md#phase-20308) (mixed) · Follow [23309](#phase-23309) / [23310](#phase-23310)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.010304345245529 | 6 | Evaluation. N=248, baseline 0.1589784696, candidate 0.1692828149. |
| Evaluation squared angular loss | fail | -0.017718248036821 | 6 | Evaluation angular loss. N=248, baseline 0.4190864278, candidate 0.4368046758. |
| Weakest evaluation block, Brier loss | fail | -0.017763940999809 | 6 | Four block gains -0.008969266, -0.01776394, -0.008653378, -0.006576471. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.1589784696, candidate 0.1692828149. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.008969266, -0.01776394, -0.008653378, -0.006576471. Score -0.017763940999809. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23309 and 23310. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23309

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23308](#phase-23308) · [Earlier phase 20309](../../question_series/browse/contacts_compression.md#phase-20309) (mixed) · Follow [23311](#phase-23311)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10773864689527 | 52 | Clue absent 15/52, present 30/166; direction -1. |
| Evaluation rate difference | fail | -0.18274485077764 | 52 | Clue absent 3/52, present 44/183; direction -1. |
| Matched evaluation difference | fail | -0.16454545454545 | 212 | Matched 212/235 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.20197562000841 | 52 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 15/52, present 30/166; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.20197562000841. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23311. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23310

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23308](#phase-23308) · [Earlier phase 20310](../../question_series/browse/contacts_sphere.md#phase-20310) (mixed) · Follow [23312](#phase-23312)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11904761904762 | 6 | Clue absent 1/6, present 2/7; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 2/3, present 0/10; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/13 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/6, present 2/7; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23312. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 23311

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23309](#phase-23309) · [Earlier phase 20311](../../question_series/browse/contacts_erasure.md#phase-20311) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00012108788656004 | 5 | Ordinary brier. N=235, baseline 0.1640316309, candidate 0.1641527187. |
| Ordinary midpoint, log loss | fail | -0.00032150040711454 | 5 | Ordinary log. N=235, baseline 0.5120455865, candidate 0.5123670869. |
| Sphere midpoint, Brier loss | fail | -0.0001150403819272 | 5 | Sphere brier. N=235, baseline 0.1639399857, candidate 0.1640550261. |
| Sphere midpoint, log loss | fail | -0.00031003203467439 | 5 | Sphere log. N=235, baseline 0.5118064329, candidate 0.5121164649. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=235, baseline 0.1640316309, candidate 0.1641527187. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=235, baseline 0.5118064329, candidate 0.5121164649. Score -0.00031003203467439. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23312

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23310](#phase-23310) · [Earlier phase 20312](../../question_series/browse/contacts_overlap.md#phase-20312) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 13 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 13 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23313

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20313](../../question_series/browse/contacts_enrichment.md#phase-20313) · [Earlier phase 20313](../../question_series/browse/contacts_enrichment.md#phase-20313) (mixed) · Follow [23314](#phase-23314) / [23315](#phase-23315)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -1.317736690308e-05 | 7 | Cross-fitted calibration. N=231, baseline 0.08014735884, candidate 0.08016053621. |
| Evaluation Brier loss | pass | 0.00044321965624686 | 11 | Evaluation. N=248, baseline 0.08414752378, candidate 0.08370430413. |
| Evaluation squared angular loss | fail | -0.00023630475914438 | 11 | Evaluation angular loss. N=248, baseline 0.2324444687, candidate 0.2326807734. |
| Weakest evaluation block, Brier loss | fail | -0.00060495881518651 | 11 | Four block gains 0.001975625, 9.026292e-05, -1.351367e-05, -0.0006049588. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08014735884, candidate 0.08016053621. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001975625, 9.026292e-05, -1.351367e-05, -0.0006049588. Score -0.00060495881518651. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23314 and 23315. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 23314

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23313](#phase-23313) · [Earlier phase 20314](../../question_series/browse/contacts_compression.md#phase-20314) (mixed) · Follow [23316](#phase-23316)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.050468637346792 | 73 | Clue absent 4/73, present 12/114; direction +1. |
| Evaluation rate difference | fail | 0.023076923076923 | 78 | Clue absent 6/78, present 14/140; direction +1. |
| Matched evaluation difference | fail | 0.016015144160363 | 216 | Matched 216/218 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.01025641025641 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/73, present 12/114; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.01025641025641. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23316. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23315

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23313](#phase-23313) · [Earlier phase 20315](../../question_series/browse/contacts_sphere.md#phase-20315) (mixed) · Follow [23317](#phase-23317)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12121212121212 | 11 | Clue absent 0/11, present 4/33; direction +1. |
| Evaluation rate difference | pass | 0.14285714285714 | 9 | Clue absent 0/9, present 3/21; direction +1. |
| Matched evaluation difference | pass | 0.14285714285714 | 22 | Matched 22/30 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.031746031746032 | 9 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 0/11, present 4/33; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.031746031746032. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23317. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23316

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23314](#phase-23314) · [Earlier phase 20316](../../question_series/browse/contacts_erasure.md#phase-20316) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 3.165049318761e-05 | 23 | Ordinary brier. N=218, baseline 0.08320844583, candidate 0.08317679534. |
| Ordinary midpoint, log loss | pass | 0.00011349311508396 | 23 | Ordinary log. N=218, baseline 0.3058290933, candidate 0.3057156002. |
| Sphere midpoint, Brier loss | pass | 3.0858084369395e-05 | 23 | Sphere brier. N=218, baseline 0.08321023666, candidate 0.08317937858. |
| Sphere midpoint, log loss | pass | 0.00011285660640509 | 23 | Sphere log. N=218, baseline 0.3058411637, candidate 0.3057283071. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=218, baseline 0.08320844583, candidate 0.08317679534. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=218, baseline 0.3058411637, candidate 0.3057283071. Score 0.00011285660640509. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23317

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23315](#phase-23315) · [Earlier phase 20317](../../question_series/browse/contacts_overlap.md#phase-20317) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 30 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 30 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 30 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 30 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 30 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [another nearby sodium competing for the partner]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 30 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23318

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20318](../../question_series/browse/contacts_enrichment.md#phase-20318) · [Earlier phase 20318](../../question_series/browse/contacts_enrichment.md#phase-20318) (mixed) · Follow [23319](#phase-23319) / [23320](#phase-23320)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.00077547296662117 | 5 | Evaluation. N=248, baseline 0.165192899, candidate 0.165968372. |
| Evaluation squared angular loss | fail | -0.0019475460776223 | 5 | Evaluation angular loss. N=248, baseline 0.4267553956, candidate 0.4287029417. |
| Weakest evaluation block, Brier loss | fail | -0.0012572974899497 | 5 | Four block gains -0.0007200367, -0.001257297, -5.346539e-05, -0.001018774. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.165192899, candidate 0.165968372. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0007200367, -0.001257297, -5.346539e-05, -0.001018774. Score -0.0012572974899497. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23319 and 23320. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23319

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23318](#phase-23318) · [Earlier phase 20319](../../question_series/browse/contacts_compression.md#phase-20319) (mixed) · Follow [23321](#phase-23321)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.01437125748503 | 20 | Clue absent 4/20, present 31/167; direction -1. |
| Evaluation rate difference | fail | -0.037950205462896 | 21 | Clue absent 4/21, present 45/197; direction -1. |
| Matched evaluation difference | fail | -0.023226925225308 | 185 | Matched 185/218 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.085569253081943 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/20, present 31/167; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.085569253081943. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23321. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23320

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23318](#phase-23318) · [Earlier phase 20320](../../question_series/browse/contacts_sphere.md#phase-20320) (mixed) · Follow [23322](#phase-23322)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10769230769231 | 5 | Clue absent 1/5, present 12/39; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 0/28; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/30 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/5, present 12/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23322. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 23321

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23319](#phase-23319) · [Earlier phase 20321](../../question_series/browse/contacts_erasure.md#phase-20321) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00013691676853883 | 20 | Ordinary brier. N=218, baseline 0.1756000963, candidate 0.1754631795. |
| Ordinary midpoint, log loss | pass | 0.000445292519756 | 20 | Ordinary log. N=218, baseline 0.5371034868, candidate 0.5366581942. |
| Sphere midpoint, Brier loss | pass | 0.00013655281066907 | 20 | Sphere brier. N=218, baseline 0.1755998102, candidate 0.1754632574. |
| Sphere midpoint, log loss | pass | 0.00044415575607815 | 20 | Sphere log. N=218, baseline 0.537102603, candidate 0.5366584473. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=218, baseline 0.1756000963, candidate 0.1754631795. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=218, baseline 0.537102603, candidate 0.5366584473. Score 0.00044415575607815. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23322

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23320](#phase-23320) · [Earlier phase 20322](../../question_series/browse/contacts_overlap.md#phase-20322) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 30 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 30 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 30 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 30 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 30 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 30 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).
