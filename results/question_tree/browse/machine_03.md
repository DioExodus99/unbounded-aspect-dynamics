# Questions across all future actions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25673

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22673](../../question_series/browse/machine_enrichment.md#phase-22673) · [Earlier phase 22673](../../question_series/browse/machine_enrichment.md#phase-22673) (mixed) · Follow [25674](#phase-25674) / [25675](#phase-25675)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24739516678688 | 33 | Cross-fitted calibration. N=1656, baseline 0.2474058567, candidate 1.068994773e-05. |
| Evaluation Brier loss | pass | 0.24629364538556 | 50 | Evaluation. N=1674, baseline 0.2462995968, candidate 5.951463525e-06. |
| Evaluation squared angular loss | pass | 0.60796378757468 | 50 | Evaluation angular loss. N=1674, baseline 0.6091804374, candidate 0.001216649855. |
| Weakest evaluation block, Brier loss | pass | 0.24471973906686 | 50 | Four block gains 0.2447197, 0.246818, 0.2455407, 0.2480373. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2474058567, candidate 1.068994773e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2447197, 0.246818, 0.2455407, 0.2480373. Score 0.24471973906686. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25674 and 25675. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25674

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25673](#phase-25673) · [Earlier phase 22674](../../question_series/browse/machine_compression.md#phase-22674) (four_pass) · Follow [25676](#phase-25676)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 684 | Clue absent 864/864, present 0/684; direction -1. |
| Evaluation rate difference | pass | 1 | 687 | Clue absent 873/873, present 0/687; direction -1. |
| Matched evaluation difference | pass | 1 | 1560 | Matched 1560/1560 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99854439592431 | 687 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 864/864, present 0/684; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99854439592431. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25676. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25675

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25673](#phase-25673) · [Earlier phase 22675](../../question_series/browse/machine_sphere.md#phase-22675) (mixed) · Follow [25677](#phase-25677)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 50 | Clue absent 58/58, present 0/50; direction -1. |
| Evaluation rate difference | pass | 1 | 46 | Clue absent 68/68, present 0/46; direction -1. |
| Matched evaluation difference | pass | 1 | 114 | Matched 114/114 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.97826086956522 | 46 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 58/58, present 0/50; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.97826086956522. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25677. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25676

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25674](#phase-25674) · [Earlier phase 22676](../../question_series/browse/machine_erasure.md#phase-22676) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00015054352551812 | 130 | Ordinary brier. N=1560, baseline 0.06177335197, candidate 0.06192389549. |
| Ordinary midpoint, log loss | fail | -0.0003988730927233 | 130 | Ordinary log. N=1560, baseline 0.284242786, candidate 0.2846416591. |
| Sphere midpoint, Brier loss | fail | -0.0010296724080353 | 130 | Sphere brier. N=1560, baseline 0.02406126937, candidate 0.02509094178. |
| Sphere midpoint, log loss | fail | -0.0037603526284187 | 130 | Sphere log. N=1560, baseline 0.167113326, candidate 0.1708736786. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1560, baseline 0.06177335197, candidate 0.06192389549. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1560, baseline 0.167113326, candidate 0.1708736786. Score -0.0037603526284187. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25677

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25675](#phase-25675) · [Earlier phase 22677](../../question_series/browse/machine_overlap.md#phase-22677) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0018903071404539 | 17 | Ordinary brier. N=114, baseline 0.0633191753, candidate 0.06520948244. |
| Ordinary midpoint, log loss | fail | -0.0050042035148152 | 17 | Ordinary log. N=114, baseline 0.2892703824, candidate 0.2942745859. |
| Sphere midpoint, Brier loss | fail | -0.0046543983690354 | 17 | Sphere brier. N=114, baseline 0.03231027349, candidate 0.03696467186. |
| Sphere midpoint, log loss | fail | -0.015251291326526 | 17 | Sphere log. N=114, baseline 0.1975329397, candidate 0.212784231. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=114, baseline 0.0633191753, candidate 0.06520948244. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=114, baseline 0.1975329397, candidate 0.212784231. Score -0.015251291326526. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25678

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22678](../../question_series/browse/machine_enrichment.md#phase-22678) · [Earlier phase 22678](../../question_series/browse/machine_enrichment.md#phase-22678) (four_fail) · Follow [25679](#phase-25679) / [25680](#phase-25680)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10517956998822 | 33 | Cross-fitted calibration. N=1656, baseline 0.2050418951, candidate 0.09986232512. |
| Evaluation Brier loss | pass | 0.10050588376802 | 50 | Evaluation. N=1674, baseline 0.200931199, candidate 0.1004253153. |
| Evaluation squared angular loss | pass | 0.26205910369121 | 50 | Evaluation angular loss. N=1674, baseline 0.512081235, candidate 0.2500221313. |
| Weakest evaluation block, Brier loss | pass | 0.094889002776254 | 50 | Four block gains 0.1107852, 0.09517181, 0.1014842, 0.094889. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2050418951, candidate 0.09986232512. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1107852, 0.09517181, 0.1014842, 0.094889. Score 0.094889002776254. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25679 and 25680. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25679

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25678](#phase-25678) · [Earlier phase 22679](../../question_series/browse/machine_compression.md#phase-22679) (mixed) · Follow [25681](#phase-25681)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.6374269005848 | 684 | Clue absent 0/864, present 436/684; direction +1. |
| Evaluation rate difference | pass | 0.62299854439592 | 687 | Clue absent 0/873, present 428/687; direction +1. |
| Matched evaluation difference | pass | 0.59810278332176 | 1560 | Matched 1560/1560 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.62154294032023 | 687 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/864, present 436/684; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.62154294032023. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25681. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25680

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25678](#phase-25678) · [Earlier phase 22680](../../question_series/browse/machine_sphere.md#phase-22680) (mixed) · Follow [25682](#phase-25682)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.84 | 50 | Clue absent 0/58, present 42/50; direction +1. |
| Evaluation rate difference | pass | 0.82608695652174 | 46 | Clue absent 0/68, present 38/46; direction +1. |
| Matched evaluation difference | pass | 0.78275862068966 | 114 | Matched 114/114 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.80434782608696 | 46 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/58, present 42/50; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.80434782608696. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25682. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25681

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25679](#phase-25679) · [Earlier phase 22681](../../question_series/browse/machine_erasure.md#phase-22681) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0042570273291252 | 122 | Ordinary brier. N=1560, baseline 0.1263596282, candidate 0.1221026009. |
| Ordinary midpoint, log loss | pass | 0.0084511197340178 | 122 | Ordinary log. N=1560, baseline 0.4006673537, candidate 0.392216234. |
| Sphere midpoint, Brier loss | pass | 0.0042939188146631 | 122 | Sphere brier. N=1560, baseline 0.1194525345, candidate 0.1151586156. |
| Sphere midpoint, log loss | pass | 0.007695930304283 | 122 | Sphere log. N=1560, baseline 0.3646749079, candidate 0.3569789776. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1560, baseline 0.1263596282, candidate 0.1221026009. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1560, baseline 0.3646749079, candidate 0.3569789776. Score 0.007695930304283. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25682

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25680](#phase-25680) · [Earlier phase 22682](../../question_series/browse/machine_overlap.md#phase-22682) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011594798197578 | 13 | Ordinary brier. N=114, baseline 0.1001978107, candidate 0.1013572906. |
| Ordinary midpoint, log loss | fail | -0.0030286931032387 | 13 | Ordinary log. N=114, baseline 0.3627515601, candidate 0.3657802532. |
| Sphere midpoint, Brier loss | fail | -0.0020164655525378 | 13 | Sphere brier. N=114, baseline 0.08586207599, candidate 0.08787854155. |
| Sphere midpoint, log loss | fail | -0.0067070487856476 | 13 | Sphere log. N=114, baseline 0.3151661881, candidate 0.3218732368. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=114, baseline 0.1001978107, candidate 0.1013572906. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=114, baseline 0.3151661881, candidate 0.3218732368. Score -0.0067070487856476. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25683

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22683](../../question_series/browse/machine_enrichment.md#phase-22683) · [Earlier phase 22683](../../question_series/browse/machine_enrichment.md#phase-22683) (mixed) · Follow [25684](#phase-25684) / [25685](#phase-25685)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24784825690805 | 77 | Cross-fitted calibration. N=1656, baseline 0.2478535466, candidate 5.289643409e-06. |
| Evaluation Brier loss | pass | 0.24626965446476 | 114 | Evaluation. N=1674, baseline 0.2462728586, candidate 3.204109695e-06. |
| Evaluation squared angular loss | pass | 0.60786992371315 | 114 | Evaluation angular loss. N=1674, baseline 0.6091508605, candidate 0.001280936741. |
| Weakest evaluation block, Brier loss | pass | 0.24462417557545 | 114 | Four block gains 0.2446242, 0.2468514, 0.2456769, 0.2478672. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2478535466, candidate 5.289643409e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2446242, 0.2468514, 0.2456769, 0.2478672. Score 0.24462417557545. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25684 and 25685. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25684

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25683](#phase-25683) · [Earlier phase 22684](../../question_series/browse/machine_compression.md#phase-22684) (four_pass) · Follow [25686](#phase-25686)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 620 | Clue absent 788/788, present 0/620; direction -1. |
| Evaluation rate difference | pass | 1 | 607 | Clue absent 775/775, present 0/607; direction -1. |
| Matched evaluation difference | pass | 1 | 1382 | Matched 1382/1382 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99835255354201 | 607 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 788/788, present 0/620; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99835255354201. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25686. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25685

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25683](#phase-25683) · [Earlier phase 22685](../../question_series/browse/machine_sphere.md#phase-22685) (mixed) · Follow [25687](#phase-25687)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 114 | Clue absent 134/134, present 0/114; direction -1. |
| Evaluation rate difference | pass | 1 | 126 | Clue absent 166/166, present 0/126; direction -1. |
| Matched evaluation difference | pass | 1 | 292 | Matched 292/292 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99206349206349 | 126 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 134/134, present 0/114; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99206349206349. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25687. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25686

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25684](#phase-25684) · [Earlier phase 22686](../../question_series/browse/machine_erasure.md#phase-22686) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00017549273790878 | 179 | Ordinary brier. N=1382, baseline 0.06175407114, candidate 0.06192956387. |
| Ordinary midpoint, log loss | fail | -0.00046681366602269 | 179 | Ordinary log. N=1382, baseline 0.2841119964, candidate 0.2845788101. |
| Sphere midpoint, Brier loss | fail | -0.0011698172109289 | 179 | Sphere brier. N=1382, baseline 0.02419825655, candidate 0.02536807376. |
| Sphere midpoint, log loss | fail | -0.0043540087987299 | 179 | Sphere log. N=1382, baseline 0.1675567067, candidate 0.1719107155. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1382, baseline 0.06175407114, candidate 0.06192956387. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1382, baseline 0.1675567067, candidate 0.1719107155. Score -0.0043540087987299. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25687

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25685](#phase-25685) · [Earlier phase 22687](../../question_series/browse/machine_overlap.md#phase-22687) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00099446084719561 | 33 | Ordinary brier. N=292, baseline 0.06252264869, candidate 0.06351710954. |
| Ordinary midpoint, log loss | fail | -0.0026318927132601 | 33 | Ordinary log. N=292, baseline 0.2870279044, candidate 0.2896597972. |
| Sphere midpoint, Brier loss | fail | -0.0032223347769934 | 33 | Sphere brier. N=292, baseline 0.02836812012, candidate 0.03159045489. |
| Sphere midpoint, log loss | fail | -0.011090563698893 | 33 | Sphere log. N=292, baseline 0.1837181715, candidate 0.1948087352. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=292, baseline 0.06252264869, candidate 0.06351710954. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=292, baseline 0.1837181715, candidate 0.1948087352. Score -0.011090563698893. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25688

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22688](../../question_series/browse/machine_enrichment.md#phase-22688) · [Earlier phase 22688](../../question_series/browse/machine_enrichment.md#phase-22688) (four_fail) · Follow [25689](#phase-25689) / [25690](#phase-25690)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10709362266192 | 77 | Cross-fitted calibration. N=1656, baseline 0.2031390341, candidate 0.0960454114. |
| Evaluation Brier loss | pass | 0.10301276645833 | 114 | Evaluation. N=1674, baseline 0.1987832709, candidate 0.09577050444. |
| Evaluation squared angular loss | pass | 0.26917446870178 | 114 | Evaluation angular loss. N=1674, baseline 0.5078217457, candidate 0.238647277. |
| Weakest evaluation block, Brier loss | pass | 0.094621456799099 | 114 | Four block gains 0.1141276, 0.09910395, 0.1045737, 0.09462146. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2031390341, candidate 0.0960454114. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1141276, 0.09910395, 0.1045737, 0.09462146. Score 0.094621456799099. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25689 and 25690. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25689

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25688](#phase-25688) · [Earlier phase 22689](../../question_series/browse/machine_compression.md#phase-22689) (four_fail) · Follow [25691](#phase-25691)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.60645161290323 | 620 | Clue absent 0/788, present 376/620; direction +1. |
| Evaluation rate difference | pass | 0.5831960461285 | 607 | Clue absent 0/775, present 354/607; direction +1. |
| Matched evaluation difference | pass | 0.55487200755743 | 1382 | Matched 1382/1382 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.58154859967051 | 607 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/788, present 376/620; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.58154859967051. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25691. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25690

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25688](#phase-25688) · [Earlier phase 22690](../../question_series/browse/machine_sphere.md#phase-22690) (four_fail) · Follow [25692](#phase-25692)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.89473684210526 | 114 | Clue absent 0/134, present 102/114; direction +1. |
| Evaluation rate difference | pass | 0.88888888888889 | 126 | Clue absent 0/166, present 112/126; direction +1. |
| Matched evaluation difference | pass | 0.8890992541595 | 292 | Matched 292/292 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.88095238095238 | 126 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/134, present 102/114; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.88095238095238. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25692. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25691

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25689](#phase-25689) · [Earlier phase 22691](../../question_series/browse/machine_erasure.md#phase-22691) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00042611031922821 | 179 | Ordinary brier. N=1382, baseline 0.1262425104, candidate 0.1258164. |
| Ordinary midpoint, log loss | pass | 0.00070507263166153 | 179 | Ordinary log. N=1382, baseline 0.3979111456, candidate 0.397206073. |
| Sphere midpoint, Brier loss | pass | 0.00033062786794273 | 179 | Sphere brier. N=1382, baseline 0.1201816813, candidate 0.1198510534. |
| Sphere midpoint, log loss | fail | -0.00047415667940559 | 179 | Sphere log. N=1382, baseline 0.3642824639, candidate 0.3647566205. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=1382, baseline 0.1262425104, candidate 0.1258164. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1382, baseline 0.3642824639, candidate 0.3647566205. Score -0.00047415667940559. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25692

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25690](#phase-25690) · [Earlier phase 22692](../../question_series/browse/machine_overlap.md#phase-22692) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013243200114059 | 33 | Ordinary brier. N=292, baseline 0.091458423, candidate 0.09278274301. |
| Ordinary midpoint, log loss | fail | -0.0031754649502783 | 33 | Ordinary log. N=292, baseline 0.3472346045, candidate 0.3504100694. |
| Sphere midpoint, Brier loss | fail | -0.0023975530652786 | 33 | Sphere brier. N=292, baseline 0.07272302958, candidate 0.07512058264. |
| Sphere midpoint, log loss | fail | -0.0076080526666648 | 33 | Sphere log. N=292, baseline 0.2876204675, candidate 0.2952285201. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=292, baseline 0.091458423, candidate 0.09278274301. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=292, baseline 0.2876204675, candidate 0.2952285201. Score -0.0076080526666648. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25693

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22693](../../question_series/browse/machine_enrichment.md#phase-22693) · [Earlier phase 22693](../../question_series/browse/machine_enrichment.md#phase-22693) (mixed) · Follow [25694](#phase-25694) / [25695](#phase-25695)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24169878582982 | 18 | Cross-fitted calibration. N=1656, baseline 0.2417123655, candidate 1.357965198e-05. |
| Evaluation Brier loss | pass | 0.24031969083218 | 32 | Evaluation. N=1674, baseline 0.2403265508, candidate 6.86000757e-06. |
| Evaluation squared angular loss | pass | 0.5951410515523 | 32 | Evaluation angular loss. N=1674, baseline 0.596354234, candidate 0.001213182487. |
| Weakest evaluation block, Brier loss | pass | 0.23302522626813 | 32 | Four block gains 0.2357797, 0.2531568, 0.2330252, 0.2393387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2417123655, candidate 1.357965198e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2357797, 0.2531568, 0.2330252, 0.2393387. Score 0.23302522626813. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25694 and 25695. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25694

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25693](#phase-25693) · [Earlier phase 22694](../../question_series/browse/machine_compression.md#phase-22694) (mixed) · Follow [25696](#phase-25696)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 651 | Clue absent 890/890, present 0/651; direction -1. |
| Evaluation rate difference | pass | 1 | 648 | Clue absent 907/907, present 0/648; direction -1. |
| Matched evaluation difference | pass | 1 | 1555 | Matched 1555/1555 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99845679012346 | 648 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 890/890, present 0/651; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99845679012346. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25696. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25695

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25693](#phase-25693) · [Earlier phase 22695](../../question_series/browse/machine_sphere.md#phase-22695) (four_pass) · Follow [25697](#phase-25697)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 32 | Clue absent 32/32, present 0/83; direction -1. |
| Evaluation rate difference | pass | 1 | 34 | Clue absent 34/34, present 0/85; direction -1. |
| Matched evaluation difference | pass | 1 | 119 | Matched 119/119 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.97058823529412 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 32/32, present 0/83; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.97058823529412. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25697. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25696

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25694](#phase-25694) · [Earlier phase 22696](../../question_series/browse/machine_erasure.md#phase-22696) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00016251484565071 | 187 | Ordinary brier. N=1555, baseline 0.06093601091, candidate 0.06109852576. |
| Ordinary midpoint, log loss | fail | -0.00043298606451475 | 187 | Ordinary log. N=1555, baseline 0.2808378283, candidate 0.2812708143. |
| Sphere midpoint, Brier loss | fail | -0.001121090017792 | 187 | Sphere brier. N=1555, baseline 0.02389447387, candidate 0.02501556388. |
| Sphere midpoint, log loss | fail | -0.0041788412241765 | 187 | Sphere log. N=1555, baseline 0.1653595897, candidate 0.1695384309. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1555, baseline 0.06093601091, candidate 0.06109852576. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1555, baseline 0.1653595897, candidate 0.1695384309. Score -0.0041788412241765. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25697

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25695](#phase-25695) · [Earlier phase 22697](../../question_series/browse/machine_overlap.md#phase-22697) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0018418934296533 | 13 | Ordinary brier. N=119, baseline 0.05320448392, candidate 0.05504637735. |
| Ordinary midpoint, log loss | fail | -0.0050078964127921 | 13 | Ordinary log. N=119, baseline 0.2411525623, candidate 0.2461604587. |
| Sphere midpoint, Brier loss | fail | -0.0045427820877421 | 13 | Sphere brier. N=119, baseline 0.03074385942, candidate 0.03528664151. |
| Sphere midpoint, log loss | fail | -0.014555867252025 | 13 | Sphere log. N=119, baseline 0.1709349088, candidate 0.185490776. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=119, baseline 0.05320448392, candidate 0.05504637735. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=119, baseline 0.1709349088, candidate 0.185490776. Score -0.014555867252025. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25698

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22698](../../question_series/browse/machine_enrichment.md#phase-22698) · [Earlier phase 22698](../../question_series/browse/machine_enrichment.md#phase-22698) (four_fail) · Follow [25699](#phase-25699) / [25700](#phase-25700)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.099224338946879 | 18 | Cross-fitted calibration. N=1656, baseline 0.1981988091, candidate 0.09897447019. |
| Evaluation Brier loss | pass | 0.095418908221817 | 32 | Evaluation. N=1674, baseline 0.1969364098, candidate 0.1015175015. |
| Evaluation squared angular loss | pass | 0.25001047678952 | 32 | Evaluation angular loss. N=1674, baseline 0.5012690455, candidate 0.2512585687. |
| Weakest evaluation block, Brier loss | pass | 0.086932799450486 | 32 | Four block gains 0.1027123, 0.1016609, 0.09074872, 0.0869328. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1981988091, candidate 0.09897447019. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1027123, 0.1016609, 0.09074872, 0.0869328. Score 0.086932799450486. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25699 and 25700. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25699

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25698](#phase-25698) · [Earlier phase 22699](../../question_series/browse/machine_compression.md#phase-22699) (four_fail) · Follow [25701](#phase-25701)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.62672811059908 | 651 | Clue absent 0/890, present 408/651; direction +1. |
| Evaluation rate difference | pass | 0.62345679012346 | 648 | Clue absent 0/907, present 404/648; direction +1. |
| Matched evaluation difference | pass | 0.62345679012346 | 1555 | Matched 1555/1555 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.62191358024691 | 648 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/890, present 408/651; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.62191358024691. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25701. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25700

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25698](#phase-25698) · [Earlier phase 22700](../../question_series/browse/machine_sphere.md#phase-22700) (four_fail) · Follow [25702](#phase-25702)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.8433734939759 | 32 | Clue absent 0/32, present 70/83; direction +1. |
| Evaluation rate difference | pass | 0.72941176470588 | 34 | Clue absent 0/34, present 62/85; direction +1. |
| Matched evaluation difference | pass | 0.63924963924964 | 119 | Matched 119/119 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.7 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/32, present 70/83; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.7. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25702. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25701

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25699](#phase-25699) · [Earlier phase 22701](../../question_series/browse/machine_erasure.md#phase-22701) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0035497856848594 | 114 | Ordinary brier. N=1555, baseline 0.1212693285, candidate 0.1177195428. |
| Ordinary midpoint, log loss | pass | 0.0070287512575898 | 114 | Ordinary log. N=1555, baseline 0.3855991595, candidate 0.3785704082. |
| Sphere midpoint, Brier loss | pass | 0.0035559436112805 | 114 | Sphere brier. N=1555, baseline 0.1150975821, candidate 0.1115416385. |
| Sphere midpoint, log loss | pass | 0.0062126335114974 | 114 | Sphere log. N=1555, baseline 0.3508171191, candidate 0.3446044856. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1555, baseline 0.1212693285, candidate 0.1177195428. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1555, baseline 0.3508171191, candidate 0.3446044856. Score 0.0062126335114974. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25702

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25700](#phase-25700) · [Earlier phase 22702](../../question_series/browse/machine_overlap.md#phase-22702) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.015847478989854 | 11 | Ordinary brier. N=119, baseline 0.1687190238, candidate 0.1528715448. |
| Ordinary midpoint, log loss | pass | 0.038239905608095 | 11 | Ordinary log. N=119, baseline 0.523714288, candidate 0.4854743824. |
| Sphere midpoint, Brier loss | pass | 0.016294418799365 | 11 | Sphere brier. N=119, baseline 0.1570595821, candidate 0.1407651633. |
| Sphere midpoint, log loss | pass | 0.039265025286252 | 11 | Sphere log. N=119, baseline 0.4944049106, candidate 0.4551398853. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=119, baseline 0.1687190238, candidate 0.1528715448. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=119, baseline 0.4944049106, candidate 0.4551398853. Score 0.039265025286252. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25703

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22703](../../question_series/browse/machine_enrichment.md#phase-22703) · [Earlier phase 22703](../../question_series/browse/machine_enrichment.md#phase-22703) (four_fail) · Follow [25704](#phase-25704) / [25705](#phase-25705)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.02852938700764 | 18 | Cross-fitted calibration. N=1656, baseline 0.219839883, candidate 0.191310496. |
| Evaluation Brier loss | pass | 0.038142410626633 | 32 | Evaluation. N=1674, baseline 0.2154530963, candidate 0.1773106857. |
| Evaluation squared angular loss | pass | 0.077457280556165 | 32 | Evaluation angular loss. N=1674, baseline 0.5319735033, candidate 0.4545162227. |
| Weakest evaluation block, Brier loss | pass | 0.02921064671359 | 32 | Four block gains 0.0348038, 0.02921065, 0.04681921, 0.04149553. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.219839883, candidate 0.191310496. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0348038, 0.02921065, 0.04681921, 0.04149553. Score 0.02921064671359. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25704 and 25705. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25704

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25703](#phase-25703) · [Earlier phase 22704](../../question_series/browse/machine_compression.md#phase-22704) (four_fail) · Follow [25706](#phase-25706)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.387605451705 | 475 | Clue absent 111/475, present 607/977; direction +1. |
| Evaluation rate difference | pass | 0.45861769809138 | 455 | Clue absent 81/455, present 629/988; direction +1. |
| Matched evaluation difference | pass | 0.45726879426028 | 1443 | Matched 1443/1443 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.45641989589358 | 455 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 111/475, present 607/977; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.45641989589358. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25706. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25705

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25703](#phase-25703) · [Earlier phase 22705](../../question_series/browse/machine_sphere.md#phase-22705) (four_pass) · Follow [25707](#phase-25707)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 32 | Clue absent 32/32, present 172/172; direction +1. |
| Evaluation rate difference | fail | 0 | 34 | Clue absent 34/34, present 197/197; direction +1. |
| Matched evaluation difference | fail | 0 | 231 | Matched 231/231 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0050761421319797 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 32/32, present 172/172; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0050761421319797. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25707. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25706

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25704](#phase-25704) · [Earlier phase 22706](../../question_series/browse/machine_erasure.md#phase-22706) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.8761829483278e-05 | 92 | Ordinary brier. N=1443, baseline 0.2197299181, candidate 0.2197886799. |
| Ordinary midpoint, log loss | fail | -0.00012601313646587 | 92 | Ordinary log. N=1443, baseline 0.631575678, candidate 0.6317016911. |
| Sphere midpoint, Brier loss | fail | -6.4641075354754e-05 | 92 | Sphere brier. N=1443, baseline 0.2190666673, candidate 0.2191313083. |
| Sphere midpoint, log loss | fail | -0.00013938897068033 | 92 | Sphere log. N=1443, baseline 0.6301464151, candidate 0.6302858041. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1443, baseline 0.2197299181, candidate 0.2197886799. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1443, baseline 0.6301464151, candidate 0.6302858041. Score -0.00013938897068033. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25707

Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25705](#phase-25705) · [Earlier phase 22707](../../question_series/browse/machine_overlap.md#phase-22707) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.3382495174805e-06 | 32 | Ordinary brier. N=231, baseline 1.744089779e-05, candidate 1.310264827e-05. |
| Ordinary midpoint, log loss | pass | 2.8066419740564e-05 | 32 | Ordinary log. N=231, baseline 0.003575708165, candidate 0.003547641746. |
| Sphere midpoint, Brier loss | pass | 2.0051389300729e-06 | 32 | Sphere brier. N=231, baseline 1.419678859e-05, candidate 1.219164966e-05. |
| Sphere midpoint, log loss | fail | -6.849506707802e-05 | 32 | Sphere log. N=231, baseline 0.003371610322, candidate 0.003440105389. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=231, baseline 1.744089779e-05, candidate 1.310264827e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=231, baseline 0.003371610322, candidate 0.003440105389. Score -6.849506707802e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25708

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22708](../../question_series/browse/machine_enrichment.md#phase-22708) · [Earlier phase 22708](../../question_series/browse/machine_enrichment.md#phase-22708) (four_pass) · Follow [25709](#phase-25709) / [25710](#phase-25710)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01644826722143 | 18 | Cross-fitted calibration. N=1656, baseline 0.1939719399, candidate 0.1775236727. |
| Evaluation Brier loss | pass | 0.021221822571479 | 32 | Evaluation. N=1674, baseline 0.1885130575, candidate 0.1672912349. |
| Evaluation squared angular loss | pass | 0.045259418281319 | 32 | Evaluation angular loss. N=1674, baseline 0.4746991117, candidate 0.4294396934. |
| Weakest evaluation block, Brier loss | pass | 0.017540045687153 | 32 | Four block gains 0.01981437, 0.01754005, 0.02123631, 0.02616275. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1939719399, candidate 0.1775236727. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01981437, 0.01754005, 0.02123631, 0.02616275. Score 0.017540045687153. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25709 and 25710. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25709

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25708](#phase-25708) · [Earlier phase 22709](../../question_series/browse/machine_compression.md#phase-22709) (four_fail) · Follow [25711](#phase-25711)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29607714270323 | 475 | Clue absent 251/475, present 227/977; direction -1. |
| Evaluation rate difference | pass | 0.34045691150954 | 455 | Clue absent 253/455, present 213/988; direction -1. |
| Matched evaluation difference | pass | 0.34117208249659 | 1443 | Matched 1443/1443 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33825910931174 | 455 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 251/475, present 227/977; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33825910931174. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25711. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25710

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25708](#phase-25708) · [Earlier phase 22710](../../question_series/browse/machine_sphere.md#phase-22710) (four_pass) · Follow [25712](#phase-25712)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 32 | Clue absent 0/32, present 0/172; direction +1. |
| Evaluation rate difference | fail | 0 | 34 | Clue absent 0/34, present 0/197; direction +1. |
| Matched evaluation difference | fail | 0 | 231 | Matched 231/231 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.029411764705882 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/32, present 0/172; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.029411764705882. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25712. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25711

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25709](#phase-25709) · [Earlier phase 22711](../../question_series/browse/machine_erasure.md#phase-22711) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0029344557511544 | 92 | Ordinary brier. N=1443, baseline 0.201653855, candidate 0.1987193992. |
| Ordinary midpoint, log loss | pass | 0.0063261891635787 | 92 | Ordinary log. N=1443, baseline 0.591396491, candidate 0.5850703019. |
| Sphere midpoint, Brier loss | pass | 0.0029875734553332 | 92 | Sphere brier. N=1443, baseline 0.2016600419, candidate 0.1986724685. |
| Sphere midpoint, log loss | pass | 0.0064841246055286 | 92 | Sphere log. N=1443, baseline 0.591359557, candidate 0.5848754324. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1443, baseline 0.201653855, candidate 0.1987193992. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1443, baseline 0.591359557, candidate 0.5848754324. Score 0.0064841246055286. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25712

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25710](#phase-25710) · [Earlier phase 22712](../../question_series/browse/machine_overlap.md#phase-22712) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.3382495174803e-06 | 32 | Ordinary brier. N=231, baseline 1.744089779e-05, candidate 1.310264827e-05. |
| Ordinary midpoint, log loss | pass | 2.8066419740544e-05 | 32 | Ordinary log. N=231, baseline 0.003575708165, candidate 0.003547641746. |
| Sphere midpoint, Brier loss | pass | 2.0051389300724e-06 | 32 | Sphere brier. N=231, baseline 1.419678859e-05, candidate 1.219164966e-05. |
| Sphere midpoint, log loss | fail | -6.8495067078106e-05 | 32 | Sphere log. N=231, baseline 0.003371610322, candidate 0.003440105389. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=231, baseline 1.744089779e-05, candidate 1.310264827e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=231, baseline 0.003371610322, candidate 0.003440105389. Score -6.8495067078106e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25713

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22713](../../question_series/browse/machine_enrichment.md#phase-22713) · [Earlier phase 22713](../../question_series/browse/machine_enrichment.md#phase-22713) (mixed) · Follow [25714](#phase-25714) / [25715](#phase-25715)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24755716856494 | 136 | Cross-fitted calibration. N=1656, baseline 0.2475605395, candidate 3.370916361e-06. |
| Evaluation Brier loss | pass | 0.24636905632136 | 190 | Evaluation. N=1674, baseline 0.2463709012, candidate 1.844835261e-06. |
| Evaluation squared angular loss | pass | 0.60810537333311 | 190 | Evaluation angular loss. N=1674, baseline 0.6092940104, candidate 0.001188637056. |
| Weakest evaluation block, Brier loss | pass | 0.2443088993739 | 190 | Four block gains 0.2443089, 0.2470462, 0.2459632, 0.2480862. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2475605395, candidate 3.370916361e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2443089, 0.2470462, 0.2459632, 0.2480862. Score 0.2443088993739. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25714 and 25715. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25714

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25713](#phase-25713) · [Earlier phase 22714](../../question_series/browse/machine_compression.md#phase-22714) (four_pass) · Follow [25716](#phase-25716)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 544 | Clue absent 672/672, present 0/544; direction -1. |
| Evaluation rate difference | pass | 1 | 539 | Clue absent 711/711, present 0/539; direction -1. |
| Matched evaluation difference | pass | 1 | 1250 | Matched 1250/1250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99814471243043 | 539 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 672/672, present 0/544; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99814471243043. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25716. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25715

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25713](#phase-25713) · [Earlier phase 22715](../../question_series/browse/machine_sphere.md#phase-22715) (mixed) · Follow [25717](#phase-25717)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 190 | Clue absent 250/250, present 0/190; direction -1. |
| Evaluation rate difference | pass | 1 | 194 | Clue absent 230/230, present 0/194; direction -1. |
| Matched evaluation difference | pass | 1 | 424 | Matched 424/424 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99484536082474 | 194 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 250/250, present 0/190; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99484536082474. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25717. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25716

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25714](#phase-25714) · [Earlier phase 22716](../../question_series/browse/machine_erasure.md#phase-22716) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00018581382334788 | 107 | Ordinary brier. N=1250, baseline 0.06158634955, candidate 0.06177216338. |
| Ordinary midpoint, log loss | fail | -0.0004924147117405 | 107 | Ordinary log. N=1250, baseline 0.2840165783, candidate 0.284508993. |
| Sphere midpoint, Brier loss | fail | -0.0011496187562974 | 107 | Sphere brier. N=1250, baseline 0.02426928733, candidate 0.02541890609. |
| Sphere midpoint, log loss | fail | -0.0041853834035369 | 107 | Sphere log. N=1250, baseline 0.1681650099, candidate 0.1723503933. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1250, baseline 0.06158634955, candidate 0.06177216338. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1250, baseline 0.1681650099, candidate 0.1723503933. Score -0.0041853834035369. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25717

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25715](#phase-25715) · [Earlier phase 22717](../../question_series/browse/machine_overlap.md#phase-22717) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00054088222366137 | 36 | Ordinary brier. N=424, baseline 0.06278784711, candidate 0.06332872933. |
| Ordinary midpoint, log loss | fail | -0.0014194867948432 | 36 | Ordinary log. N=424, baseline 0.2863850544, candidate 0.2878045412. |
| Sphere midpoint, Brier loss | fail | -0.0021685130747972 | 36 | Sphere brier. N=424, baseline 0.02706830736, candidate 0.02923682043. |
| Sphere midpoint, log loss | fail | -0.0074326721839474 | 36 | Sphere log. N=424, baseline 0.1777129121, candidate 0.1851455843. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=424, baseline 0.06278784711, candidate 0.06332872933. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=424, baseline 0.1777129121, candidate 0.1851455843. Score -0.0074326721839474. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25718

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22718](../../question_series/browse/machine_enrichment.md#phase-22718) · [Earlier phase 22718](../../question_series/browse/machine_enrichment.md#phase-22718) (four_fail) · Follow [25719](#phase-25719) / [25720](#phase-25720)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10549205572449 | 136 | Cross-fitted calibration. N=1656, baseline 0.2058780783, candidate 0.1003860226. |
| Evaluation Brier loss | pass | 0.10018233047247 | 190 | Evaluation. N=1674, baseline 0.2002387341, candidate 0.1000564036. |
| Evaluation squared angular loss | pass | 0.26162067836887 | 190 | Evaluation angular loss. N=1674, baseline 0.5110885039, candidate 0.2494678255. |
| Weakest evaluation block, Brier loss | pass | 0.093425143069338 | 190 | Four block gains 0.10905, 0.09600209, 0.1025398, 0.09342514. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2058780783, candidate 0.1003860226. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.10905, 0.09600209, 0.1025398, 0.09342514. Score 0.093425143069338. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25719 and 25720. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25719

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25718](#phase-25718) · [Earlier phase 22719](../../question_series/browse/machine_compression.md#phase-22719) (four_fail) · Follow [25721](#phase-25721)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.62683823529412 | 544 | Clue absent 0/672, present 341/544; direction +1. |
| Evaluation rate difference | pass | 0.59925788497217 | 539 | Clue absent 0/711, present 323/539; direction +1. |
| Matched evaluation difference | pass | 0.57165543461278 | 1250 | Matched 1250/1250 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.5974025974026 | 539 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/672, present 341/544; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.5974025974026. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25721. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25720

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25718](#phase-25718) · [Earlier phase 22720](../../question_series/browse/machine_sphere.md#phase-22720) (four_fail) · Follow [25722](#phase-25722)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.72105263157895 | 190 | Clue absent 0/250, present 137/190; direction +1. |
| Evaluation rate difference | pass | 0.73711340206186 | 194 | Clue absent 0/230, present 143/194; direction +1. |
| Matched evaluation difference | pass | 0.72845326716294 | 424 | Matched 424/424 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.7319587628866 | 194 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/250, present 137/190; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.7319587628866. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25722. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25721

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25719](#phase-25719) · [Earlier phase 22721](../../question_series/browse/machine_erasure.md#phase-22721) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012569871421063 | 129 | Ordinary brier. N=1250, baseline 0.1239556668, candidate 0.1226986797. |
| Ordinary midpoint, log loss | pass | 0.0023245867529544 | 129 | Ordinary log. N=1250, baseline 0.3949497081, candidate 0.3926251213. |
| Sphere midpoint, Brier loss | pass | 0.0013814137518658 | 129 | Sphere brier. N=1250, baseline 0.1170373439, candidate 0.1156559302. |
| Sphere midpoint, log loss | pass | 0.0014838055758317 | 129 | Sphere log. N=1250, baseline 0.3589722451, candidate 0.3574884396. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1250, baseline 0.1239556668, candidate 0.1226986797. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1250, baseline 0.3589722451, candidate 0.3574884396. Score 0.0014838055758317. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25722

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25720](#phase-25720) · [Earlier phase 22722](../../question_series/browse/machine_overlap.md#phase-22722) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0021231081054975 | 33 | Ordinary brier. N=424, baseline 0.1244164178, candidate 0.1222933097. |
| Ordinary midpoint, log loss | pass | 0.0039584313576814 | 33 | Ordinary log. N=424, baseline 0.4030745615, candidate 0.3991161302. |
| Sphere midpoint, Brier loss | pass | 0.0023117505688631 | 33 | Sphere brier. N=424, baseline 0.1159771202, candidate 0.1136653697. |
| Sphere midpoint, log loss | pass | 0.0027689513113043 | 33 | Sphere log. N=424, baseline 0.3658869806, candidate 0.3631180293. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=424, baseline 0.1244164178, candidate 0.1222933097. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=424, baseline 0.3658869806, candidate 0.3631180293. Score 0.0027689513113043. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
