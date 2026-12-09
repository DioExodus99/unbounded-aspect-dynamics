# Salt-water partner contact · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23223

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20223](../../question_series/browse/contacts_enrichment.md#phase-20223) · [Earlier phase 20223](../../question_series/browse/contacts_enrichment.md#phase-20223) (mixed) · Follow [23224](#phase-23224) / [23225](#phase-23225)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 2.8687976117686e-05 | 13 | Cross-fitted calibration. N=231, baseline 0.07961992128, candidate 0.0795912333. |
| Evaluation Brier loss | pass | 0.00023823061864352 | 21 | Evaluation. N=248, baseline 0.08410918653, candidate 0.08387095591. |
| Evaluation squared angular loss | fail | -0.00061702098520861 | 21 | Evaluation angular loss. N=248, baseline 0.2331578774, candidate 0.2337748984. |
| Weakest evaluation block, Brier loss | fail | -0.00084917682679797 | 21 | Four block gains 0.002189758, -0.0008491768, -6.869067e-05, -0.0007602935. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07961992128, candidate 0.0795912333. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002189758, -0.0008491768, -6.869067e-05, -0.0007602935. Score -0.00084917682679797. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23224 and 23225. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 23224

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23223](#phase-23223) · [Earlier phase 20224](../../question_series/browse/contacts_compression.md#phase-20224) (mixed) · Follow [23226](#phase-23226)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.047619047619048 | 63 | Clue absent 4/63, present 10/90; direction +1. |
| Evaluation rate difference | fail | 0.031185031185031 | 65 | Clue absent 5/65, present 12/111; direction +1. |
| Matched evaluation difference | fail | 0.029945686497411 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.015800415800416 | 65 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/63, present 10/90; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.015800415800416. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23226. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23225

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23223](#phase-23223) · [Earlier phase 20225](../../question_series/browse/contacts_sphere.md#phase-20225) (mixed) · Follow [23227](#phase-23227)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10526315789474 | 21 | Clue absent 0/21, present 6/57; direction +1. |
| Evaluation rate difference | fail | 0.054545454545455 | 22 | Clue absent 1/22, present 5/50; direction +1. |
| Matched evaluation difference | fail | 0.017482517482517 | 63 | Matched 63/72 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0090909090909091 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/21, present 6/57; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0090909090909091. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23227. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23226

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23224](#phase-23224) · [Earlier phase 20226](../../question_series/browse/contacts_erasure.md#phase-20226) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.4331610562996e-05 | 16 | Ordinary brier. N=176, baseline 0.08705203136, candidate 0.08713636297. |
| Ordinary midpoint, log loss | fail | -0.00055905408970008 | 16 | Ordinary log. N=176, baseline 0.3162973952, candidate 0.3168564493. |
| Sphere midpoint, Brier loss | fail | -8.6524625558804e-05 | 16 | Sphere brier. N=176, baseline 0.08705157511, candidate 0.08713809974. |
| Sphere midpoint, log loss | fail | -0.00057165832795542 | 16 | Sphere log. N=176, baseline 0.3162930133, candidate 0.3168646717. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.08705203136, candidate 0.08713636297. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.3162930133, candidate 0.3168646717. Score -0.00057165832795542. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23227

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23225](#phase-23225) · [Earlier phase 20227](../../question_series/browse/contacts_overlap.md#phase-20227) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.831990929862e-05 | 7 | Ordinary brier. N=72, baseline 0.07577830256, candidate 0.07570998265. |
| Ordinary midpoint, log loss | pass | 2.656811695223e-05 | 7 | Ordinary log. N=72, baseline 0.2824423854, candidate 0.2824158173. |
| Sphere midpoint, Brier loss | pass | 5.1504615860745e-05 | 7 | Sphere brier. N=72, baseline 0.07576746791, candidate 0.07571596329. |
| Sphere midpoint, log loss | fail | -9.8503353402446e-05 | 7 | Sphere log. N=72, baseline 0.2823193282, candidate 0.2824178316. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=72, baseline 0.07577830256, candidate 0.07570998265. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=72, baseline 0.2823193282, candidate 0.2824178316. Score -9.8503353402446e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23228

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20228](../../question_series/browse/contacts_enrichment.md#phase-20228) · [Earlier phase 20228](../../question_series/browse/contacts_enrichment.md#phase-20228) (mixed) · Follow [23229](#phase-23229) / [23230](#phase-23230)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0020531830776054 | 10 | Cross-fitted calibration. N=231, baseline 0.1648242601, candidate 0.1668774432. |
| Evaluation Brier loss | fail | -0.0020734707960186 | 16 | Evaluation. N=248, baseline 0.1629032658, candidate 0.1649767366. |
| Evaluation squared angular loss | fail | -0.0050838010482358 | 16 | Evaluation angular loss. N=248, baseline 0.4245255451, candidate 0.4296093462. |
| Weakest evaluation block, Brier loss | fail | -0.0033569040517678 | 16 | Four block gains -0.001679502, -0.003356904, -0.003219438, -0.0004128743. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1648242601, candidate 0.1668774432. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001679502, -0.003356904, -0.003219438, -0.0004128743. Score -0.0033569040517678. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23229 and 23230. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23229

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23228](#phase-23228) · [Earlier phase 20229](../../question_series/browse/contacts_compression.md#phase-20229) (mixed) · Follow [23231](#phase-23231)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0050182481751825 | 16 | Clue absent 3/16, present 25/137; direction -1. |
| Evaluation rate difference | fail | -0.11842105263158 | 24 | Clue absent 3/24, present 37/152; direction -1. |
| Matched evaluation difference | fail | -0.12814723590586 | 160 | Matched 160/176 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.16008771929825 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/16, present 25/137; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.16008771929825. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23231. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23230

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23228](#phase-23228) · [Earlier phase 20230](../../question_series/browse/contacts_sphere.md#phase-20230) (mixed) · Follow [23232](#phase-23232)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.083018867924528 | 25 | Clue absent 5/25, present 15/53; direction +1. |
| Evaluation rate difference | fail | -0.080357142857143 | 16 | Clue absent 3/16, present 6/56; direction +1. |
| Matched evaluation difference | fail | -0.077141608391608 | 60 | Matched 60/72 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14285714285714 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/25, present 15/53; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23232. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23231

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23229](#phase-23229) · [Earlier phase 20231](../../question_series/browse/contacts_erasure.md#phase-20231) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00025597870303085 | 16 | Ordinary brier. N=176, baseline 0.1776008609, candidate 0.1778568396. |
| Ordinary midpoint, log loss | fail | -0.00082965959767001 | 16 | Ordinary log. N=176, baseline 0.5422046521, candidate 0.5430343117. |
| Sphere midpoint, Brier loss | fail | -0.00025092173356364 | 16 | Sphere brier. N=176, baseline 0.1775988466, candidate 0.1778497683. |
| Sphere midpoint, log loss | fail | -0.00081642449011687 | 16 | Sphere log. N=176, baseline 0.5421982467, candidate 0.5430146712. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.1776008609, candidate 0.1778568396. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.5421982467, candidate 0.5430146712. Score -0.00081642449011687. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23232

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23230](#phase-23230) · [Earlier phase 20232](../../question_series/browse/contacts_overlap.md#phase-20232) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00212890627252 | 14 | Ordinary brier. N=72, baseline 0.1302353589, candidate 0.1281064526. |
| Ordinary midpoint, log loss | pass | 0.0053785922785847 | 14 | Ordinary log. N=72, baseline 0.438509709, candidate 0.4331311167. |
| Sphere midpoint, Brier loss | pass | 0.0020990313264287 | 14 | Sphere brier. N=72, baseline 0.1301983586, candidate 0.1280993273. |
| Sphere midpoint, log loss | pass | 0.0053018551695861 | 14 | Sphere log. N=72, baseline 0.4384141931, candidate 0.4331123379. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=72, baseline 0.1302353589, candidate 0.1281064526. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=72, baseline 0.4384141931, candidate 0.4331123379. Score 0.0053018551695861. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23233

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20233](../../question_series/browse/contacts_enrichment.md#phase-20233) · [Earlier phase 20233](../../question_series/browse/contacts_enrichment.md#phase-20233) (four_pass) · Follow [23234](#phase-23234) / [23235](#phase-23235)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00029630803341023 | 7 | Cross-fitted calibration. N=231, baseline 0.08023252243, candidate 0.08052883047. |
| Evaluation Brier loss | fail | -0.00055649191354838 | 11 | Evaluation. N=248, baseline 0.08376760061, candidate 0.08432409252. |
| Evaluation squared angular loss | fail | -0.0040266881185291 | 11 | Evaluation angular loss. N=248, baseline 0.2326583503, candidate 0.2366850384. |
| Weakest evaluation block, Brier loss | fail | -0.00140846964863 | 11 | Four block gains -0.00140847, -4.142764e-05, -0.0004446405, -0.0001378085. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08023252243, candidate 0.08052883047. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00140847, -4.142764e-05, -0.0004446405, -0.0001378085. Score -0.00140846964863. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23234 and 23235. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23234

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23233](#phase-23233) · [Earlier phase 20234](../../question_series/browse/contacts_compression.md#phase-20234) (mixed) · Follow [23236](#phase-23236)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.03968253968254 | 14 | Clue absent 1/14, present 10/90; direction +1. |
| Evaluation rate difference | fail | -0.034749034749035 | 14 | Clue absent 2/14, present 12/111; direction +1. |
| Matched evaluation difference | fail | 0.031609195402299 | 99 | Matched 99/125 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.10617760617761 | 14 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/14, present 10/90; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.10617760617761. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23236. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23235

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23233](#phase-23233) · [Earlier phase 20235](../../question_series/browse/contacts_sphere.md#phase-20235) (mixed) · Follow [23237](#phase-23237)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.077586206896552 | 11 | Clue absent 0/11, present 9/116; direction +1. |
| Evaluation rate difference | fail | -0.16081871345029 | 9 | Clue absent 2/9, present 7/114; direction +1. |
| Matched evaluation difference | fail | -0.089788732394366 | 99 | Matched 99/123 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.2719298245614 | 9 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/11, present 9/116; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.2719298245614. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23237. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23236

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23234](#phase-23234) · [Earlier phase 20236](../../question_series/browse/contacts_erasure.md#phase-20236) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.5845836332298e-05 | 13 | Ordinary brier. N=125, baseline 0.09951522012, candidate 0.09946937428. |
| Ordinary midpoint, log loss | pass | 0.00023798607770525 | 13 | Ordinary log. N=125, baseline 0.3509827858, candidate 0.3507447997. |
| Sphere midpoint, Brier loss | pass | 4.614461900293e-05 | 13 | Sphere brier. N=125, baseline 0.09951549987, candidate 0.09946935525. |
| Sphere midpoint, log loss | pass | 0.00023961328612715 | 13 | Sphere log. N=125, baseline 0.350984319, candidate 0.3507447057. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=125, baseline 0.09951522012, candidate 0.09946937428. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=125, baseline 0.350984319, candidate 0.3507447057. Score 0.00023961328612715. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23237

Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23235](#phase-23235) · [Earlier phase 20237](../../question_series/browse/contacts_overlap.md#phase-20237) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00053405417830461 | 11 | Ordinary brier. N=123, baseline 0.06828394254, candidate 0.06774988836. |
| Ordinary midpoint, log loss | pass | 0.0041966594086464 | 11 | Ordinary log. N=123, baseline 0.2654763438, candidate 0.2612796844. |
| Sphere midpoint, Brier loss | pass | 0.000559300364528 | 11 | Sphere brier. N=123, baseline 0.06830929983, candidate 0.06774999947. |
| Sphere midpoint, log loss | pass | 0.004432729043819 | 11 | Sphere log. N=123, baseline 0.2657131594, candidate 0.2612804303. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=123, baseline 0.06828394254, candidate 0.06774988836. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=123, baseline 0.2657131594, candidate 0.2612804303. Score 0.004432729043819. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23238

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20238](../../question_series/browse/contacts_enrichment.md#phase-20238) · [Earlier phase 20238](../../question_series/browse/contacts_enrichment.md#phase-20238) (mixed) · Follow [23239](#phase-23239) / [23240](#phase-23240)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0022693343101977 | 7 | Cross-fitted calibration. N=231, baseline 0.1689349987, candidate 0.171204333. |
| Evaluation Brier loss | fail | -0.0005980661869921 | 11 | Evaluation. N=248, baseline 0.1589848366, candidate 0.1595829028. |
| Evaluation squared angular loss | fail | -0.0016916963250805 | 11 | Evaluation angular loss. N=248, baseline 0.419086757, candidate 0.4207784534. |
| Weakest evaluation block, Brier loss | fail | -0.0036835414649448 | 11 | Four block gains -8.008146e-05, 0.00133166, -0.003683541, -0.0003041854. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1689349987, candidate 0.171204333. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -8.008146e-05, 0.00133166, -0.003683541, -0.0003041854. Score -0.0036835414649448. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23239 and 23240. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23239

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23238](#phase-23238) · [Earlier phase 20239](../../question_series/browse/contacts_compression.md#phase-20239) (incomplete) · Follow [23241](#phase-23241)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.068253968253968 | 14 | Clue absent 2/14, present 19/90; direction +1. |
| Evaluation rate difference | fail | 0.010939510939511 | 14 | Clue absent 3/14, present 25/111; direction +1. |
| Matched evaluation difference | fail | -0.020114942528736 | 99 | Matched 99/125 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.06048906048906 | 14 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 2/14, present 19/90; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.06048906048906. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23241. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23240

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23238](#phase-23238) · [Earlier phase 20240](../../question_series/browse/contacts_sphere.md#phase-20240) (mixed) · Follow [23242](#phase-23242)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.065830721003135 | 11 | Clue absent 3/11, present 24/116; direction -1. |
| Evaluation rate difference | fail | -0.064327485380117 | 9 | Clue absent 1/9, present 20/114; direction -1. |
| Matched evaluation difference | fail | -0.048591549295775 | 99 | Matched 99/123 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.17543859649123 | 9 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/11, present 24/116; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.17543859649123. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23242. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23241

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23239](#phase-23239) · [Earlier phase 20241](../../question_series/browse/contacts_erasure.md#phase-20241) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00010728621473802 | 13 | Ordinary brier. N=125, baseline 0.174122449, candidate 0.1740151628. |
| Ordinary midpoint, log loss | pass | 0.00034350421398677 | 13 | Ordinary log. N=125, baseline 0.5328301331, candidate 0.5324866289. |
| Sphere midpoint, Brier loss | pass | 0.00011003766511491 | 13 | Sphere brier. N=125, baseline 0.174125441, candidate 0.1740154033. |
| Sphere midpoint, log loss | pass | 0.00035254967007081 | 13 | Sphere log. N=125, baseline 0.5328398726, candidate 0.5324873229. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=125, baseline 0.174122449, candidate 0.1740151628. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=125, baseline 0.5328398726, candidate 0.5324873229. Score 0.00035254967007081. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23242

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23240](#phase-23240) · [Earlier phase 20242](../../question_series/browse/contacts_overlap.md#phase-20242) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00032786506168769 | 11 | Ordinary brier. N=123, baseline 0.1440274324, candidate 0.1436995673. |
| Ordinary midpoint, log loss | pass | 0.00084981469882234 | 11 | Ordinary log. N=123, baseline 0.4644897103, candidate 0.4636398956. |
| Sphere midpoint, Brier loss | pass | 0.00030796129690244 | 11 | Sphere brier. N=123, baseline 0.1440068763, candidate 0.143698915. |
| Sphere midpoint, log loss | pass | 0.00079715272879233 | 11 | Sphere log. N=123, baseline 0.4644351446, candidate 0.4636379919. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=123, baseline 0.1440274324, candidate 0.1436995673. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=123, baseline 0.4644351446, candidate 0.4636379919. Score 0.00079715272879233. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23243

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20243](../../question_series/browse/contacts_enrichment.md#phase-20243) · [Earlier phase 20243](../../question_series/browse/contacts_enrichment.md#phase-20243) (mixed) · Follow [23244](#phase-23244) / [23245](#phase-23245)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00055834430196762 | 6 | Cross-fitted calibration. N=231, baseline 0.08030329366, candidate 0.08086163796. |
| Evaluation Brier loss | fail | -0.00015298291517508 | 10 | Evaluation. N=248, baseline 0.08474836337, candidate 0.08490134628. |
| Evaluation squared angular loss | fail | -0.0012086828347952 | 10 | Evaluation angular loss. N=248, baseline 0.2346898632, candidate 0.235898546. |
| Weakest evaluation block, Brier loss | fail | -0.0012486028424937 | 10 | Four block gains 0.001555924, -0.0009630397, -0.0003096, -0.001248603. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08030329366, candidate 0.08086163796. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001555924, -0.0009630397, -0.0003096, -0.001248603. Score -0.0012486028424937. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23244 and 23245. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23244

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23243](#phase-23243) · [Earlier phase 20244](../../question_series/browse/contacts_compression.md#phase-20244) (incomplete) · Follow [23246](#phase-23246)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15 | 10 | Clue absent 0/10, present 3/20; direction +1. |
| Evaluation rate difference | fail | 0.041666666666667 | 13 | Clue absent 0/13, present 1/24; direction +1. |
| Matched evaluation difference | fail | 0.046153846153846 | 37 | Matched 37/37 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.03525641025641 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/10, present 3/20; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.03525641025641. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23246. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23245

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23243](#phase-23243) · [Earlier phase 20245](../../question_series/browse/contacts_sphere.md#phase-20245) (mixed) · Follow [23247](#phase-23247)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.048308150670355 | 74 | Clue absent 4/74, present 13/127; direction +1. |
| Evaluation rate difference | fail | 0.035707240086802 | 74 | Clue absent 6/74, present 16/137; direction +1. |
| Matched evaluation difference | fail | 0.035510510510511 | 204 | Matched 204/211 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022193726573289 | 74 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/74, present 13/127; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least 90° separating the two nearest chloride directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022193726573289. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23247. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23246

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23244](#phase-23244) · [Earlier phase 20246](../../question_series/browse/contacts_erasure.md#phase-20246) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 37 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 37 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 37 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 37 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 37 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 37 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23247

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23245](#phase-23245) · [Earlier phase 20247](../../question_series/browse/contacts_overlap.md#phase-20247) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00025659906889755 | 44 | Ordinary brier. N=211, baseline 0.09340414779, candidate 0.09366074686. |
| Ordinary midpoint, log loss | fail | -0.0015330829085317 | 44 | Ordinary log. N=211, baseline 0.3344095906, candidate 0.3359426735. |
| Sphere midpoint, Brier loss | fail | -0.00024869882176608 | 44 | Sphere brier. N=211, baseline 0.09341291729, candidate 0.09366161611. |
| Sphere midpoint, log loss | fail | -0.0014825422741555 | 44 | Sphere log. N=211, baseline 0.3344652817, candidate 0.335947824. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=211, baseline 0.09340414779, candidate 0.09366074686. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [at least 90° separating the two nearest chloride directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=211, baseline 0.3344652817, candidate 0.335947824. Score -0.0014825422741555. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23248

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20248](../../question_series/browse/contacts_enrichment.md#phase-20248) · [Earlier phase 20248](../../question_series/browse/contacts_enrichment.md#phase-20248) (four_pass) · Follow [23249](#phase-23249) / [23250](#phase-23250)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00019287755482539 | 9 | Cross-fitted calibration. N=231, baseline 0.1712740508, candidate 0.1710811733. |
| Evaluation Brier loss | fail | -0.0081317918393145 | 14 | Evaluation. N=248, baseline 0.1586857716, candidate 0.1668175634. |
| Evaluation squared angular loss | fail | -0.012165425528931 | 14 | Evaluation angular loss. N=248, baseline 0.418804005, candidate 0.4309694306. |
| Weakest evaluation block, Brier loss | fail | -0.0099326075655144 | 14 | Four block gains -0.007402839, -0.008977457, -0.009932608, -0.006690645. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1712740508, candidate 0.1710811733. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.007402839, -0.008977457, -0.009932608, -0.006690645. Score -0.0099326075655144. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23249 and 23250. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23249

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23248](#phase-23248) · [Earlier phase 20249](../../question_series/browse/contacts_compression.md#phase-20249) (incomplete) · Follow [23251](#phase-23251)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.035714285714286 | 14 | Clue absent 3/14, present 4/16; direction +1. |
| Evaluation rate difference | fail | -0.050595238095238 | 16 | Clue absent 5/21, present 3/16; direction +1. |
| Matched evaluation difference | fail | 0.047619047619048 | 30 | Matched 30/37 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.11309523809524 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/14, present 4/16; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.11309523809524. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23251. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23250

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23248](#phase-23248) · [Earlier phase 20250](../../question_series/browse/contacts_sphere.md#phase-20250) (mixed) · Follow [23252](#phase-23252)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11711059640996 | 44 | Clue absent 13/44, present 28/157; direction -1. |
| Evaluation rate difference | fail | -0.2316384180791 | 34 | Clue absent 0/34, present 41/177; direction -1. |
| Matched evaluation difference | fail | -0.24290843959962 | 201 | Matched 201/211 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.23728813559322 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 13/44, present 28/157; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.23728813559322. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23252. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23251

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23249](#phase-23249) · [Earlier phase 20251](../../question_series/browse/contacts_erasure.md#phase-20251) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 37 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 37 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 37 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 37 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 37 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 37 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23252

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23250](#phase-23250) · [Earlier phase 20252](../../question_series/browse/contacts_overlap.md#phase-20252) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0017467111404048 | 18 | Ordinary brier. N=211, baseline 0.1608521724, candidate 0.1625988835. |
| Ordinary midpoint, log loss | fail | -0.0046512959575413 | 18 | Ordinary log. N=211, baseline 0.5048296486, candidate 0.5094809446. |
| Sphere midpoint, Brier loss | fail | -0.0016553911191162 | 18 | Sphere brier. N=211, baseline 0.160741902, candidate 0.1623972931. |
| Sphere midpoint, log loss | fail | -0.0044459299958949 | 18 | Sphere log. N=211, baseline 0.504542785, candidate 0.508988715. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=211, baseline 0.1608521724, candidate 0.1625988835. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=211, baseline 0.504542785, candidate 0.508988715. Score -0.0044459299958949. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23253

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20253](../../question_series/browse/contacts_enrichment.md#phase-20253) · [Earlier phase 20253](../../question_series/browse/contacts_enrichment.md#phase-20253) (mixed) · Follow [23254](#phase-23254) / [23255](#phase-23255)

**Conclusion** · Failed — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00027168626624724 | 12 | Cross-fitted calibration. N=231, baseline 0.08071171657, candidate 0.08098340284. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 248 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 248 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains -0.00178273, unscored, -0.0001479785, 0.000163685. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.08071171657, candidate 0.08098340284. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [another nearby sodium competing for the partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains -0.00178273, unscored, -0.0001479785, 0.000163685. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23254 and 23255. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 23254

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23253](#phase-23253) · [Earlier phase 20254](../../question_series/browse/contacts_compression.md#phase-20254) (mixed) · Follow [23256](#phase-23256)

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
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23256. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23255

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23253](#phase-23253) · [Earlier phase 20255](../../question_series/browse/contacts_sphere.md#phase-20255) (mixed) · Follow [23257](#phase-23257)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.046021505376344 | 25 | Clue absent 1/25, present 16/186; direction +1. |
| Evaluation rate difference | fail | -0.092265943012212 | 22 | Clue absent 4/22, present 18/201; direction +1. |
| Matched evaluation difference | fail | -0.016793066088841 | 187 | Matched 187/223 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.13772048846676 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/25, present 16/186; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [another nearby sodium competing for the partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.13772048846676. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23257. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23256

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23254](#phase-23254) · [Earlier phase 20256](../../question_series/browse/contacts_erasure.md#phase-20256) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 25 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 25 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 25 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 25 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 25 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 25 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23257

Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23255](#phase-23255) · [Earlier phase 20257](../../question_series/browse/contacts_overlap.md#phase-20257) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00025224457587904 | 25 | Ordinary brier. N=223, baseline 0.08941143951, candidate 0.08915919494. |
| Ordinary midpoint, log loss | pass | 0.0017971354034464 | 25 | Ordinary log. N=223, baseline 0.3253918499, candidate 0.3235947145. |
| Sphere midpoint, Brier loss | pass | 0.0002634904787365 | 25 | Sphere brier. N=223, baseline 0.08942294421, candidate 0.08915945373. |
| Sphere midpoint, log loss | pass | 0.0018838227731687 | 25 | Sphere log. N=223, baseline 0.3254801638, candidate 0.3235963411. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=223, baseline 0.08941143951, candidate 0.08915919494. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [another nearby sodium competing for the partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=223, baseline 0.3254801638, candidate 0.3235963411. Score 0.0018838227731687. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23258

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20258](../../question_series/browse/contacts_enrichment.md#phase-20258) · [Earlier phase 20258](../../question_series/browse/contacts_enrichment.md#phase-20258) (mixed) · Follow [23259](#phase-23259) / [23260](#phase-23260)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 248 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 248 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, unscored, unscored, 0.0008070505. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 231 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, 0.0008070505. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23259 and 23260. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23259

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23258](#phase-23258) · [Earlier phase 20259](../../question_series/browse/contacts_compression.md#phase-20259) (mixed) · Follow [23261](#phase-23261)

**Conclusion** · Failed — Matched evaluation difference. Insufficient — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 0/3, present 4/17; direction +1. |
| Evaluation rate difference | insufficient | — | 4 | Clue absent 1/4, present 4/21; direction +1. |
| Matched evaluation difference | fail | -0.05 | 14 | Matched 14/25 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 4 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Matched evaluation difference. Insufficient — Calibration rate difference, Evaluation rate difference, Worst single label flip. Matched evaluation difference. Matched 14/25 evaluation cases on the two remaining clues. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23261. |

Ordinary decision code 74. Equivalent UAD sphere point (0.96969696969697, 0.24242424242424, 0.03030303030303).

## Phase 23260

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23258](#phase-23258) · [Earlier phase 20260](../../question_series/browse/contacts_sphere.md#phase-20260) (four_pass) · Follow [23262](#phase-23262)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0024338302403407 | 38 | Clue absent 8/38, present 36/173; direction -1. |
| Evaluation rate difference | fail | -0.069667260843731 | 36 | Clue absent 5/36, present 39/187; direction -1. |
| Matched evaluation difference | fail | -0.027742210840802 | 201 | Matched 201/223 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.097445038621509 | 36 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 8/38, present 36/173; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.097445038621509. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23262. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23261

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23259](#phase-23259) · [Earlier phase 20261](../../question_series/browse/contacts_erasure.md#phase-20261) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 25 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 25 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 25 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 25 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 25 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [another nearby sodium competing for the partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 25 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23262

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23260](#phase-23260) · [Earlier phase 20262](../../question_series/browse/contacts_overlap.md#phase-20262) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0032065867825291 | 38 | Ordinary brier. N=223, baseline 0.158631748, candidate 0.1618383348. |
| Ordinary midpoint, log loss | fail | -0.0091328355671707 | 38 | Ordinary log. N=223, baseline 0.4974188242, candidate 0.5065516597. |
| Sphere midpoint, Brier loss | fail | -0.0031252974337021 | 38 | Sphere brier. N=223, baseline 0.1586314147, candidate 0.1617567121. |
| Sphere midpoint, log loss | fail | -0.0089210256088425 | 38 | Sphere log. N=223, baseline 0.4974178331, candidate 0.5063388587. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=223, baseline 0.158631748, candidate 0.1618383348. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=223, baseline 0.4974178331, candidate 0.5063388587. Score -0.0089210256088425. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23263

Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20263](../../question_series/browse/contacts_enrichment.md#phase-20263) · [Earlier phase 20263](../../question_series/browse/contacts_enrichment.md#phase-20263) (four_pass) · Follow [23264](#phase-23264) / [23265](#phase-23265)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00056156783316241 | 12 | Cross-fitted calibration. N=231, baseline 0.07867976676, candidate 0.07924133459. |
| Evaluation Brier loss | fail | -0.00043152700226216 | 20 | Evaluation. N=248, baseline 0.08494033578, candidate 0.08537186278. |
| Evaluation squared angular loss | fail | -0.0025526373865637 | 20 | Evaluation angular loss. N=248, baseline 0.235222645, candidate 0.2377752824. |
| Weakest evaluation block, Brier loss | fail | -0.00072616462668487 | 20 | Four block gains -0.0007246941, -0.0004960279, -0.0007261646, 0.0002089133. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.07867976676, candidate 0.07924133459. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [decreasing distance to the named partner]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0007246941, -0.0004960279, -0.0007261646, 0.0002089133. Score -0.00072616462668487. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23264 and 23265. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23264

Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23263](#phase-23263) · [Earlier phase 20264](../../question_series/browse/contacts_compression.md#phase-20264) (mixed) · Follow [23266](#phase-23266)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.02046783625731 | 38 | Clue absent 5/38, present 10/90; direction -1. |
| Evaluation rate difference | fail | -0.049284578696343 | 34 | Clue absent 2/34, present 12/111; direction -1. |
| Matched evaluation difference | fail | -0.034592227695676 | 141 | Matched 141/145 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.078696343402226 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/38, present 10/90; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.078696343402226. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23266. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23265

Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23263](#phase-23263) · [Earlier phase 20265](../../question_series/browse/contacts_sphere.md#phase-20265) (four_fail) · Follow [23267](#phase-23267)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.060240963855422 | 20 | Clue absent 0/20, present 5/83; direction +1. |
| Evaluation rate difference | fail | -0.0098722415795587 | 21 | Clue absent 2/21, present 7/82; direction +1. |
| Matched evaluation difference | fail | -0.0125 | 87 | Matched 87/103 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.057491289198606 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/20, present 5/83; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [decreasing distance to the named partner], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.057491289198606. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23267. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23266

Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23264](#phase-23264) · [Earlier phase 20266](../../question_series/browse/contacts_erasure.md#phase-20266) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0001392964703463 | 22 | Ordinary brier. N=145, baseline 0.08807264493, candidate 0.0882119414. |
| Ordinary midpoint, log loss | fail | -0.0005976000475843 | 22 | Ordinary log. N=145, baseline 0.3215358074, candidate 0.3221334075. |
| Sphere midpoint, Brier loss | fail | -0.00013289889013639 | 22 | Sphere brier. N=145, baseline 0.08806652404, candidate 0.08819942293. |
| Sphere midpoint, log loss | fail | -0.00057130474668915 | 22 | Sphere log. N=145, baseline 0.3215087734, candidate 0.3220800782. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=145, baseline 0.08807264493, candidate 0.0882119414. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [nearest chloride within 5 Å]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=145, baseline 0.3215087734, candidate 0.3220800782. Score -0.00057130474668915. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23267

Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23265](#phase-23265) · [Earlier phase 20267](../../question_series/browse/contacts_overlap.md#phase-20267) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00017249083977518 | 10 | Ordinary brier. N=103, baseline 0.08093356098, candidate 0.08076107014. |
| Ordinary midpoint, log loss | pass | 0.0023175226860528 | 10 | Ordinary log. N=103, baseline 0.3070925268, candidate 0.3047750042. |
| Sphere midpoint, Brier loss | pass | 0.00020908738593331 | 10 | Sphere brier. N=103, baseline 0.08097245624, candidate 0.08076336885. |
| Sphere midpoint, log loss | pass | 0.0028004859611092 | 10 | Sphere log. N=103, baseline 0.3075976032, candidate 0.3047971172. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact with the named chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=103, baseline 0.08093356098, candidate 0.08076107014. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [decreasing distance to the named partner]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=103, baseline 0.3075976032, candidate 0.3047971172. Score 0.0028004859611092. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23268

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20268](../../question_series/browse/contacts_enrichment.md#phase-20268) · [Earlier phase 20268](../../question_series/browse/contacts_enrichment.md#phase-20268) (mixed) · Follow [23269](#phase-23269) / [23270](#phase-23270)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00049400367432526 | 11 | Cross-fitted calibration. N=231, baseline 0.1699734311, candidate 0.1704674348. |
| Evaluation Brier loss | fail | -0.0016789422396369 | 19 | Evaluation. N=248, baseline 0.1589860728, candidate 0.160665015. |
| Evaluation squared angular loss | fail | -0.0029072231528054 | 19 | Evaluation angular loss. N=248, baseline 0.4194600129, candidate 0.422367236. |
| Weakest evaluation block, Brier loss | fail | -0.0033601295657729 | 19 | Four block gains 0.0001312819, -0.00336013, -0.002473764, -0.001575791. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=231, baseline 0.1699734311, candidate 0.1704674348. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [nearest chloride within 5 Å]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0001312819, -0.00336013, -0.002473764, -0.001575791. Score -0.0033601295657729. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23269 and 23270. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23269

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23268](#phase-23268) · [Earlier phase 20269](../../question_series/browse/contacts_compression.md#phase-20269) (mixed) · Follow [23271](#phase-23271)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.099485420240137 | 22 | Clue absent 3/22, present 25/106; direction +1. |
| Evaluation rate difference | fail | 0.03168044077135 | 24 | Clue absent 4/24, present 24/121; direction +1. |
| Matched evaluation difference | fail | 0.00076628352490421 | 135 | Matched 135/145 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0099862258953168 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/22, present 25/106; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0099862258953168. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23271. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23270

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23268](#phase-23268) · [Earlier phase 20270](../../question_series/browse/contacts_sphere.md#phase-20270) (four_pass) · Follow [23272](#phase-23272)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.084586466165414 | 19 | Clue absent 5/19, present 15/84; direction -1. |
| Evaluation rate difference | fail | -0.093390804597701 | 16 | Clue absent 2/16, present 19/87; direction -1. |
| Matched evaluation difference | fail | -0.091666666666667 | 87 | Matched 87/103 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.1558908045977 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/19, present 15/84; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [nearest chloride within 5 Å], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.1558908045977. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23272. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23271

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23269](#phase-23269) · [Earlier phase 20271](../../question_series/browse/contacts_erasure.md#phase-20271) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00079661562655117 | 22 | Ordinary brier. N=145, baseline 0.1565576589, candidate 0.1573542746. |
| Ordinary midpoint, log loss | fail | -0.0023572736482996 | 22 | Ordinary log. N=145, baseline 0.4928425123, candidate 0.4951997859. |
| Sphere midpoint, Brier loss | fail | -0.00080109582756721 | 22 | Sphere brier. N=145, baseline 0.1565467733, candidate 0.1573478692. |
| Sphere midpoint, log loss | fail | -0.0023738459549269 | 22 | Sphere log. N=145, baseline 0.4928079907, candidate 0.4951818366. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=145, baseline 0.1565576589, candidate 0.1573542746. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [decreasing distance to the named partner]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=145, baseline 0.4928079907, candidate 0.4951818366. Score -0.0023738459549269. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23272

Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23270](#phase-23270) · [Earlier phase 20272](../../question_series/browse/contacts_overlap.md#phase-20272) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00026569255855843 | 10 | Ordinary brier. N=103, baseline 0.1637801977, candidate 0.1635145051. |
| Ordinary midpoint, log loss | pass | 0.00096542671117139 | 10 | Ordinary log. N=103, baseline 0.5101383692, candidate 0.5091729425. |
| Sphere midpoint, Brier loss | pass | 0.00029158832172083 | 10 | Sphere brier. N=103, baseline 0.1637443952, candidate 0.1634528069. |
| Sphere midpoint, log loss | pass | 0.0010285058716754 | 10 | Sphere log. N=103, baseline 0.5100402068, candidate 0.5090117009. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Sodium checkpoints and their named chloride partners in the archived salt-water simulation. |
| **What** | What specific proposition does this phase test? | Salt-water partner contact · contact exclusively with a different chloride within two snapshots · both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The salt-water contact trajectory. Source `results/focal_view/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=103, baseline 0.1637801977, candidate 0.1635145051. |
| **When** | When were the measurements or evaluation partitions defined? | Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [partner ranked nearest in at least two previous snapshots]. Third clue [nearest chloride within 5 Å]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=103, baseline 0.5100402068, candidate 0.5090117009. Score 0.0010285058716754. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
