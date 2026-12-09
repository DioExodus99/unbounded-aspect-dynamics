# Salt-water partner contact · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23423

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20423](../../question_series/browse/contacts_enrichment.md#phase-20423) · [Earlier phase 20423](../../question_series/browse/contacts_enrichment.md#phase-20423) (four_fail) · Follow [23424](#phase-23424) / [23425](#phase-23425)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 6.1803719833206e-05 | 13 | Cross-fitted calibration. N=231, baseline 0.07964061747, candidate 0.07957881375. |
| Evaluation Brier loss | pass | 0.00039981823633552 | 21 | Evaluation. N=248, baseline 0.08409160326, candidate 0.08369178503. |
| Evaluation squared angular loss | fail | -0.00013299649960022 | 21 | Evaluation angular loss. N=248, baseline 0.2329080994, candidate 0.2330410959. |
| Weakest evaluation block, Brier loss | fail | -0.00067123019854602 | 21 | Four block gains 0.001898568, 0.0003388246, -0.0002924969, -0.0006712302. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07964061747, candidate 0.07957881375. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001898568, 0.0003388246, -0.0002924969, -0.0006712302. Score -0.00067123019854602. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23424 and 23425. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 23424

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23423](#phase-23423) · [Earlier phase 20424](../../question_series/browse/contacts_compression.md#phase-20424) (mixed) · Follow [23426](#phase-23426)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11538461538462 | 21 | Clue absent 0/21, present 6/52; direction +1. |
| Evaluation rate difference | fail | 0.083333333333333 | 18 | Clue absent 0/18, present 4/48; direction +1. |
| Matched evaluation difference | fail | 0.070512820512821 | 58 | Matched 58/66 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.027777777777778 | 18 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/21, present 6/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.027777777777778. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23426. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23425

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23423](#phase-23423) · [Earlier phase 20425](../../question_series/browse/contacts_sphere.md#phase-20425) (mixed) · Follow [23427](#phase-23427)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.041771094402673 | 63 | Clue absent 4/63, present 10/95; direction +1. |
| Evaluation rate difference | fail | 0.02808772604848 | 69 | Clue absent 6/69, present 13/113; direction +1. |
| Matched evaluation difference | fail | 0.027516544757924 | 182 | Matched 182/182 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.013594972425292 | 69 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/63, present 10/95; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.013594972425292. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23427. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23426

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23424](#phase-23424) · [Earlier phase 20426](../../question_series/browse/contacts_erasure.md#phase-20426) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00039476968813616 | 7 | Ordinary brier. N=66, baseline 0.05673806326, candidate 0.05713283295. |
| Ordinary midpoint, log loss | fail | -0.0029045970749088 | 7 | Ordinary log. N=66, baseline 0.2260982109, candidate 0.229002808. |
| Sphere midpoint, Brier loss | fail | -0.00043470439563591 | 7 | Sphere brier. N=66, baseline 0.0565734576, candidate 0.05700816199. |
| Sphere midpoint, log loss | fail | -0.0035042559760122 | 7 | Sphere log. N=66, baseline 0.2245457078, candidate 0.2280499637. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=66, baseline 0.05673806326, candidate 0.05713283295. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=66, baseline 0.2245457078, candidate 0.2280499637. Score -0.0035042559760122. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23427

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23425](#phase-23425) · [Earlier phase 20427](../../question_series/browse/contacts_overlap.md#phase-20427) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.2187871361946e-05 | 19 | Ordinary brier. N=182, baseline 0.09346129586, candidate 0.09339910799. |
| Ordinary midpoint, log loss | pass | 0.00031349115535073 | 19 | Ordinary log. N=182, baseline 0.3344347023, candidate 0.3341212111. |
| Sphere midpoint, Brier loss | pass | 5.8656288980982e-05 | 19 | Sphere brier. N=182, baseline 0.09346616976, candidate 0.09340751347. |
| Sphere midpoint, log loss | pass | 0.00029859915876113 | 19 | Sphere log. N=182, baseline 0.3344635243, candidate 0.3341649251. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=182, baseline 0.09346129586, candidate 0.09339910799. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=182, baseline 0.3344635243, candidate 0.3341649251. Score 0.00029859915876113. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23428

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20428](../../question_series/browse/contacts_enrichment.md#phase-20428) · [Earlier phase 20428](../../question_series/browse/contacts_enrichment.md#phase-20428) (mixed) · Follow [23429](#phase-23429) / [23430](#phase-23430)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0014567691801192 | 12 | Cross-fitted calibration. N=231, baseline 0.1646314808, candidate 0.16608825. |
| Evaluation Brier loss | fail | -0.0029774287234108 | 19 | Evaluation. N=248, baseline 0.1623467314, candidate 0.1653241601. |
| Evaluation squared angular loss | fail | -0.006474374233143 | 19 | Evaluation angular loss. N=248, baseline 0.4232722345, candidate 0.4297466087. |
| Weakest evaluation block, Brier loss | fail | -0.0044541155466906 | 19 | Four block gains -0.003240338, -0.003537193, -0.004454116, -0.0009330534. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1646314808, candidate 0.16608825. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003240338, -0.003537193, -0.004454116, -0.0009330534. Score -0.0044541155466906. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23429 and 23430. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23429

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23428](#phase-23428) · [Earlier phase 20429](../../question_series/browse/contacts_compression.md#phase-20429) (mixed) · Follow [23431](#phase-23431)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11229946524064 | 22 | Clue absent 4/22, present 15/51; direction +1. |
| Evaluation rate difference | fail | -0.082352941176471 | 15 | Clue absent 3/15, present 6/51; direction +1. |
| Matched evaluation difference | fail | -0.085128205128205 | 55 | Matched 55/66 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14901960784314 | 15 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 4/22, present 15/51; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14901960784314. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23431. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23430

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23428](#phase-23428) · [Earlier phase 20430](../../question_series/browse/contacts_sphere.md#phase-20430) (mixed) · Follow [23432](#phase-23432)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.03067020068156 | 19 | Clue absent 4/19, present 25/139; direction -1. |
| Evaluation rate difference | fail | -0.11566878980892 | 25 | Clue absent 3/25, present 37/157; direction -1. |
| Matched evaluation difference | fail | -0.12993103448276 | 162 | Matched 162/182 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.15566878980892 | 25 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/19, present 25/139; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.15566878980892. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23432. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23431

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23429](#phase-23429) · [Earlier phase 20431](../../question_series/browse/contacts_erasure.md#phase-20431) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 66 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 66 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 66 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 66 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 66 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 66 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23432

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23430](#phase-23430) · [Earlier phase 20432](../../question_series/browse/contacts_overlap.md#phase-20432) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00021019065571473 | 16 | Ordinary brier. N=182, baseline 0.1732075572, candidate 0.1734177479. |
| Ordinary midpoint, log loss | fail | -0.00062822686435027 | 16 | Ordinary log. N=182, baseline 0.5321361412, candidate 0.532764368. |
| Sphere midpoint, Brier loss | fail | -0.00019888486801245 | 16 | Sphere brier. N=182, baseline 0.1731995802, candidate 0.1733984651. |
| Sphere midpoint, log loss | fail | -0.00059780177361302 | 16 | Sphere log. N=182, baseline 0.5321117481, candidate 0.5327095499. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=182, baseline 0.1732075572, candidate 0.1734177479. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=182, baseline 0.5321117481, candidate 0.5327095499. Score -0.00059780177361302. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23433

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20433](../../question_series/browse/contacts_enrichment.md#phase-20433) · [Earlier phase 20433](../../question_series/browse/contacts_enrichment.md#phase-20433) (four_fail) · Follow [23434](#phase-23434) / [23435](#phase-23435)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00031627559296558 | 7 | Cross-fitted calibration. N=231, baseline 0.08075578469, candidate 0.08107206028. |
| Evaluation Brier loss | fail | -0.00032966637435204 | 11 | Evaluation. N=248, baseline 0.08402189006, candidate 0.08435155643. |
| Evaluation squared angular loss | fail | -0.003648548859731 | 11 | Evaluation angular loss. N=248, baseline 0.2330237375, candidate 0.2366722864. |
| Weakest evaluation block, Brier loss | fail | -0.0012448568710906 | 11 | Four block gains -0.001244857, 0.0009410174, -0.0006518801, -0.0001456121. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08075578469, candidate 0.08107206028. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001244857, 0.0009410174, -0.0006518801, -0.0001456121. Score -0.0012448568710906. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23434 and 23435. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23434

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23433](#phase-23433) · [Earlier phase 20434](../../question_series/browse/contacts_compression.md#phase-20434) (mixed) · Follow [23436](#phase-23436)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.089108910891089 | 11 | Clue absent 0/11, present 9/101; direction +1. |
| Evaluation rate difference | fail | -0.12929292929293 | 5 | Clue absent 1/5, present 7/99; direction +1. |
| Matched evaluation difference | fail | 0.079365079365079 | 66 | Matched 66/104 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.32929292929293 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/11, present 9/101; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.32929292929293. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23436. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23435

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23433](#phase-23433) · [Earlier phase 20435](../../question_series/browse/contacts_sphere.md#phase-20435) (mixed) · Follow [23437](#phase-23437)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.023809523809524 | 14 | Clue absent 1/14, present 10/105; direction +1. |
| Evaluation rate difference | fail | -0.071428571428571 | 18 | Clue absent 3/18, present 12/126; direction +1. |
| Matched evaluation difference | fail | -0.026080827067669 | 125 | Matched 125/144 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.12698412698413 | 18 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/14, present 10/105; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.12698412698413. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23437. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23436

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23434](#phase-23434) · [Earlier phase 20436](../../question_series/browse/contacts_erasure.md#phase-20436) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00035372282266065 | 11 | Ordinary brier. N=104, baseline 0.07144985796, candidate 0.07109613514. |
| Ordinary midpoint, log loss | pass | 0.0025175636421564 | 11 | Ordinary log. N=104, baseline 0.2742984527, candidate 0.2717808891. |
| Sphere midpoint, Brier loss | pass | 0.00037503911564185 | 11 | Sphere brier. N=104, baseline 0.07147091825, candidate 0.07109587913. |
| Sphere midpoint, log loss | pass | 0.0027045325235611 | 11 | Sphere log. N=104, baseline 0.2744837985, candidate 0.271779266. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=104, baseline 0.07144985796, candidate 0.07109613514. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=104, baseline 0.2744837985, candidate 0.271779266. Score 0.0027045325235611. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23437

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23435](#phase-23435) · [Earlier phase 20437](../../question_series/browse/contacts_overlap.md#phase-20437) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.9356191260252e-05 | 14 | Ordinary brier. N=144, baseline 0.09335301832, candidate 0.09338237452. |
| Ordinary midpoint, log loss | fail | -0.00018538505083016 | 14 | Ordinary log. N=144, baseline 0.3343484095, candidate 0.3345337945. |
| Sphere midpoint, Brier loss | fail | -3.0997459892199e-05 | 14 | Sphere brier. N=144, baseline 0.09335316522, candidate 0.09338416268. |
| Sphere midpoint, log loss | fail | -0.00019579338659304 | 14 | Sphere log. N=144, baseline 0.3343492405, candidate 0.3345450339. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=144, baseline 0.09335301832, candidate 0.09338237452. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=144, baseline 0.3343492405, candidate 0.3345450339. Score -0.00019579338659304. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23438

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20438](../../question_series/browse/contacts_enrichment.md#phase-20438) · [Earlier phase 20438](../../question_series/browse/contacts_enrichment.md#phase-20438) (four_fail) · Follow [23439](#phase-23439) / [23440](#phase-23440)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0023544712105627 | 13 | Cross-fitted calibration. N=231, baseline 0.1671968628, candidate 0.1695513341. |
| Evaluation Brier loss | fail | -0.0025604792222913 | 19 | Evaluation. N=248, baseline 0.1586585116, candidate 0.1612189908. |
| Evaluation squared angular loss | fail | -0.0058252301718885 | 19 | Evaluation angular loss. N=248, baseline 0.4192918155, candidate 0.4251170457. |
| Weakest evaluation block, Brier loss | fail | -0.0066489012541137 | 19 | Four block gains -0.003670322, -0.006648901, 0.0007309895, -0.0004304904. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1671968628, candidate 0.1695513341. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003670322, -0.006648901, 0.0007309895, -0.0004304904. Score -0.0066489012541137. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23439 and 23440. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23439

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23438](#phase-23438) · [Earlier phase 20439](../../question_series/browse/contacts_compression.md#phase-20439) (four_fail) · Follow [23441](#phase-23441)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.049494949494949 | 22 | Clue absent 5/22, present 16/90; direction -1. |
| Evaluation rate difference | fail | -0.16924842226047 | 21 | Clue absent 1/21, present 18/83; direction -1. |
| Matched evaluation difference | fail | -0.16527777777778 | 99 | Matched 99/104 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.21686746987952 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/22, present 16/90; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.21686746987952. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23441. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23440

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23438](#phase-23438) · [Earlier phase 20440](../../question_series/browse/contacts_sphere.md#phase-20440) (mixed) · Follow [23442](#phase-23442)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.082105263157895 | 19 | Clue absent 3/19, present 24/100; direction +1. |
| Evaluation rate difference | fail | -0.063157894736842 | 19 | Clue absent 5/19, present 25/125; direction +1. |
| Matched evaluation difference | fail | -0.095532950022114 | 126 | Matched 126/144 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.11578947368421 | 19 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/19, present 24/100; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.11578947368421. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23442. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23441

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23439](#phase-23439) · [Earlier phase 20441](../../question_series/browse/contacts_erasure.md#phase-20441) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0015130419386429 | 16 | Ordinary brier. N=104, baseline 0.1511071205, candidate 0.1495940785. |
| Ordinary midpoint, log loss | pass | 0.0047670754751148 | 16 | Ordinary log. N=104, baseline 0.4810443884, candidate 0.4762773129. |
| Sphere midpoint, Brier loss | pass | 0.0014960499184758 | 16 | Sphere brier. N=104, baseline 0.1510739754, candidate 0.1495779255. |
| Sphere midpoint, log loss | pass | 0.0047151667894624 | 16 | Sphere log. N=104, baseline 0.4809463585, candidate 0.4762311917. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=104, baseline 0.1511071205, candidate 0.1495940785. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=104, baseline 0.4809463585, candidate 0.4762311917. Score 0.0047151667894624. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23442

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23440](#phase-23440) · [Earlier phase 20442](../../question_series/browse/contacts_overlap.md#phase-20442) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00090754157732459 | 14 | Ordinary brier. N=144, baseline 0.1660827689, candidate 0.1651752273. |
| Ordinary midpoint, log loss | pass | 0.0026591376192223 | 14 | Ordinary log. N=144, baseline 0.5150659672, candidate 0.5124068296. |
| Sphere midpoint, Brier loss | pass | 0.00092461090194679 | 14 | Sphere brier. N=144, baseline 0.1660917661, candidate 0.1651671552. |
| Sphere midpoint, log loss | pass | 0.0027128978561666 | 14 | Sphere log. N=144, baseline 0.5150945791, candidate 0.5123816812. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=144, baseline 0.1660827689, candidate 0.1651752273. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=144, baseline 0.5150945791, candidate 0.5123816812. Score 0.0027128978561666. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23443

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20443](../../question_series/browse/contacts_enrichment.md#phase-20443) · [Earlier phase 20443](../../question_series/browse/contacts_enrichment.md#phase-20443) (four_pass) · Follow [23444](#phase-23444) / [23445](#phase-23445)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00016969842836947 | 10 | Cross-fitted calibration. N=231, baseline 0.07993927708, candidate 0.08010897551. |
| Evaluation Brier loss | pass | 0.00039774019818412 | 16 | Evaluation. N=248, baseline 0.08405186768, candidate 0.08365412749. |
| Evaluation squared angular loss | fail | -0.00017609469338936 | 16 | Evaluation angular loss. N=248, baseline 0.2327741299, candidate 0.2329502246. |
| Weakest evaluation block, Brier loss | fail | -0.0010122331312672 | 16 | Four block gains 0.002519892, -0.0003781434, 1.897367e-05, -0.001012233. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07993927708, candidate 0.08010897551. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002519892, -0.0003781434, 1.897367e-05, -0.001012233. Score -0.0010122331312672. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23444 and 23445. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 23444

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23443](#phase-23443) · [Earlier phase 20444](../../question_series/browse/contacts_compression.md#phase-20444) (incomplete) · Follow [23446](#phase-23446)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.052287581699346 | 68 | Clue absent 4/68, present 12/108; direction +1. |
| Evaluation rate difference | fail | 0.020843091334895 | 70 | Clue absent 6/70, present 13/122; direction +1. |
| Matched evaluation difference | fail | 0.025901946985691 | 186 | Matched 186/192 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0065573770491803 | 70 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/68, present 12/108; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0065573770491803. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23446. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23445

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23443](#phase-23443) · [Earlier phase 20445](../../question_series/browse/contacts_sphere.md#phase-20445) (four_pass) · Follow [23447](#phase-23447)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1025641025641 | 16 | Clue absent 0/16, present 4/39; direction +1. |
| Evaluation rate difference | pass | 0.1025641025641 | 17 | Clue absent 0/17, present 4/39; direction +1. |
| Matched evaluation difference | fail | 0.083422459893048 | 54 | Matched 54/56 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.043740573152338 | 17 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/16, present 4/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.043740573152338. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23447. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 23446

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23444](#phase-23444) · [Earlier phase 20446](../../question_series/browse/contacts_erasure.md#phase-20446) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00014402091177587 | 39 | Ordinary brier. N=192, baseline 0.08908464254, candidate 0.08922866345. |
| Ordinary midpoint, log loss | fail | -0.00081467397894192 | 39 | Ordinary log. N=192, baseline 0.3223389521, candidate 0.3231536261. |
| Sphere midpoint, Brier loss | fail | -0.00013980470416292 | 39 | Sphere brier. N=192, baseline 0.08908831427, candidate 0.08922811897. |
| Sphere midpoint, log loss | fail | -0.00078778229346249 | 39 | Sphere log. N=192, baseline 0.3223629238, candidate 0.3231507061. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=192, baseline 0.08908464254, candidate 0.08922866345. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=192, baseline 0.3223629238, candidate 0.3231507061. Score -0.00078778229346249. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23447

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23445](#phase-23445) · [Earlier phase 20447](../../question_series/browse/contacts_overlap.md#phase-20447) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 56 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 56 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 56 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 56 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 56 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [decreasing distance to the named partner]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 56 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23448

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20448](../../question_series/browse/contacts_enrichment.md#phase-20448) · [Earlier phase 20448](../../question_series/browse/contacts_enrichment.md#phase-20448) (four_fail) · Follow [23449](#phase-23449) / [23450](#phase-23450)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00079754623842371 | 12 | Cross-fitted calibration. N=231, baseline 0.1682683741, candidate 0.1674708279. |
| Evaluation Brier loss | fail | -0.0085979160297278 | 19 | Evaluation. N=248, baseline 0.1586203723, candidate 0.1672182884. |
| Evaluation squared angular loss | fail | -0.012905169280646 | 19 | Evaluation angular loss. N=248, baseline 0.4184699673, candidate 0.4313751366. |
| Weakest evaluation block, Brier loss | fail | -0.010401668467834 | 19 | Four block gains -0.00745273, -0.01040167, -0.008986755, -0.007969594. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1682683741, candidate 0.1674708279. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00745273, -0.01040167, -0.008986755, -0.007969594. Score -0.010401668467834. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23449 and 23450. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23449

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23448](#phase-23448) · [Earlier phase 20449](../../question_series/browse/contacts_compression.md#phase-20449) (incomplete) · Follow [23451](#phase-23451)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13250982594048 | 39 | Clue absent 12/39, present 24/137; direction -1. |
| Evaluation rate difference | fail | -0.23125 | 32 | Clue absent 0/32, present 37/160; direction -1. |
| Matched evaluation difference | fail | -0.24615147783251 | 182 | Matched 182/192 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.2375 | 32 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 12/39, present 24/137; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.2375. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23451. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23450

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23448](#phase-23448) · [Earlier phase 20450](../../question_series/browse/contacts_sphere.md#phase-20450) (mixed) · Follow [23452](#phase-23452)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.011695906432749 | 19 | Clue absent 4/19, present 8/36; direction +1. |
| Evaluation rate difference | fail | -0.005270092226614 | 23 | Clue absent 5/23, present 7/33; direction +1. |
| Matched evaluation difference | fail | 0.092255892255892 | 46 | Matched 46/56 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.048748353096179 | 23 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/19, present 8/36; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.048748353096179. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23452. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23451

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23449](#phase-23449) · [Earlier phase 20451](../../question_series/browse/contacts_erasure.md#phase-20451) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021499340111251 | 15 | Ordinary brier. N=192, baseline 0.1606475319, candidate 0.1627974659. |
| Ordinary midpoint, log loss | fail | -0.0053944507054208 | 15 | Ordinary log. N=192, baseline 0.5046615515, candidate 0.5100560022. |
| Sphere midpoint, Brier loss | fail | -0.0020014613419322 | 15 | Sphere brier. N=192, baseline 0.1605061863, candidate 0.1625076477. |
| Sphere midpoint, log loss | fail | -0.0050677205853278 | 15 | Sphere log. N=192, baseline 0.5043011161, candidate 0.5093688367. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=192, baseline 0.1606475319, candidate 0.1627974659. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=192, baseline 0.5043011161, candidate 0.5093688367. Score -0.0050677205853278. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23452

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23450](#phase-23450) · [Earlier phase 20452](../../question_series/browse/contacts_overlap.md#phase-20452) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -1.1129841995083e-05 | 10 | Ordinary brier. N=56, baseline 0.1685005098, candidate 0.1685116396. |
| Ordinary midpoint, log loss | fail | -3.1980485777461e-05 | 10 | Ordinary log. N=56, baseline 0.5199652974, candidate 0.5199972779. |
| Sphere midpoint, Brier loss | fail | -1.1113086415798e-05 | 10 | Sphere brier. N=56, baseline 0.1685003662, candidate 0.1685114793. |
| Sphere midpoint, log loss | fail | -3.1932069283203e-05 | 10 | Sphere log. N=56, baseline 0.5199648875, candidate 0.5199968196. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=56, baseline 0.1685005098, candidate 0.1685116396. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=56, baseline 0.5199648875, candidate 0.5199968196. Score -3.1932069283203e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23453

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20453](../../question_series/browse/contacts_enrichment.md#phase-20453) · [Earlier phase 20453](../../question_series/browse/contacts_enrichment.md#phase-20453) (four_pass) · Follow [23454](#phase-23454) / [23455](#phase-23455)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00037107148199399 | 9 | Cross-fitted calibration. N=231, baseline 0.0805724584, candidate 0.08094352989. |
| Evaluation Brier loss | pass | 0.00042576726748285 | 16 | Evaluation. N=248, baseline 0.08378836271, candidate 0.08336259544. |
| Evaluation squared angular loss | pass | 3.3790887541907e-05 | 16 | Evaluation angular loss. N=248, baseline 0.23210104, candidate 0.2320672491. |
| Weakest evaluation block, Brier loss | fail | -0.0010604818100882 | 16 | Four block gains -0.001060482, 0.001177088, -0.0005391834, 0.002266052. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.0805724584, candidate 0.08094352989. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001060482, 0.001177088, -0.0005391834, 0.002266052. Score -0.0010604818100882. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23454 and 23455. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23454

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23453](#phase-23453) · [Earlier phase 20454](../../question_series/browse/contacts_compression.md#phase-20454) (mixed) · Follow [23456](#phase-23456)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.018214285714286 | 25 | Clue absent 2/25, present 11/112; direction +1. |
| Evaluation rate difference | fail | -0.0042735042735043 | 26 | Clue absent 3/26, present 14/126; direction +1. |
| Matched evaluation difference | fail | 0.065451145395044 | 134 | Matched 134/152 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.042735042735043 | 26 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 2/25, present 11/112; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.042735042735043. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23456. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23455

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23453](#phase-23453) · [Earlier phase 20455](../../question_series/browse/contacts_sphere.md#phase-20455) (mixed) · Follow [23457](#phase-23457)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.060897435897436 | 16 | Clue absent 2/16, present 5/78; direction -1. |
| Evaluation rate difference | fail | 0.094076655052265 | 14 | Clue absent 2/14, present 4/82; direction -1. |
| Matched evaluation difference | fail | 0.094430992736077 | 91 | Matched 91/96 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022648083623693 | 14 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 2/16, present 5/78; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022648083623693. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23457. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23456

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23454](#phase-23454) · [Earlier phase 20456](../../question_series/browse/contacts_erasure.md#phase-20456) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00040338145217733 | 19 | Ordinary brier. N=152, baseline 0.09949483117, candidate 0.09989821262. |
| Ordinary midpoint, log loss | fail | -0.0023956419699804 | 19 | Ordinary log. N=152, baseline 0.3512215992, candidate 0.3536172411. |
| Sphere midpoint, Brier loss | fail | -0.00041402973322774 | 19 | Sphere brier. N=152, baseline 0.09949500382, candidate 0.09990903355. |
| Sphere midpoint, log loss | fail | -0.002463526791566 | 19 | Sphere log. N=152, baseline 0.3512225615, candidate 0.3536860883. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=152, baseline 0.09949483117, candidate 0.09989821262. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=152, baseline 0.3512225615, candidate 0.3536860883. Score -0.002463526791566. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23457

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23455](#phase-23455) · [Earlier phase 20457](../../question_series/browse/contacts_overlap.md#phase-20457) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00072962023195265 | 6 | Ordinary brier. N=96, baseline 0.05817683186, candidate 0.05890645209. |
| Ordinary midpoint, log loss | fail | -0.0046063288671819 | 6 | Ordinary log. N=96, baseline 0.2314554788, candidate 0.2360618077. |
| Sphere midpoint, Brier loss | fail | -0.0007108295119791 | 6 | Sphere brier. N=96, baseline 0.05819469714, candidate 0.05890552665. |
| Sphere midpoint, log loss | fail | -0.0045166166167989 | 6 | Sphere log. N=96, baseline 0.2315388404, candidate 0.2360554571. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=96, baseline 0.05817683186, candidate 0.05890645209. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=96, baseline 0.2315388404, candidate 0.2360554571. Score -0.0045166166167989. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23458

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20458](../../question_series/browse/contacts_enrichment.md#phase-20458) · [Earlier phase 20458](../../question_series/browse/contacts_enrichment.md#phase-20458) (mixed) · Follow [23459](#phase-23459) / [23460](#phase-23460)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0013068403457946 | 14 | Cross-fitted calibration. N=231, baseline 0.1761204922, candidate 0.1774273325. |
| Evaluation Brier loss | fail | -0.0067229828686319 | 21 | Evaluation. N=248, baseline 0.1591009898, candidate 0.1658239727. |
| Evaluation squared angular loss | fail | -0.011436966008606 | 21 | Evaluation angular loss. N=248, baseline 0.4195929818, candidate 0.4310299478. |
| Weakest evaluation block, Brier loss | fail | -0.015729931665416 | 21 | Four block gains -0.005809034, -0.01572993, -0.004134736, -0.001927476. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1761204922, candidate 0.1774273325. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.005809034, -0.01572993, -0.004134736, -0.001927476. Score -0.015729931665416. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23459 and 23460. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23459

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23458](#phase-23458) · [Earlier phase 20459](../../question_series/browse/contacts_compression.md#phase-20459) (mixed) · Follow [23461](#phase-23461)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.033243243243243 | 37 | Clue absent 9/37, present 21/100; direction -1. |
| Evaluation rate difference | fail | -0.15862436683551 | 31 | Clue absent 2/31, present 27/121; direction -1. |
| Matched evaluation difference | fail | -0.15810291858679 | 149 | Matched 149/152 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.19088243135164 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 9/37, present 21/100; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.19088243135164. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23461. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23460

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23458](#phase-23458) · [Earlier phase 20460](../../question_series/browse/contacts_sphere.md#phase-20460) (four_pass) · Follow [23462](#phase-23462)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18264840182648 | 21 | Clue absent 7/21, present 11/73; direction -1. |
| Evaluation rate difference | fail | -0.11111111111111 | 24 | Clue absent 3/24, present 17/72; direction -1. |
| Matched evaluation difference | fail | -0.085516178736518 | 91 | Matched 91/96 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.15277777777778 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 7/21, present 11/73; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.15277777777778. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23462. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23461

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23459](#phase-23459) · [Earlier phase 20461](../../question_series/browse/contacts_erasure.md#phase-20461) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00096629069613019 | 19 | Ordinary brier. N=152, baseline 0.1562973607, candidate 0.15533107. |
| Ordinary midpoint, log loss | pass | 0.002774132601629 | 19 | Ordinary log. N=152, baseline 0.492938843, candidate 0.4901647104. |
| Sphere midpoint, Brier loss | pass | 0.00096050190278685 | 19 | Sphere brier. N=152, baseline 0.1562867273, candidate 0.1553262254. |
| Sphere midpoint, log loss | pass | 0.0027595573099248 | 19 | Sphere log. N=152, baseline 0.4929093287, candidate 0.4901497714. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=152, baseline 0.1562973607, candidate 0.15533107. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=152, baseline 0.4929093287, candidate 0.4901497714. Score 0.0027595573099248. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23462

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23460](#phase-23460) · [Earlier phase 20462](../../question_series/browse/contacts_overlap.md#phase-20462) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.011527427504891 | 7 | Ordinary brier. N=96, baseline 0.1705097507, candidate 0.1820371782. |
| Ordinary midpoint, log loss | fail | -0.030500982770686 | 7 | Ordinary log. N=96, baseline 0.5282025565, candidate 0.5587035393. |
| Sphere midpoint, Brier loss | fail | -0.010842190973607 | 7 | Sphere brier. N=96, baseline 0.1703201518, candidate 0.1811623427. |
| Sphere midpoint, log loss | fail | -0.029118257045563 | 7 | Sphere log. N=96, baseline 0.5277535995, candidate 0.5568718565. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=96, baseline 0.1705097507, candidate 0.1820371782. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=96, baseline 0.5277535995, candidate 0.5568718565. Score -0.029118257045563. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23463

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20463](../../question_series/browse/contacts_enrichment.md#phase-20463) · [Earlier phase 20463](../../question_series/browse/contacts_enrichment.md#phase-20463) (four_fail) · Follow [23464](#phase-23464) / [23465](#phase-23465)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00054319663857473 | 12 | Cross-fitted calibration. N=231, baseline 0.07897293139, candidate 0.07951612803. |
| Evaluation Brier loss | fail | -0.00020720169957059 | 20 | Evaluation. N=248, baseline 0.08453105452, candidate 0.08473825622. |
| Evaluation squared angular loss | fail | -0.0021808332749823 | 20 | Evaluation angular loss. N=248, baseline 0.2342926862, candidate 0.2364735194. |
| Weakest evaluation block, Brier loss | fail | -0.0011941745574627 | 20 | Four block gains -0.0009381914, 0.001103365, -0.001194175, 0.0002921184. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07897293139, candidate 0.07951612803. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0009381914, 0.001103365, -0.001194175, 0.0002921184. Score -0.0011941745574627. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23464 and 23465. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23464

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23463](#phase-23463) · [Earlier phase 20464](../../question_series/browse/contacts_compression.md#phase-20464) (incomplete) · Follow [23466](#phase-23466)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.064935064935065 | 20 | Clue absent 0/20, present 5/77; direction +1. |
| Evaluation rate difference | fail | 0.029784065524944 | 17 | Clue absent 1/17, present 7/79; direction +1. |
| Matched evaluation difference | fail | 0.040353089533417 | 80 | Matched 80/96 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.029039463886821 | 17 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/20, present 5/77; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.029039463886821. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23466. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23465

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23463](#phase-23463) · [Earlier phase 20465](../../question_series/browse/contacts_sphere.md#phase-20465) (mixed) · Follow [23467](#phase-23467)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.027412280701754 | 38 | Clue absent 5/38, present 10/96; direction -1. |
| Evaluation rate difference | fail | -0.026315789473684 | 38 | Clue absent 3/38, present 12/114; direction -1. |
| Matched evaluation difference | fail | -0.010516365355075 | 148 | Matched 148/152 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.052631578947368 | 38 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/38, present 10/96; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.052631578947368. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23467. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23466

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23464](#phase-23464) · [Earlier phase 20466](../../question_series/browse/contacts_erasure.md#phase-20466) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.9804681773927e-05 | 10 | Ordinary brier. N=96, baseline 0.07684891259, candidate 0.07682910791. |
| Ordinary midpoint, log loss | pass | 0.00046963614465595 | 10 | Ordinary log. N=96, baseline 0.2906150689, candidate 0.2901454328. |
| Sphere midpoint, Brier loss | pass | 3.854698182329e-05 | 10 | Sphere brier. N=96, baseline 0.07686831559, candidate 0.07682976861. |
| Sphere midpoint, log loss | pass | 0.00068573011272255 | 10 | Sphere log. N=96, baseline 0.2908342932, candidate 0.2901485631. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=96, baseline 0.07684891259, candidate 0.07682910791. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=96, baseline 0.2908342932, candidate 0.2901485631. Score 0.00068573011272255. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23467

Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23465](#phase-23465) · [Earlier phase 20467](../../question_series/browse/contacts_overlap.md#phase-20467) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00014469978814477 | 23 | Ordinary brier. N=152, baseline 0.08944484022, candidate 0.08958954. |
| Ordinary midpoint, log loss | fail | -0.0006717447123365 | 23 | Ordinary log. N=152, baseline 0.3246259541, candidate 0.3252976988. |
| Sphere midpoint, Brier loss | fail | -0.00014087676541363 | 23 | Sphere brier. N=152, baseline 0.08943762727, candidate 0.08957850403. |
| Sphere midpoint, log loss | fail | -0.00065544942396101 | 23 | Sphere log. N=152, baseline 0.3245934834, candidate 0.3252489328. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=152, baseline 0.08944484022, candidate 0.08958954. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=152, baseline 0.3245934834, candidate 0.3252489328. Score -0.00065544942396101. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23468

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20468](../../question_series/browse/contacts_enrichment.md#phase-20468) · [Earlier phase 20468](../../question_series/browse/contacts_enrichment.md#phase-20468) (mixed) · Follow [23469](#phase-23469) / [23470](#phase-23470)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00041340429719688 | 11 | Cross-fitted calibration. N=231, baseline 0.169631661, candidate 0.1692182567. |
| Evaluation Brier loss | fail | -0.0026005540965152 | 18 | Evaluation. N=248, baseline 0.1593742504, candidate 0.1619748045. |
| Evaluation squared angular loss | fail | -0.0045138810268086 | 18 | Evaluation angular loss. N=248, baseline 0.4202467973, candidate 0.4247606783. |
| Weakest evaluation block, Brier loss | fail | -0.0044185597506836 | 18 | Four block gains -0.000209428, -0.003874632, -0.00441856, -0.002659265. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.169631661, candidate 0.1692182567. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.000209428, -0.003874632, -0.00441856, -0.002659265. Score -0.0044185597506836. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23469 and 23470. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23469

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23468](#phase-23468) · [Earlier phase 20469](../../question_series/browse/contacts_compression.md#phase-20469) (mixed) · Follow [23471](#phase-23471)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11322081575246 | 18 | Clue absent 5/18, present 13/79; direction -1. |
| Evaluation rate difference | fail | -0.1 | 16 | Clue absent 2/16, present 18/80; direction -1. |
| Matched evaluation difference | fail | -0.089617486338798 | 81 | Matched 81/96 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.1625 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 5/18, present 13/79; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.1625. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23471. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23470

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23468](#phase-23468) · [Earlier phase 20470](../../question_series/browse/contacts_sphere.md#phase-20470) (four_pass) · Follow [23472](#phase-23472)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11280846063455 | 23 | Clue absent 3/23, present 27/111; direction +1. |
| Evaluation rate difference | fail | 0.028645833333333 | 24 | Clue absent 4/24, present 25/128; direction +1. |
| Matched evaluation difference | fail | -0.0049145299145299 | 142 | Matched 142/152 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.013020833333333 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 3/23, present 27/111; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.013020833333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23472. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23471

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23469](#phase-23469) · [Earlier phase 20471](../../question_series/browse/contacts_erasure.md#phase-20471) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 96 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 96 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 96 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 96 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 96 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 96 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23472

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23470](#phase-23470) · [Earlier phase 20472](../../question_series/browse/contacts_overlap.md#phase-20472) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013677549047896 | 11 | Ordinary brier. N=152, baseline 0.1557137246, candidate 0.1570814795. |
| Ordinary midpoint, log loss | fail | -0.0038823388731818 | 11 | Ordinary log. N=152, baseline 0.4911855965, candidate 0.4950679354. |
| Sphere midpoint, Brier loss | fail | -0.0013709775578962 | 11 | Sphere brier. N=152, baseline 0.1556991247, candidate 0.1570701023. |
| Sphere midpoint, log loss | fail | -0.0039145592208509 | 11 | Sphere log. N=152, baseline 0.4911397808, candidate 0.4950543401. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=152, baseline 0.1557137246, candidate 0.1570814795. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [decreasing distance to the named partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=152, baseline 0.4911397808, candidate 0.4950543401. Score -0.0039145592208509. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
