# Salt-water partner contact · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23173

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20173](../../question_series/browse/contacts_enrichment.md#phase-20173) · [Earlier phase 20173](../../question_series/browse/contacts_enrichment.md#phase-20173) (four_fail) · Follow [23174](#phase-23174) / [23175](#phase-23175)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00040766957515181 | 5 | Cross-fitted calibration. N=231, baseline 0.07991439223, candidate 0.08032206181. |
| Evaluation Brier loss | fail | -0.0011017614804025 | 9 | Evaluation. N=248, baseline 0.08413119464, candidate 0.08523295612. |
| Evaluation squared angular loss | fail | -0.0054005951320931 | 9 | Evaluation angular loss. N=248, baseline 0.232857032, candidate 0.2382576271. |
| Weakest evaluation block, Brier loss | fail | -0.0026719698798747 | 9 | Four block gains -0.00267197, -0.0009850738, -0.0005686159, 0.000135491. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07991439223, candidate 0.08032206181. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00267197, -0.0009850738, -0.0005686159, 0.000135491. Score -0.0026719698798747. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23174 and 23175. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23174

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23173](#phase-23173) · [Earlier phase 20174](../../question_series/browse/contacts_compression.md#phase-20174) (mixed) · Follow [23176](#phase-23176)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.025091240875912 | 16 | Clue absent 1/16, present 12/137; direction +1. |
| Evaluation rate difference | fail | 0.025438596491228 | 15 | Clue absent 1/15, present 14/152; direction +1. |
| Matched evaluation difference | fail | 0.037532254281023 | 151 | Matched 151/167 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.041228070175439 | 15 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/16, present 12/137; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.041228070175439. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23176. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23175

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23173](#phase-23173) · [Earlier phase 20175](../../question_series/browse/contacts_sphere.md#phase-20175) (mixed) · Follow [23177](#phase-23177)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10144927536232 | 9 | Clue absent 0/9, present 7/69; direction +1. |
| Evaluation rate difference | fail | -0.30650684931507 | 8 | Clue absent 3/8, present 5/73; direction +1. |
| Matched evaluation difference | fail | -0.45588235294118 | 47 | Matched 47/81 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.43150684931507 | 8 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/9, present 7/69; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.43150684931507. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23177. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23176

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23174](#phase-23174) · [Earlier phase 20176](../../question_series/browse/contacts_erasure.md#phase-20176) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00057563243448042 | 16 | Ordinary brier. N=167, baseline 0.08174854647, candidate 0.08117291404. |
| Ordinary midpoint, log loss | pass | 0.0036725742426973 | 16 | Ordinary log. N=167, baseline 0.3020964769, candidate 0.2984239026. |
| Sphere midpoint, Brier loss | pass | 0.00058229851670868 | 16 | Sphere brier. N=167, baseline 0.08174857495, candidate 0.08116627643. |
| Sphere midpoint, log loss | pass | 0.0037326239942544 | 16 | Sphere log. N=167, baseline 0.3020966522, candidate 0.2983640282. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=167, baseline 0.08174854647, candidate 0.08117291404. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=167, baseline 0.3020966522, candidate 0.2983640282. Score 0.0037326239942544. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23177

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23175](#phase-23175) · [Earlier phase 20177](../../question_series/browse/contacts_overlap.md#phase-20177) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 81 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 81 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 81 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 81 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 81 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 81 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23178

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20178](../../question_series/browse/contacts_enrichment.md#phase-20178) · [Earlier phase 20178](../../question_series/browse/contacts_enrichment.md#phase-20178) (mixed) · Follow [23179](#phase-23179) / [23180](#phase-23180)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0015660649825641 | 5 | Cross-fitted calibration. N=231, baseline 0.1643680149, candidate 0.1659340799. |
| Evaluation Brier loss | fail | -0.00011459138822398 | 9 | Evaluation. N=248, baseline 0.1647042694, candidate 0.1648188608. |
| Evaluation squared angular loss | fail | -0.00089543594879671 | 9 | Evaluation angular loss. N=248, baseline 0.4288536233, candidate 0.4297490593. |
| Weakest evaluation block, Brier loss | fail | -0.00034446623888881 | 9 | Four block gains -0.0003444662, -8.212026e-05, 0.0001025735, -6.454286e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1643680149, candidate 0.1659340799. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0003444662, -8.212026e-05, 0.0001025735, -6.454286e-05. Score -0.00034446623888881. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23179 and 23180. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23179

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23178](#phase-23178) · [Earlier phase 20179](../../question_series/browse/contacts_compression.md#phase-20179) (incomplete) · Follow [23181](#phase-23181)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0050182481751825 | 16 | Clue absent 3/16, present 25/137; direction -1. |
| Evaluation rate difference | fail | 0.023245614035088 | 15 | Clue absent 4/15, present 37/152; direction -1. |
| Matched evaluation difference | fail | 0.025615763546798 | 151 | Matched 151/167 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.043421052631579 | 15 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/16, present 25/137; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.043421052631579. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23181. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23180

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23178](#phase-23178) · [Earlier phase 20180](../../question_series/browse/contacts_sphere.md#phase-20180) (mixed) · Follow [23182](#phase-23182)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.038647342995169 | 9 | Clue absent 2/9, present 18/69; direction +1. |
| Evaluation rate difference | pass | 0.10958904109589 | 8 | Clue absent 0/8, present 8/73; direction +1. |
| Matched evaluation difference | pass | 0.18697478991597 | 47 | Matched 47/81 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.01541095890411 | 8 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 2/9, present 18/69; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.01541095890411. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23182. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23181

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23179](#phase-23179) · [Earlier phase 20181](../../question_series/browse/contacts_erasure.md#phase-20181) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00065110984619735 | 16 | Ordinary brier. N=167, baseline 0.1887599684, candidate 0.1894110783. |
| Ordinary midpoint, log loss | fail | -0.002358603233939 | 16 | Ordinary log. N=167, baseline 0.5681756465, candidate 0.5705342498. |
| Sphere midpoint, Brier loss | fail | -0.00068297678558363 | 16 | Sphere brier. N=167, baseline 0.1887613144, candidate 0.1894442912. |
| Sphere midpoint, log loss | fail | -0.0024702372516563 | 16 | Sphere log. N=167, baseline 0.5681799271, candidate 0.5706501644. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=167, baseline 0.1887599684, candidate 0.1894110783. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=167, baseline 0.5681799271, candidate 0.5706501644. Score -0.0024702372516563. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23182

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23180](#phase-23180) · [Earlier phase 20182](../../question_series/browse/contacts_overlap.md#phase-20182) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00056357469341488 | 9 | Ordinary brier. N=81, baseline 0.1152558757, candidate 0.1158194504. |
| Ordinary midpoint, log loss | fail | -0.0014351148387774 | 9 | Ordinary log. N=81, baseline 0.4050485841, candidate 0.406483699. |
| Sphere midpoint, Brier loss | fail | -0.00055774586107328 | 9 | Sphere brier. N=81, baseline 0.1152541726, candidate 0.1158119184. |
| Sphere midpoint, log loss | fail | -0.0014197813483475 | 9 | Sphere log. N=81, baseline 0.4050441444, candidate 0.4064639258. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=81, baseline 0.1152558757, candidate 0.1158194504. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=81, baseline 0.4050441444, candidate 0.4064639258. Score -0.0014197813483475. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23183

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20183](../../question_series/browse/contacts_enrichment.md#phase-20183) · [Earlier phase 20183](../../question_series/browse/contacts_enrichment.md#phase-20183) (four_fail) · Follow [23184](#phase-23184) / [23185](#phase-23185)

**Conclusion** · Failed — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00026817864551802 | 17 | Cross-fitted calibration. N=231, baseline 0.081105637, candidate 0.08137381564. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 248 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 248 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.002368623, unscored, unscored, 0.0001855942. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.081105637, candidate 0.08137381564. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.002368623, unscored, unscored, 0.0001855942. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23184 and 23185. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 23184

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23183](#phase-23183) · [Earlier phase 20184](../../question_series/browse/contacts_compression.md#phase-20184) (incomplete) · Follow [23186](#phase-23186)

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
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23186. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23185

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23183](#phase-23183) · [Earlier phase 20185](../../question_series/browse/contacts_sphere.md#phase-20185) (mixed) · Follow [23187](#phase-23187)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.054972067039106 | 25 | Clue absent 1/25, present 17/179; direction +1. |
| Evaluation rate difference | fail | -0.065587044534413 | 19 | Clue absent 3/19, present 18/195; direction +1. |
| Matched evaluation difference | fail | -0.013000602153934 | 177 | Matched 177/214 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.11821862348178 | 19 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/25, present 17/179; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.11821862348178. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23187. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23186

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23184](#phase-23184) · [Earlier phase 20186](../../question_series/browse/contacts_erasure.md#phase-20186) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 34 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 34 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 34 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 34 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 34 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 34 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23187

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23185](#phase-23185) · [Earlier phase 20187](../../question_series/browse/contacts_overlap.md#phase-20187) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0006282695720361 | 25 | Ordinary brier. N=214, baseline 0.0887803898, candidate 0.08815212022. |
| Ordinary midpoint, log loss | pass | 0.0039551602158966 | 25 | Ordinary log. N=214, baseline 0.3227755686, candidate 0.3188204084. |
| Sphere midpoint, Brier loss | pass | 0.00063999678188138 | 25 | Sphere brier. N=214, baseline 0.08879281936, candidate 0.08815282258. |
| Sphere midpoint, log loss | pass | 0.0040485323603926 | 25 | Sphere log. N=214, baseline 0.3228668838, candidate 0.3188183515. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=214, baseline 0.0887803898, candidate 0.08815212022. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=214, baseline 0.3228668838, candidate 0.3188183515. Score 0.0040485323603926. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23188

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20188](../../question_series/browse/contacts_enrichment.md#phase-20188) · [Earlier phase 20188](../../question_series/browse/contacts_enrichment.md#phase-20188) (mixed) · Follow [23189](#phase-23189) / [23190](#phase-23190)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00031143623225194 | 6 | Cross-fitted calibration. N=231, baseline 0.1702729538, candidate 0.1699615175. |
| Evaluation Brier loss | fail | -0.0055981275838806 | 11 | Evaluation. N=248, baseline 0.1601462146, candidate 0.1657443422. |
| Evaluation squared angular loss | fail | -0.0084208940631127 | 11 | Evaluation angular loss. N=248, baseline 0.42144148, candidate 0.429862374. |
| Weakest evaluation block, Brier loss | fail | -0.0067159128818974 | 11 | Four block gains -0.004967065, -0.006715913, -0.005290123, -0.005582284. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1702729538, candidate 0.1699615175. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004967065, -0.006715913, -0.005290123, -0.005582284. Score -0.0067159128818974. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23189 and 23190. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23189

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23188](#phase-23188) · [Earlier phase 20189](../../question_series/browse/contacts_compression.md#phase-20189) (incomplete) · Follow [23191](#phase-23191)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.022727272727273 | 11 | Clue absent 3/11, present 4/16; direction -1. |
| Evaluation rate difference | fail | -0.076388888888889 | 16 | Clue absent 2/18, present 3/16; direction -1. |
| Matched evaluation difference | fail | -0.047619047619048 | 30 | Matched 30/34 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.13888888888889 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/11, present 4/16; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.13888888888889. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23191. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23190

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23188](#phase-23188) · [Earlier phase 20190](../../question_series/browse/contacts_sphere.md#phase-20190) (mixed) · Follow [23192](#phase-23192)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.098251795636265 | 47 | Clue absent 13/47, present 28/157; direction -1. |
| Evaluation rate difference | fail | -0.15055733699801 | 37 | Clue absent 3/37, present 41/177; direction -1. |
| Matched evaluation difference | fail | -0.14501474360511 | 195 | Matched 195/214 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.17758436402504 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 13/47, present 28/157; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.17758436402504. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23192. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23191

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23189](#phase-23189) · [Earlier phase 20191](../../question_series/browse/contacts_erasure.md#phase-20191) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.001178945682122 | 10 | Ordinary brier. N=34, baseline 0.1419575832, candidate 0.1431365289. |
| Ordinary midpoint, log loss | fail | -0.0027748640165722 | 10 | Ordinary log. N=34, baseline 0.4645058665, candidate 0.4672807305. |
| Sphere midpoint, Brier loss | fail | -0.0011362750012471 | 10 | Sphere brier. N=34, baseline 0.1419436357, candidate 0.1430799107. |
| Sphere midpoint, log loss | fail | -0.0026719771924639 | 10 | Sphere log. N=34, baseline 0.464471245, candidate 0.4671432222. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=34, baseline 0.1419575832, candidate 0.1431365289. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=34, baseline 0.464471245, candidate 0.4671432222. Score -0.0026719771924639. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23192

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23190](#phase-23190) · [Earlier phase 20192](../../question_series/browse/contacts_overlap.md#phase-20192) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025609913447306 | 25 | Ordinary brier. N=214, baseline 0.1658985728, candidate 0.1633375815. |
| Ordinary midpoint, log loss | pass | 0.0075791247278593 | 25 | Ordinary log. N=214, baseline 0.5156716206, candidate 0.5080924959. |
| Sphere midpoint, Brier loss | pass | 0.0025079326773273 | 25 | Sphere brier. N=214, baseline 0.1658455259, candidate 0.1633375933. |
| Sphere midpoint, log loss | pass | 0.0074382549819204 | 25 | Sphere log. N=214, baseline 0.5155307867, candidate 0.5080925317. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=214, baseline 0.1658985728, candidate 0.1633375815. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=214, baseline 0.5155307867, candidate 0.5080925317. Score 0.0074382549819204. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23193

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20193](../../question_series/browse/contacts_enrichment.md#phase-20193) · [Earlier phase 20193](../../question_series/browse/contacts_enrichment.md#phase-20193) (mixed) · Follow [23194](#phase-23194) / [23195](#phase-23195)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0007264114013165 | 13 | Cross-fitted calibration. N=231, baseline 0.08000592441, candidate 0.08073233581. |
| Evaluation Brier loss | fail | -3.940953284802e-05 | 23 | Evaluation. N=248, baseline 0.08412467582, candidate 0.08416408536. |
| Evaluation squared angular loss | fail | -0.0018770531516666 | 23 | Evaluation angular loss. N=248, baseline 0.232884044, candidate 0.2347610971. |
| Weakest evaluation block, Brier loss | fail | -0.00050780436590959 | 23 | Four block gains 9.956639e-05, 0.0002212921, -0.0005078044, -3.490817e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08000592441, candidate 0.08073233581. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 9.956639e-05, 0.0002212921, -0.0005078044, -3.490817e-05. Score -0.00050780436590959. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23194 and 23195. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23194

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23193](#phase-23193) · [Earlier phase 20194](../../question_series/browse/contacts_compression.md#phase-20194) (incomplete) · Follow [23196](#phase-23196)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0018769551616267 | 35 | Clue absent 3/35, present 12/137; direction +1. |
| Evaluation rate difference | fail | 0.036549707602339 | 36 | Clue absent 2/36, present 14/152; direction +1. |
| Matched evaluation difference | fail | 0.030527536685172 | 188 | Matched 188/188 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0087719298245614 | 36 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/35, present 12/137; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0087719298245614. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23196. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23195

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23193](#phase-23193) · [Earlier phase 20195](../../question_series/browse/contacts_sphere.md#phase-20195) (mixed) · Follow [23197](#phase-23197)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0036231884057971 | 23 | Clue absent 2/23, present 3/36; direction -1. |
| Evaluation rate difference | fail | -0.016688061617458 | 19 | Clue absent 2/19, present 5/41; direction -1. |
| Matched evaluation difference | fail | 0.035714285714286 | 35 | Matched 35/60 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.069319640564827 | 19 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 2/23, present 3/36; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.069319640564827. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23197. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23196

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23194](#phase-23194) · [Earlier phase 20196](../../question_series/browse/contacts_erasure.md#phase-20196) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00071644276058916 | 35 | Ordinary brier. N=188, baseline 0.07793413444, candidate 0.07721769168. |
| Ordinary midpoint, log loss | pass | 0.0046137665733226 | 35 | Ordinary log. N=188, baseline 0.2914972389, candidate 0.2868834724. |
| Sphere midpoint, Brier loss | pass | 0.00073476292142104 | 35 | Sphere brier. N=188, baseline 0.07793363032, candidate 0.0771988674. |
| Sphere midpoint, log loss | pass | 0.0047598075353197 | 35 | Sphere log. N=188, baseline 0.2914942623, candidate 0.2867344548. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=188, baseline 0.07793413444, candidate 0.07721769168. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=188, baseline 0.2914942623, candidate 0.2867344548. Score 0.0047598075353197. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23197

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23195](#phase-23195) · [Earlier phase 20197](../../question_series/browse/contacts_overlap.md#phase-20197) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 60 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 60 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 60 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 60 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23198

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20198](../../question_series/browse/contacts_enrichment.md#phase-20198) · [Earlier phase 20198](../../question_series/browse/contacts_enrichment.md#phase-20198) (four_pass) · Follow [23199](#phase-23199) / [23200](#phase-23200)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0017678293904134 | 13 | Cross-fitted calibration. N=231, baseline 0.1651777718, candidate 0.1634099424. |
| Evaluation Brier loss | fail | -0.010324544587218 | 23 | Evaluation. N=248, baseline 0.1584545347, candidate 0.1687790793. |
| Evaluation squared angular loss | fail | -0.01660149559089 | 23 | Evaluation angular loss. N=248, baseline 0.4183214349, candidate 0.4349229305. |
| Weakest evaluation block, Brier loss | fail | -0.014235565946233 | 23 | Four block gains -0.008946174, -0.01423557, -0.01075619, -0.008049296. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1651777718, candidate 0.1634099424. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.008946174, -0.01423557, -0.01075619, -0.008049296. Score -0.014235565946233. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23199 and 23200. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23199

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23198](#phase-23198) · [Earlier phase 20199](../../question_series/browse/contacts_compression.md#phase-20199) (incomplete) · Follow [23201](#phase-23201)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16037539103233 | 35 | Clue absent 12/35, present 25/137; direction -1. |
| Evaluation rate difference | fail | -0.18786549707602 | 36 | Clue absent 2/36, present 37/152; direction -1. |
| Matched evaluation difference | fail | -0.17141032658274 | 188 | Matched 188/188 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.2156432748538 | 36 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 12/35, present 25/137; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.2156432748538. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23201. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23200

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23198](#phase-23198) · [Earlier phase 20200](../../question_series/browse/contacts_sphere.md#phase-20200) (mixed) · Follow [23202](#phase-23202)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.020531400966184 | 23 | Clue absent 4/23, present 7/36; direction +1. |
| Evaluation rate difference | fail | 0.012836970474968 | 19 | Clue absent 3/19, present 7/41; direction +1. |
| Matched evaluation difference | pass | 0.21428571428571 | 35 | Matched 35/60 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.039794608472401 | 19 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 4/23, present 7/36; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.039794608472401. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23202. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 23201

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23199](#phase-23199) · [Earlier phase 20201](../../question_series/browse/contacts_erasure.md#phase-20201) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011389167389371 | 11 | Ordinary brier. N=188, baseline 0.1702374112, candidate 0.1713763279. |
| Ordinary midpoint, log loss | fail | -0.0030311388210267 | 11 | Ordinary log. N=188, baseline 0.5264589109, candidate 0.5294900497. |
| Sphere midpoint, Brier loss | fail | -0.0011064347854491 | 11 | Sphere brier. N=188, baseline 0.1700521007, candidate 0.1711585354. |
| Sphere midpoint, log loss | fail | -0.002976323490918 | 11 | Sphere log. N=188, baseline 0.5260107346, candidate 0.5289870581. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=188, baseline 0.1702374112, candidate 0.1713763279. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=188, baseline 0.5260107346, candidate 0.5289870581. Score -0.002976323490918. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23202

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23200](#phase-23200) · [Earlier phase 20202](../../question_series/browse/contacts_overlap.md#phase-20202) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 60 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 60 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 60 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 60 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23203

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20203](../../question_series/browse/contacts_enrichment.md#phase-20203) · [Earlier phase 20203](../../question_series/browse/contacts_enrichment.md#phase-20203) (four_pass) · Follow [23204](#phase-23204) / [23205](#phase-23205)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00056723495616702 | 7 | Cross-fitted calibration. N=231, baseline 0.07949930647, candidate 0.08006654143. |
| Evaluation Brier loss | fail | -0.00065273629462813 | 12 | Evaluation. N=248, baseline 0.0840864518, candidate 0.08473918809. |
| Evaluation squared angular loss | fail | -0.0045074180988426 | 12 | Evaluation angular loss. N=248, baseline 0.2328872422, candidate 0.2373946603. |
| Weakest evaluation block, Brier loss | fail | -0.0016444558437986 | 12 | Four block gains -0.001644456, -0.0001217696, -0.0004612513, -0.0001560138. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07949930647, candidate 0.08006654143. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001644456, -0.0001217696, -0.0004612513, -0.0001560138. Score -0.0016444558437986. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23204 and 23205. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23204

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23203](#phase-23203) · [Earlier phase 20204](../../question_series/browse/contacts_compression.md#phase-20204) (mixed) · Follow [23206](#phase-23206)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.036284470246734 | 13 | Clue absent 1/13, present 12/106; direction +1. |
| Evaluation rate difference | fail | 0.030514939605849 | 13 | Clue absent 1/13, present 13/121; direction +1. |
| Matched evaluation difference | fail | 0.031609195402299 | 99 | Matched 99/134 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.046408137317228 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/13, present 12/106; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.046408137317228. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23206. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23205

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23203](#phase-23203) · [Earlier phase 20205](../../question_series/browse/contacts_sphere.md#phase-20205) (mixed) · Follow [23207](#phase-23207)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.07 | 12 | Clue absent 0/12, present 7/100; direction +1. |
| Evaluation rate difference | fail | -0.24230769230769 | 10 | Clue absent 3/10, present 6/104; direction +1. |
| Matched evaluation difference | fail | -0.1986301369863 | 92 | Matched 92/114 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.34230769230769 | 10 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/12, present 7/100; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.34230769230769. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23207. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23206

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23204](#phase-23204) · [Earlier phase 20206](../../question_series/browse/contacts_erasure.md#phase-20206) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.0339247366568e-05 | 13 | Ordinary brier. N=134, baseline 0.09363258026, candidate 0.0936829195. |
| Ordinary midpoint, log loss | fail | -0.00024982973900323 | 13 | Ordinary log. N=134, baseline 0.335169567, candidate 0.3354193968. |
| Sphere midpoint, Brier loss | fail | -5.0113414540448e-05 | 13 | Sphere brier. N=134, baseline 0.09363237328, candidate 0.0936824867. |
| Sphere midpoint, log loss | fail | -0.00024876444940314 | 13 | Sphere log. N=134, baseline 0.3351685303, candidate 0.3354172947. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=134, baseline 0.09363258026, candidate 0.0936829195. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=134, baseline 0.3351685303, candidate 0.3354172947. Score -0.00024876444940314. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23207

Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23205](#phase-23205) · [Earlier phase 20207](../../question_series/browse/contacts_overlap.md#phase-20207) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00065205723164738 | 12 | Ordinary brier. N=114, baseline 0.07353851665, candidate 0.07288645941. |
| Ordinary midpoint, log loss | pass | 0.0057978637476724 | 12 | Ordinary log. N=114, baseline 0.2833001448, candidate 0.277502281. |
| Sphere midpoint, Brier loss | pass | 0.00069037477260464 | 12 | Sphere brier. N=114, baseline 0.07357626542, candidate 0.07288589065. |
| Sphere midpoint, log loss | pass | 0.0061880815888285 | 12 | Sphere log. N=114, baseline 0.2836861829, candidate 0.2774981014. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=114, baseline 0.07353851665, candidate 0.07288645941. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=114, baseline 0.2836861829, candidate 0.2774981014. Score 0.0061880815888285. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23208

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20208](../../question_series/browse/contacts_enrichment.md#phase-20208) · [Earlier phase 20208](../../question_series/browse/contacts_enrichment.md#phase-20208) (mixed) · Follow [23209](#phase-23209) / [23210](#phase-23210)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0016517471750143 | 7 | Cross-fitted calibration. N=231, baseline 0.1706929011, candidate 0.1723446482. |
| Evaluation Brier loss | fail | -0.00352006789225 | 12 | Evaluation. N=248, baseline 0.1587439506, candidate 0.1622640185. |
| Evaluation squared angular loss | fail | -0.0059355302850777 | 12 | Evaluation angular loss. N=248, baseline 0.4189404537, candidate 0.424875984. |
| Weakest evaluation block, Brier loss | fail | -0.0093687286451982 | 12 | Four block gains -0.002665137, 0.001947828, -0.009368729, -0.00443026. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1706929011, candidate 0.1723446482. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.002665137, 0.001947828, -0.009368729, -0.00443026. Score -0.0093687286451982. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23209 and 23210. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23209

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23208](#phase-23208) · [Earlier phase 20209](../../question_series/browse/contacts_compression.md#phase-20209) (mixed) · Follow [23211](#phase-23211)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1589259796807 | 13 | Clue absent 1/13, present 25/106; direction +1. |
| Evaluation rate difference | fail | -0.032422123331214 | 13 | Clue absent 3/13, present 24/121; direction +1. |
| Matched evaluation difference | fail | -0.020114942528736 | 99 | Matched 99/134 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.10934520025429 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/13, present 25/106; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.10934520025429. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23211. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23210

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23208](#phase-23208) · [Earlier phase 20210](../../question_series/browse/contacts_sphere.md#phase-20210) (mixed) · Follow [23212](#phase-23212)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15333333333333 | 12 | Clue absent 4/12, present 18/100; direction -1. |
| Evaluation rate difference | fail | -0.10192307692308 | 10 | Clue absent 1/10, present 21/104; direction -1. |
| Matched evaluation difference | fail | -0.12282067247821 | 92 | Matched 92/114 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.20192307692308 | 10 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 4/12, present 18/100; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.20192307692308. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23212. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23211

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23209](#phase-23209) · [Earlier phase 20211](../../question_series/browse/contacts_erasure.md#phase-20211) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 134 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 134 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 134 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 134 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 134 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [decreasing distance to the named partner]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 134 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23212

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23210](#phase-23210) · [Earlier phase 20212](../../question_series/browse/contacts_overlap.md#phase-20212) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 114 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 114 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 114 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 114 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 114 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 114 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23213

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20213](../../question_series/browse/contacts_enrichment.md#phase-20213) · [Earlier phase 20213](../../question_series/browse/contacts_enrichment.md#phase-20213) (mixed) · Follow [23214](#phase-23214) / [23215](#phase-23215)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00031686720244638 | 10 | Cross-fitted calibration. N=231, baseline 0.08167040258, candidate 0.08198726978. |
| Evaluation Brier loss | fail | -0.0005554546910251 | 16 | Evaluation. N=248, baseline 0.08461792347, candidate 0.08517337816. |
| Evaluation squared angular loss | fail | -0.0029929267768262 | 16 | Evaluation angular loss. N=248, baseline 0.2335875502, candidate 0.236580477. |
| Weakest evaluation block, Brier loss | fail | -0.0020743677428594 | 16 | Four block gains -0.002074368, 0.0002261285, -0.0001824608, 0.0001662444. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08167040258, candidate 0.08198726978. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.002074368, 0.0002261285, -0.0001824608, 0.0001662444. Score -0.0020743677428594. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23214 and 23215. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23214

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23213](#phase-23213) · [Earlier phase 20214](../../question_series/browse/contacts_compression.md#phase-20214) (mixed) · Follow [23216](#phase-23216)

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
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23216. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23215

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23213](#phase-23213) · [Earlier phase 20215](../../question_series/browse/contacts_sphere.md#phase-20215) (mixed) · Follow [23217](#phase-23217)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.049473684210526 | 25 | Clue absent 1/25, present 17/190; direction +1. |
| Evaluation rate difference | fail | -0.087788641564385 | 23 | Clue absent 4/23, present 18/209; direction +1. |
| Matched evaluation difference | fail | -0.092405752152723 | 219 | Matched 219/232 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.13126690243395 | 23 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/25, present 17/190; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.13126690243395. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23217. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23216

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23214](#phase-23214) · [Earlier phase 20216](../../question_series/browse/contacts_erasure.md#phase-20216) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 16 | Ordinary brier. N=16, baseline 0.06574394464, candidate 0.06574394464. |
| Ordinary midpoint, log loss | fail | 0 | 16 | Ordinary log. N=16, baseline 0.2689308145, candidate 0.2689308145. |
| Sphere midpoint, Brier loss | fail | 0 | 16 | Sphere brier. N=16, baseline 0.06574394464, candidate 0.06574394464. |
| Sphere midpoint, log loss | fail | 0 | 16 | Sphere log. N=16, baseline 0.2689308145, candidate 0.2689308145. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=16, baseline 0.06574394464, candidate 0.06574394464. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=16, baseline 0.2689308145, candidate 0.2689308145. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23217

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23215](#phase-23215) · [Earlier phase 20217](../../question_series/browse/contacts_overlap.md#phase-20217) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00050896815627492 | 25 | Ordinary brier. N=232, baseline 0.08618904831, candidate 0.08568008016. |
| Ordinary midpoint, log loss | pass | 0.0033493414787213 | 25 | Ordinary log. N=232, baseline 0.3159520985, candidate 0.312602757. |
| Sphere midpoint, Brier loss | pass | 0.00051723564966528 | 25 | Sphere brier. N=232, baseline 0.0862018694, candidate 0.08568463375. |
| Sphere midpoint, log loss | pass | 0.0034172043040674 | 25 | Sphere log. N=232, baseline 0.3160489847, candidate 0.3126317804. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.08618904831, candidate 0.08568008016. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least 90° separating the two nearest chloride directions]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.3160489847, candidate 0.3126317804. Score 0.0034172043040674. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23218

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20218](../../question_series/browse/contacts_enrichment.md#phase-20218) · [Earlier phase 20218](../../question_series/browse/contacts_enrichment.md#phase-20218) (mixed) · Follow [23219](#phase-23219) / [23220](#phase-23220)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0011607357200638 | 10 | Cross-fitted calibration. N=231, baseline 0.1692118339, candidate 0.1703725697. |
| Evaluation Brier loss | fail | -4.2940916385042e-05 | 16 | Evaluation. N=248, baseline 0.1589761711, candidate 0.159019112. |
| Evaluation squared angular loss | fail | -0.00050941939598953 | 16 | Evaluation angular loss. N=248, baseline 0.4189237725, candidate 0.4194331919. |
| Weakest evaluation block, Brier loss | fail | -0.00012931179603892 | 16 | Four block gains -8.808064e-05, -0.0001293118, 4.242228e-05, 1.344545e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1692118339, candidate 0.1703725697. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -8.808064e-05, -0.0001293118, 4.242228e-05, 1.344545e-05. Score -0.00012931179603892. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23219 and 23220. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23219

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23218](#phase-23218) · [Earlier phase 20219](../../question_series/browse/contacts_compression.md#phase-20219) (four_fail) · Follow [23221](#phase-23221)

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
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23221. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23220

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23218](#phase-23218) · [Earlier phase 20220](../../question_series/browse/contacts_sphere.md#phase-20220) (mixed) · Follow [23222](#phase-23222)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0052631578947368 | 25 | Clue absent 5/25, present 39/190; direction +1. |
| Evaluation rate difference | fail | 0.027043894320782 | 23 | Clue absent 4/23, present 42/209; direction +1. |
| Matched evaluation difference | fail | 0.029701476244598 | 219 | Matched 219/232 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.016434366548783 | 23 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/25, present 39/190; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.016434366548783. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23222. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23221

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23219](#phase-23219) · [Earlier phase 20221](../../question_series/browse/contacts_erasure.md#phase-20221) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 16 | Ordinary brier. N=16, baseline 0.1583044983, candidate 0.1583044983. |
| Ordinary midpoint, log loss | fail | 0 | 16 | Ordinary log. N=16, baseline 0.4990443087, candidate 0.4990443087. |
| Sphere midpoint, Brier loss | fail | 0 | 16 | Sphere brier. N=16, baseline 0.1583044983, candidate 0.1583044983. |
| Sphere midpoint, log loss | fail | 0 | 16 | Sphere log. N=16, baseline 0.4990443087, candidate 0.4990443087. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=16, baseline 0.1583044983, candidate 0.1583044983. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=16, baseline 0.4990443087, candidate 0.4990443087. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23222

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23220](#phase-23220) · [Earlier phase 20222](../../question_series/browse/contacts_overlap.md#phase-20222) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.016105693557e-05 | 25 | Ordinary brier. N=232, baseline 0.1590445496, candidate 0.1589843885. |
| Ordinary midpoint, log loss | pass | 0.00018393150836277 | 25 | Ordinary log. N=232, baseline 0.4982550646, candidate 0.4980711331. |
| Sphere midpoint, Brier loss | pass | 6.0167047673088e-05 | 25 | Sphere brier. N=232, baseline 0.1590445018, candidate 0.1589843347. |
| Sphere midpoint, log loss | pass | 0.00018395238280289 | 25 | Sphere log. N=232, baseline 0.4982549199, candidate 0.4980709676. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=232, baseline 0.1590445496, candidate 0.1589843885. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=232, baseline 0.4982549199, candidate 0.4980709676. Score 0.00018395238280289. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
