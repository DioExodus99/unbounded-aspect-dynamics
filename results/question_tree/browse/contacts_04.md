# Salt-water partner contact · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23323

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20323](../../question_series/browse/contacts_enrichment.md#phase-20323) · [Earlier phase 20323](../../question_series/browse/contacts_enrichment.md#phase-20323) (mixed) · Follow [23324](#phase-23324) / [23325](#phase-23325)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 248 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 248 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 0.001322649, unscored, unscored, -0.00101866. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 0.001322649, unscored, unscored, -0.00101866. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23324 and 23325. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23324

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23323](#phase-23323) · [Earlier phase 20324](../../question_series/browse/contacts_compression.md#phase-20324) (mixed) · Follow [23326](#phase-23326)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.065057008718981 | 84 | Clue absent 4/84, present 16/142; direction +1. |
| Evaluation rate difference | fail | 0.040387966962188 | 83 | Clue absent 5/83, present 16/159; direction +1. |
| Matched evaluation difference | fail | 0.03990055152226 | 242 | Matched 242/242 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.028339774191104 | 83 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/84, present 16/142; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.028339774191104. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23326. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23325

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23323](#phase-23323) · [Earlier phase 20325](../../question_series/browse/contacts_sphere.md#phase-20325) (mixed) · Follow [23327](#phase-23327)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23327. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23326

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23324](#phase-23324) · [Earlier phase 20326](../../question_series/browse/contacts_erasure.md#phase-20326) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0002935165263072 | 38 | Ordinary brier. N=242, baseline 0.07892673655, candidate 0.07922025308. |
| Ordinary midpoint, log loss | fail | -0.0019266857005142 | 38 | Ordinary log. N=242, baseline 0.2929351514, candidate 0.2948618371. |
| Sphere midpoint, Brier loss | fail | -0.000302867151206 | 38 | Sphere brier. N=242, baseline 0.07891732487, candidate 0.07922019202. |
| Sphere midpoint, log loss | fail | -0.0019956430867647 | 38 | Sphere log. N=242, baseline 0.292865826, candidate 0.2948614691. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=242, baseline 0.07892673655, candidate 0.07922025308. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=242, baseline 0.292865826, candidate 0.2948614691. Score -0.0019956430867647. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23327

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23325](#phase-23325) · [Earlier phase 20327](../../question_series/browse/contacts_overlap.md#phase-20327) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 6 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 6 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 6 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 6 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 6 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 6 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23328

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20328](../../question_series/browse/contacts_enrichment.md#phase-20328) · [Earlier phase 20328](../../question_series/browse/contacts_enrichment.md#phase-20328) (incomplete) · Follow [23329](#phase-23329) / [23330](#phase-23330)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 2 | Evaluation. Scored 248 cases, minimum required support 2. |
| Evaluation squared angular loss | insufficient | — | 2 | Evaluation angular loss. Scored 248 cases, minimum required support 2. |
| Weakest evaluation block, Brier loss | insufficient | — | 2 | Four block gains unscored, unscored, unscored, 0.0005182057. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, 0.0005182057. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23329 and 23330. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23329

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23328](#phase-23328) · [Earlier phase 20329](../../question_series/browse/contacts_compression.md#phase-20329) (four_fail) · Follow [23331](#phase-23331)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.028555431131019 | 38 | Clue absent 7/38, present 40/188; direction +1. |
| Evaluation rate difference | fail | 0.057976506252368 | 39 | Clue absent 6/39, present 43/203; direction +1. |
| Matched evaluation difference | fail | 0.053278874517813 | 242 | Matched 242/242 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.032335480611343 | 39 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 7/38, present 40/188; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.032335480611343. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23331. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23330

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23328](#phase-23328) · [Earlier phase 20330](../../question_series/browse/contacts_sphere.md#phase-20330) (mixed) · Follow [23332](#phase-23332)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 1/3, present 0/2; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 0/5; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/6 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/3, present 0/2; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23332. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23331

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23329](#phase-23329) · [Earlier phase 20331](../../question_series/browse/contacts_erasure.md#phase-20331) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00012539947392867 | 30 | Ordinary brier. N=242, baseline 0.1613820485, candidate 0.161507448. |
| Ordinary midpoint, log loss | fail | -0.00038334967928311 | 30 | Ordinary log. N=242, baseline 0.5035148517, candidate 0.5038982014. |
| Sphere midpoint, Brier loss | fail | -0.00012577769957992 | 30 | Sphere brier. N=242, baseline 0.1613810369, candidate 0.1615068146. |
| Sphere midpoint, log loss | fail | -0.00038468213322285 | 30 | Sphere log. N=242, baseline 0.5035116993, candidate 0.5038963814. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=242, baseline 0.1613820485, candidate 0.161507448. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=242, baseline 0.5035116993, candidate 0.5038963814. Score -0.00038468213322285. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23332

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23330](#phase-23330) · [Earlier phase 20332](../../question_series/browse/contacts_overlap.md#phase-20332) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 6 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 6 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 6 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 6 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 6 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 6 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23333

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20333](../../question_series/browse/contacts_enrichment.md#phase-20333) · [Earlier phase 20333](../../question_series/browse/contacts_enrichment.md#phase-20333) (four_pass) · Follow [23334](#phase-23334) / [23335](#phase-23335)

**Conclusion** · Failed — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00023162966689325 | 9 | Cross-fitted calibration. N=231, baseline 0.07921657349, candidate 0.07944820315. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 248 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 248 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.002561687, unscored, unscored, 6.375255e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07921657349, candidate 0.07944820315. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.002561687, unscored, unscored, 6.375255e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23334 and 23335. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 23334

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23333](#phase-23333) · [Earlier phase 20334](../../question_series/browse/contacts_compression.md#phase-20334) (mixed) · Follow [23336](#phase-23336)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.059476439790576 | 25 | Clue absent 1/25, present 19/191; direction +1. |
| Evaluation rate difference | fail | -0.067418546365915 | 19 | Clue absent 3/19, present 19/210; direction +1. |
| Matched evaluation difference | fail | -0.066666666666667 | 198 | Matched 198/229 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.12005012531328 | 19 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/25, present 19/191; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.12005012531328. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23336. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23335

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23333](#phase-23333) · [Earlier phase 20335](../../question_series/browse/contacts_sphere.md#phase-20335) (four_pass) · Follow [23337](#phase-23337)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23337. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23336

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23334](#phase-23334) · [Earlier phase 20336](../../question_series/browse/contacts_erasure.md#phase-20336) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00043794056177525 | 25 | Ordinary brier. N=229, baseline 0.08710210909, candidate 0.08666416853. |
| Ordinary midpoint, log loss | pass | 0.0026350738277284 | 25 | Ordinary log. N=229, baseline 0.3180222905, candidate 0.3153872167. |
| Sphere midpoint, Brier loss | pass | 0.00044788709178324 | 25 | Sphere brier. N=229, baseline 0.08711587314, candidate 0.08666798605. |
| Sphere midpoint, log loss | pass | 0.0027146645632152 | 25 | Sphere log. N=229, baseline 0.3181214074, candidate 0.3154067428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=229, baseline 0.08710210909, candidate 0.08666416853. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=229, baseline 0.3181214074, candidate 0.3154067428. Score 0.0027146645632152. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23337

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23335](#phase-23335) · [Earlier phase 20337](../../question_series/browse/contacts_overlap.md#phase-20337) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 19 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 19 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 19 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 19 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 19 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 19 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23338

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20338](../../question_series/browse/contacts_enrichment.md#phase-20338) · [Earlier phase 20338](../../question_series/browse/contacts_enrichment.md#phase-20338) (mixed) · Follow [23339](#phase-23339) / [23340](#phase-23340)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.010908881877253 | 6 | Evaluation. N=248, baseline 0.1648574002, candidate 0.175766282. |
| Evaluation squared angular loss | fail | -0.017770396441411 | 6 | Evaluation angular loss. N=248, baseline 0.427711664, candidate 0.4454820604. |
| Weakest evaluation block, Brier loss | fail | -0.017361178524031 | 6 | Four block gains -0.01355726, -0.01736118, -0.01061948, -0.002385686. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.1648574002, candidate 0.175766282. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.01355726, -0.01736118, -0.01061948, -0.002385686. Score -0.017361178524031. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23339 and 23340. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23339

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23338](#phase-23338) · [Earlier phase 20339](../../question_series/browse/contacts_compression.md#phase-20339) (mixed) · Follow [23341](#phase-23341)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0066298342541436 | 35 | Clue absent 7/35, present 35/181; direction -1. |
| Evaluation rate difference | fail | -0.11585022522523 | 37 | Clue absent 4/37, present 43/192; direction -1. |
| Matched evaluation difference | fail | -0.11808731808732 | 228 | Matched 228/229 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14287725225225 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 7/35, present 35/181; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14287725225225. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23341. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23340

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23338](#phase-23338) · [Earlier phase 20340](../../question_series/browse/contacts_sphere.md#phase-20340) (mixed) · Follow [23342](#phase-23342)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.38888888888889 | 6 | Clue absent 1/6, present 5/9; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 2/3, present 0/16; direction +1. |
| Matched evaluation difference | insufficient | — | 7 | Matched 7/19 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/6, present 5/9; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23342. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 23341

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23339](#phase-23339) · [Earlier phase 20341](../../question_series/browse/contacts_erasure.md#phase-20341) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00021167576856734 | 25 | Ordinary brier. N=229, baseline 0.1634069344, candidate 0.1631952586. |
| Ordinary midpoint, log loss | pass | 0.00066454312939968 | 25 | Ordinary log. N=229, baseline 0.5084929962, candidate 0.5078284531. |
| Sphere midpoint, Brier loss | pass | 0.00021052531914115 | 25 | Sphere brier. N=229, baseline 0.1634058491, candidate 0.1631953237. |
| Sphere midpoint, log loss | pass | 0.00066097728277781 | 25 | Sphere log. N=229, baseline 0.5084896314, candidate 0.5078286541. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=229, baseline 0.1634069344, candidate 0.1631952586. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=229, baseline 0.5084896314, candidate 0.5078286541. Score 0.00066097728277781. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23342

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23340](#phase-23340) · [Earlier phase 20342](../../question_series/browse/contacts_overlap.md#phase-20342) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 19 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 19 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 19 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 19 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 19 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 19 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23343

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20343](../../question_series/browse/contacts_enrichment.md#phase-20343) · [Earlier phase 20343](../../question_series/browse/contacts_enrichment.md#phase-20343) (mixed) · Follow [23344](#phase-23344) / [23345](#phase-23345)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 231 cases, minimum required support 4. |
| Evaluation Brier loss | fail | -1.162569497018e-05 | 6 | Evaluation. N=248, baseline 0.08460144545, candidate 0.08461307115. |
| Evaluation squared angular loss | fail | -0.0012855228508195 | 6 | Evaluation angular loss. N=248, baseline 0.2349479097, candidate 0.2362334325. |
| Weakest evaluation block, Brier loss | fail | -0.0010574247562751 | 6 | Four block gains 0.001567665, -0.0007539969, -0.0001235138, -0.001057425. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.08460144545, candidate 0.08461307115. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001567665, -0.0007539969, -0.0001235138, -0.001057425. Score -0.0010574247562751. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23344 and 23345. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23344

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23343](#phase-23343) · [Earlier phase 20344](../../question_series/browse/contacts_compression.md#phase-20344) (incomplete) · Follow [23346](#phase-23346)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.065905448717949 | 78 | Clue absent 4/78, present 15/128; direction +1. |
| Evaluation rate difference | fail | 0.023601254332398 | 83 | Clue absent 6/83, present 14/146; direction +1. |
| Matched evaluation difference | fail | 0.025920471281296 | 229 | Matched 229/229 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.011553061561314 | 83 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/78, present 15/128; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.011553061561314. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23346. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23345

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23343](#phase-23343) · [Earlier phase 20345](../../question_series/browse/contacts_sphere.md#phase-20345) (mixed) · Follow [23347](#phase-23347)

**Conclusion** · Failed — Calibration rate difference, Matched evaluation difference. Insufficient — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.052631578947368 | 6 | Clue absent 0/6, present 1/19; direction +1. |
| Evaluation rate difference | insufficient | — | 4 | Clue absent 0/4, present 3/15; direction +1. |
| Matched evaluation difference | fail | 0.083333333333333 | 15 | Matched 15/19 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 4 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Matched evaluation difference. Insufficient — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 0/6, present 1/19; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23347. |

Ordinary decision code 20. Equivalent UAD sphere point (0.44444444444444, 0.44444444444444, -0.77777777777778).

## Phase 23346

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23344](#phase-23344) · [Earlier phase 20346](../../question_series/browse/contacts_erasure.md#phase-20346) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00019384810647673 | 34 | Ordinary brier. N=229, baseline 0.07966508523, candidate 0.07985893333. |
| Ordinary midpoint, log loss | fail | -0.0011896936425548 | 34 | Ordinary log. N=229, baseline 0.29596954, candidate 0.2971592336. |
| Sphere midpoint, Brier loss | fail | -0.00019517384514973 | 34 | Sphere brier. N=229, baseline 0.07965802548, candidate 0.07985319933. |
| Sphere midpoint, log loss | fail | -0.0012017471304028 | 34 | Sphere log. N=229, baseline 0.2959283869, candidate 0.297130134. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=229, baseline 0.07966508523, candidate 0.07985893333. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=229, baseline 0.2959283869, candidate 0.297130134. Score -0.0012017471304028. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23347

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23345](#phase-23345) · [Earlier phase 20347](../../question_series/browse/contacts_overlap.md#phase-20347) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012562892461102 | 6 | Ordinary brier. N=19, baseline 0.141295919, candidate 0.1425522082. |
| Ordinary midpoint, log loss | fail | -0.010593653164218 | 6 | Ordinary log. N=19, baseline 0.4857556693, candidate 0.4963493225. |
| Sphere midpoint, Brier loss | fail | -0.0012059486584008 | 6 | Sphere brier. N=19, baseline 0.141346918, candidate 0.1425528666. |
| Sphere midpoint, log loss | fail | -0.010191581149413 | 6 | Sphere log. N=19, baseline 0.4861671439, candidate 0.4963587251. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=19, baseline 0.141295919, candidate 0.1425522082. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=19, baseline 0.4861671439, candidate 0.4963587251. Score -0.010191581149413. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23348

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20348](../../question_series/browse/contacts_enrichment.md#phase-20348) · [Earlier phase 20348](../../question_series/browse/contacts_enrichment.md#phase-20348) (mixed) · Follow [23349](#phase-23349) / [23350](#phase-23350)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 231 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.0062603218498489 | 5 | Evaluation. N=248, baseline 0.1587004624, candidate 0.1649607842. |
| Evaluation squared angular loss | fail | -0.0099984358520584 | 5 | Evaluation angular loss. N=248, baseline 0.4187334684, candidate 0.4287319043. |
| Weakest evaluation block, Brier loss | fail | -0.010084098735703 | 5 | Four block gains -0.004691573, -0.0100841, -0.005336291, -0.005423775. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.1587004624, candidate 0.1649607842. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004691573, -0.0100841, -0.005336291, -0.005423775. Score -0.010084098735703. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23349 and 23350. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23349

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23348](#phase-23348) · [Earlier phase 20349](../../question_series/browse/contacts_compression.md#phase-20349) (incomplete) · Follow [23351](#phase-23351)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10001233197682 | 53 | Clue absent 15/53, present 28/153; direction -1. |
| Evaluation rate difference | fail | -0.13293310463122 | 53 | Clue absent 5/53, present 40/176; direction -1. |
| Matched evaluation difference | fail | -0.1302616854066 | 229 | Matched 229/229 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.15180102915952 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 15/53, present 28/153; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.15180102915952. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23351. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23350

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23348](#phase-23348) · [Earlier phase 20350](../../question_series/browse/contacts_sphere.md#phase-20350) (four_pass) · Follow [23352](#phase-23352)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 5 | Clue absent 1/5, present 4/20; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 4/17; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/19 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/5, present 4/20; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23352. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 23351

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23349](#phase-23349) · [Earlier phase 20351](../../question_series/browse/contacts_erasure.md#phase-20351) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0024702887287595 | 16 | Ordinary brier. N=229, baseline 0.1609316973, candidate 0.1634019861. |
| Ordinary midpoint, log loss | fail | -0.0064816209838068 | 16 | Ordinary log. N=229, baseline 0.5042741044, candidate 0.5107557254. |
| Sphere midpoint, Brier loss | fail | -0.0023344513201993 | 16 | Sphere brier. N=229, baseline 0.1608671537, candidate 0.1632016051. |
| Sphere midpoint, log loss | fail | -0.0061580783927381 | 16 | Sphere log. N=229, baseline 0.504104357, candidate 0.5102624354. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=229, baseline 0.1609316973, candidate 0.1634019861. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=229, baseline 0.504104357, candidate 0.5102624354. Score -0.0061580783927381. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23352

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23350](#phase-23350) · [Earlier phase 20352](../../question_series/browse/contacts_overlap.md#phase-20352) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0039782463960511 | 5 | Ordinary brier. N=19, baseline 0.1670446655, candidate 0.1710229119. |
| Ordinary midpoint, log loss | fail | -0.011223818524165 | 5 | Ordinary log. N=19, baseline 0.5170858718, candidate 0.5283096903. |
| Sphere midpoint, Brier loss | fail | -0.0038763104010401 | 5 | Sphere brier. N=19, baseline 0.1670310805, candidate 0.1709073909. |
| Sphere midpoint, log loss | fail | -0.010971560627949 | 5 | Sphere log. N=19, baseline 0.5170476018, candidate 0.5280191624. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=19, baseline 0.1670446655, candidate 0.1710229119. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=19, baseline 0.5170476018, candidate 0.5280191624. Score -0.010971560627949. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23353

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20353](../../question_series/browse/contacts_enrichment.md#phase-20353) · [Earlier phase 20353](../../question_series/browse/contacts_enrichment.md#phase-20353) (four_pass) · Follow [23354](#phase-23354) / [23355](#phase-23355)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 231 cases, minimum required support 4. |
| Evaluation Brier loss | fail | -0.00070983267329909 | 6 | Evaluation. N=248, baseline 0.08397748377, candidate 0.08468731644. |
| Evaluation squared angular loss | fail | -0.0040427118199877 | 6 | Evaluation angular loss. N=248, baseline 0.2329395462, candidate 0.236982258. |
| Weakest evaluation block, Brier loss | fail | -0.0020548388081233 | 6 | Four block gains -0.002054839, 0.0001348333, -0.000540468, -7.086716e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=248, baseline 0.08397748377, candidate 0.08468731644. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.002054839, 0.0001348333, -0.000540468, -7.086716e-05. Score -0.0020548388081233. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23354 and 23355. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 23354

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23353](#phase-23353) · [Earlier phase 20354](../../question_series/browse/contacts_compression.md#phase-20354) (mixed) · Follow [23356](#phase-23356)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.056064073226545 | 19 | Clue absent 1/19, present 15/138; direction +1. |
| Evaluation rate difference | fail | -0.12191872085276 | 19 | Clue absent 4/19, present 14/158; direction +1. |
| Matched evaluation difference | fail | -0.027045769764216 | 147 | Matched 147/177 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.17455029980013 | 19 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/19, present 15/138; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.17455029980013. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23356. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23355

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23353](#phase-23353) · [Earlier phase 20355](../../question_series/browse/contacts_sphere.md#phase-20355) (four_pass) · Follow [23357](#phase-23357)

**Conclusion** · Failed — Calibration rate difference, Matched evaluation difference. Insufficient — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.058823529411765 | 6 | Clue absent 0/6, present 4/68; direction +1. |
| Evaluation rate difference | insufficient | — | 4 | Clue absent 0/4, present 5/67; direction +1. |
| Matched evaluation difference | fail | 0.061224489795918 | 52 | Matched 52/71 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 4 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Matched evaluation difference. Insufficient — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 0/6, present 4/68; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23357. |

Ordinary decision code 20. Equivalent UAD sphere point (0.44444444444444, 0.44444444444444, -0.77777777777778).

## Phase 23356

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23354](#phase-23354) · [Earlier phase 20356](../../question_series/browse/contacts_erasure.md#phase-20356) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00044729256191757 | 19 | Ordinary brier. N=177, baseline 0.09183015738, candidate 0.09138286482. |
| Ordinary midpoint, log loss | pass | 0.002522040450302 | 19 | Ordinary log. N=177, baseline 0.3314681687, candidate 0.3289461282. |
| Sphere midpoint, Brier loss | pass | 0.00046120218448351 | 19 | Sphere brier. N=177, baseline 0.09184352264, candidate 0.09138232046. |
| Sphere midpoint, log loss | pass | 0.0026076567778579 | 19 | Sphere log. N=177, baseline 0.3315510586, candidate 0.3289434018. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=177, baseline 0.09183015738, candidate 0.09138286482. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=177, baseline 0.3315510586, candidate 0.3289434018. Score 0.0026076567778579. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23357

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23355](#phase-23355) · [Earlier phase 20357](../../question_series/browse/contacts_overlap.md#phase-20357) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00026636256153517 | 6 | Ordinary brier. N=71, baseline 0.06554670959, candidate 0.06528034702. |
| Ordinary midpoint, log loss | pass | 0.0023933318427219 | 6 | Ordinary log. N=71, baseline 0.255418656, candidate 0.2530253242. |
| Sphere midpoint, Brier loss | pass | 0.00026856786494935 | 6 | Sphere brier. N=71, baseline 0.06554642956, candidate 0.06527786169. |
| Sphere midpoint, log loss | pass | 0.002422753602758 | 6 | Sphere log. N=71, baseline 0.2554165872, candidate 0.2529938335. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=71, baseline 0.06554670959, candidate 0.06528034702. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=71, baseline 0.2554165872, candidate 0.2529938335. Score 0.002422753602758. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23358

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20358](../../question_series/browse/contacts_enrichment.md#phase-20358) · [Earlier phase 20358](../../question_series/browse/contacts_enrichment.md#phase-20358) (mixed) · Follow [23359](#phase-23359) / [23360](#phase-23360)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0019606774431506 | 7 | Cross-fitted calibration. N=231, baseline 0.1724986402, candidate 0.1744593177. |
| Evaluation Brier loss | fail | -0.0088536417373619 | 11 | Evaluation. N=248, baseline 0.1590517875, candidate 0.1679054292. |
| Evaluation squared angular loss | fail | -0.013121662386303 | 11 | Evaluation angular loss. N=248, baseline 0.4196522852, candidate 0.4327739476. |
| Weakest evaluation block, Brier loss | fail | -0.012458599107358 | 11 | Four block gains -0.009073353, -0.0124586, -0.01007632, -0.004360737. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1724986402, candidate 0.1744593177. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.009073353, -0.0124586, -0.01007632, -0.004360737. Score -0.012458599107358. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23359 and 23360. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23359

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23358](#phase-23358) · [Earlier phase 20359](../../question_series/browse/contacts_compression.md#phase-20359) (mixed) · Follow [23361](#phase-23361)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.02495164410058 | 47 | Clue absent 11/47, present 23/110; direction -1. |
| Evaluation rate difference | fail | -0.11267839362761 | 46 | Clue absent 5/46, present 29/131; direction -1. |
| Matched evaluation difference | fail | -0.11195869933734 | 174 | Matched 174/177 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.1344175240624 | 46 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 11/47, present 23/110; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.1344175240624. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23361. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23360

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23358](#phase-23358) · [Earlier phase 20360](../../question_series/browse/contacts_sphere.md#phase-20360) (four_pass) · Follow [23362](#phase-23362)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31168831168831 | 11 | Clue absent 5/11, present 9/63; direction -1. |
| Evaluation rate difference | fail | -0.24193548387097 | 9 | Clue absent 0/9, present 15/62; direction -1. |
| Matched evaluation difference | fail | -0.28571428571429 | 57 | Matched 57/71 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.25806451612903 | 9 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 5/11, present 9/63; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.25806451612903. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23362. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23361

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23359](#phase-23359) · [Earlier phase 20361](../../question_series/browse/contacts_erasure.md#phase-20361) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00049803641116281 | 28 | Ordinary brier. N=177, baseline 0.1565387658, candidate 0.1560407294. |
| Ordinary midpoint, log loss | pass | 0.0014350985384711 | 28 | Ordinary log. N=177, baseline 0.4932173478, candidate 0.4917822492. |
| Sphere midpoint, Brier loss | pass | 0.00049375012413644 | 28 | Sphere brier. N=177, baseline 0.1565334446, candidate 0.1560396945. |
| Sphere midpoint, log loss | pass | 0.0014230747887078 | 28 | Sphere log. N=177, baseline 0.4932022866, candidate 0.4917792119. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=177, baseline 0.1565387658, candidate 0.1560407294. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=177, baseline 0.4932022866, candidate 0.4917792119. Score 0.0014230747887078. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23362

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23360](#phase-23360) · [Earlier phase 20362](../../question_series/browse/contacts_overlap.md#phase-20362) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.021142762326662 | 5 | Ordinary brier. N=71, baseline 0.1780205203, candidate 0.1991632826. |
| Ordinary midpoint, log loss | fail | -0.050987027462735 | 5 | Ordinary log. N=71, baseline 0.5472899526, candidate 0.59827698. |
| Sphere midpoint, Brier loss | fail | -0.021045624546446 | 5 | Sphere brier. N=71, baseline 0.1774810973, candidate 0.1985267219. |
| Sphere midpoint, log loss | fail | -0.051116467454052 | 5 | Sphere log. N=71, baseline 0.5461458859, candidate 0.5972623534. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=71, baseline 0.1780205203, candidate 0.1991632826. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=71, baseline 0.5461458859, candidate 0.5972623534. Score -0.051116467454052. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23363

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20363](../../question_series/browse/contacts_enrichment.md#phase-20363) · [Earlier phase 20363](../../question_series/browse/contacts_enrichment.md#phase-20363) (mixed) · Follow [23364](#phase-23364) / [23365](#phase-23365)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 231 cases, minimum required support 4. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 248 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 248 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains 4.356003e-05, unscored, unscored, -8.068733e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 231 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains 4.356003e-05, unscored, unscored, -8.068733e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23364 and 23365. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23364

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23363](#phase-23363) · [Earlier phase 20364](../../question_series/browse/contacts_compression.md#phase-20364) (mixed) · Follow [23366](#phase-23366)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.003613462729713 | 58 | Clue absent 5/58, present 15/167; direction +1. |
| Evaluation rate difference | fail | 0.041176470588235 | 51 | Clue absent 3/51, present 19/190; direction +1. |
| Matched evaluation difference | fail | 0.024897821772822 | 234 | Matched 234/241 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.02156862745098 | 51 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/58, present 15/167; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.02156862745098. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23366. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23365

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23363](#phase-23363) · [Earlier phase 20365](../../question_series/browse/contacts_sphere.md#phase-20365) (mixed) · Follow [23367](#phase-23367)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23367. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23366

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23364](#phase-23364) · [Earlier phase 20366](../../question_series/browse/contacts_erasure.md#phase-20366) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00010912280623621 | 40 | Ordinary brier. N=241, baseline 0.08295982971, candidate 0.0828507069. |
| Ordinary midpoint, log loss | pass | 0.00063769090274401 | 40 | Ordinary log. N=241, baseline 0.3055440962, candidate 0.3049064053. |
| Sphere midpoint, Brier loss | pass | 0.00010744625044166 | 40 | Sphere brier. N=241, baseline 0.08295979555, candidate 0.0828523493. |
| Sphere midpoint, log loss | pass | 0.00062838543999189 | 40 | Sphere log. N=241, baseline 0.3055438922, candidate 0.3049155068. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=241, baseline 0.08295982971, candidate 0.0828507069. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=241, baseline 0.3055438922, candidate 0.3049155068. Score 0.00062838543999189. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23367

Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23365](#phase-23365) · [Earlier phase 20367](../../question_series/browse/contacts_overlap.md#phase-20367) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 7 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 7 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 7 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 7 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 7 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 7 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23368

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20368](../../question_series/browse/contacts_enrichment.md#phase-20368) · [Earlier phase 20368](../../question_series/browse/contacts_enrichment.md#phase-20368) (mixed) · Follow [23369](#phase-23369) / [23370](#phase-23370)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 231 cases, minimum required support 4. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 248 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 248 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.004451414, unscored, unscored, -0.005415286. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 231 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.004451414, unscored, unscored, -0.005415286. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23369 and 23370. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23369

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23368](#phase-23368) · [Earlier phase 20369](../../question_series/browse/contacts_compression.md#phase-20369) (mixed) · Follow [23371](#phase-23371)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.096221350402643 | 58 | Clue absent 16/58, present 30/167; direction -1. |
| Evaluation rate difference | fail | -0.12827657378741 | 51 | Clue absent 5/51, present 43/190; direction -1. |
| Matched evaluation difference | fail | -0.16182255244755 | 234 | Matched 234/241 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14788441692466 | 51 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 16/58, present 30/167; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14788441692466. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23371. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23370

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23368](#phase-23368) · [Earlier phase 20370](../../question_series/browse/contacts_sphere.md#phase-20370) (mixed) · Follow [23372](#phase-23372)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23372. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23371

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23369](#phase-23369) · [Earlier phase 20371](../../question_series/browse/contacts_erasure.md#phase-20371) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0024699497246335 | 40 | Ordinary brier. N=241, baseline 0.1620262561, candidate 0.1595563064. |
| Ordinary midpoint, log loss | pass | 0.0072236278785382 | 40 | Ordinary log. N=241, baseline 0.5066424944, candidate 0.4994188665. |
| Sphere midpoint, Brier loss | pass | 0.0024185677570928 | 40 | Sphere brier. N=241, baseline 0.1619748653, candidate 0.1595562975. |
| Sphere midpoint, log loss | pass | 0.0070872215978627 | 40 | Sphere log. N=241, baseline 0.5065060612, candidate 0.4994188396. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=241, baseline 0.1620262561, candidate 0.1595563064. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=241, baseline 0.5065060612, candidate 0.4994188396. Score 0.0070872215978627. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23372

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23370](#phase-23370) · [Earlier phase 20372](../../question_series/browse/contacts_overlap.md#phase-20372) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 7 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 7 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 7 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 7 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 7 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 7 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).
