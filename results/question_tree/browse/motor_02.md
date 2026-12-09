# Rotary-pump movement · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23923

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20923](../../question_series/browse/motor_enrichment.md#phase-20923) · [Earlier phase 20923](../../question_series/browse/motor_enrichment.md#phase-20923) (incomplete) · Follow [23924](#phase-23924) / [23925](#phase-23925)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, 0.0030438, 0.002679862, 0.01482172. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.0030438, 0.002679862, 0.01482172. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23924 and 23925. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23924

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23923](#phase-23923) · [Earlier phase 20924](../../question_series/browse/motor_compression.md#phase-20924) (incomplete) · Follow [23926](#phase-23926)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 158 | Clue absent 12/158, present 0/187; direction -1. |
| Evaluation rate difference | pass | 0.16129524390709 | 314 | Clue absent 56/334, present 2/314; direction -1. |
| Matched evaluation difference | fail | 0.096236099230111 | 362 | Matched 362/648 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15811053053129 | 314 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 12/158, present 0/187; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15811053053129. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23926. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 23925

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23923](#phase-23923) · [Earlier phase 20925](../../question_series/browse/motor_sphere.md#phase-20925) (incomplete) · Follow [23927](#phase-23927)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23927. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23926

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23924](#phase-23924) · [Earlier phase 20926](../../question_series/browse/motor_erasure.md#phase-20926) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00065602359776501 | 156 | Ordinary brier. N=648, baseline 0.08134915585, candidate 0.08200517944. |
| Ordinary midpoint, log loss | fail | -0.0057847953988565 | 156 | Ordinary log. N=648, baseline 0.2939511622, candidate 0.2997359576. |
| Sphere midpoint, Brier loss | fail | -0.00054515071834606 | 156 | Sphere brier. N=648, baseline 0.08152047833, candidate 0.08206562905. |
| Sphere midpoint, log loss | fail | -0.0045329302240458 | 156 | Sphere log. N=648, baseline 0.2945668909, candidate 0.2990998211. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=648, baseline 0.08134915585, candidate 0.08200517944. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=648, baseline 0.2945668909, candidate 0.2990998211. Score -0.0045329302240458. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23927

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23925](#phase-23925) · [Earlier phase 20927](../../question_series/browse/motor_overlap.md#phase-20927) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23928

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20928](../../question_series/browse/motor_enrichment.md#phase-20928) · [Earlier phase 20928](../../question_series/browse/motor_enrichment.md#phase-20928) (incomplete) · Follow [23929](#phase-23929) / [23930](#phase-23930)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, -0.004220194, 0.0009766295, -0.0029284. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, -0.004220194, 0.0009766295, -0.0029284. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23929 and 23930. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23929

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23928](#phase-23928) · [Earlier phase 20929](../../question_series/browse/motor_compression.md#phase-20929) (incomplete) · Follow [23931](#phase-23931)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.032119407026332 | 158 | Clue absent 109/158, present 123/187; direction -1. |
| Evaluation rate difference | fail | -0.055150844807201 | 314 | Clue absent 189/334, present 195/314; direction -1. |
| Matched evaluation difference | fail | -0.076988879384089 | 362 | Matched 362/648 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.058335558182997 | 314 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 109/158, present 123/187; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.058335558182997. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23931. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23930

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23928](#phase-23928) · [Earlier phase 20930](../../question_series/browse/motor_sphere.md#phase-20930) (incomplete) · Follow [23932](#phase-23932)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23932. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23931

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23929](#phase-23929) · [Earlier phase 20931](../../question_series/browse/motor_erasure.md#phase-20931) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00079059586525237 | 114 | Ordinary brier. N=648, baseline 0.2483325457, candidate 0.2475419498. |
| Ordinary midpoint, log loss | pass | 0.0017638166174958 | 114 | Ordinary log. N=648, baseline 0.691088598, candidate 0.6893247814. |
| Sphere midpoint, Brier loss | pass | 0.00078325952197467 | 114 | Sphere brier. N=648, baseline 0.2483368423, candidate 0.2475535828. |
| Sphere midpoint, log loss | pass | 0.0017467887261166 | 114 | Sphere log. N=648, baseline 0.6910984267, candidate 0.6893516379. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=648, baseline 0.2483325457, candidate 0.2475419498. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=648, baseline 0.6910984267, candidate 0.6893516379. Score 0.0017467887261166. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23932

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23930](#phase-23930) · [Earlier phase 20932](../../question_series/browse/motor_overlap.md#phase-20932) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23933

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20933](../../question_series/browse/motor_enrichment.md#phase-20933) · [Earlier phase 20933](../../question_series/browse/motor_enrichment.md#phase-20933) (incomplete) · Follow [23934](#phase-23934) / [23935](#phase-23935)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00043281355127261 | 51 | Cross-fitted calibration. N=349, baseline 0.03513689012, candidate 0.03470407657. |
| Evaluation Brier loss | pass | 0.0029459583191399 | 86 | Evaluation. N=651, baseline 0.08166205994, candidate 0.07871610162. |
| Evaluation squared angular loss | pass | 0.0045591061427347 | 86 | Evaluation angular loss. N=651, baseline 0.1907184283, candidate 0.1861593221. |
| Weakest evaluation block, Brier loss | fail | -0.0013996401993903 | 86 | Four block gains -0.00139964, 0.001653397, 0.0009049914, 0.009173631. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03513689012, candidate 0.03470407657. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00139964, 0.001653397, 0.0009049914, 0.009173631. Score -0.0013996401993903. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23934 and 23935. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23934

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23933](#phase-23933) · [Earlier phase 20934](../../question_series/browse/motor_compression.md#phase-20934) (incomplete) · Follow [23936](#phase-23936)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 86 | Clue absent 12/158, present 0/86; direction -1. |
| Evaluation rate difference | pass | 0.14234821496248 | 79 | Clue absent 56/334, present 2/79; direction -1. |
| Matched evaluation difference | fail | 0.080745341614907 | 362 | Matched 362/413 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12968998711438 | 79 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 12/158, present 0/86; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12968998711438. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23936. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 23935

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23933](#phase-23933) · [Earlier phase 20935](../../question_series/browse/motor_sphere.md#phase-20935) (four_pass) · Follow [23937](#phase-23937)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23937. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23936

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23934](#phase-23934) · [Earlier phase 20936](../../question_series/browse/motor_erasure.md#phase-20936) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00099746636130968 | 55 | Ordinary brier. N=413, baseline 0.1261349319, candidate 0.1271323982. |
| Ordinary midpoint, log loss | fail | -0.0082106226041531 | 55 | Ordinary log. N=413, baseline 0.4387321547, candidate 0.4469427773. |
| Sphere midpoint, Brier loss | fail | -0.00089301625776259 | 55 | Sphere brier. N=413, baseline 0.1262497473, candidate 0.1271427636. |
| Sphere midpoint, log loss | fail | -0.0070868097760585 | 55 | Sphere log. N=413, baseline 0.4396801118, candidate 0.4467669216. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=413, baseline 0.1261349319, candidate 0.1271323982. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=413, baseline 0.4396801118, candidate 0.4467669216. Score -0.0070868097760585. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23937

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23935](#phase-23935) · [Earlier phase 20937](../../question_series/browse/motor_overlap.md#phase-20937) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 105 | Ordinary brier. N=238, baseline 2.2249911e-05, candidate 2.2249911e-05. |
| Ordinary midpoint, log loss | fail | 0 | 105 | Ordinary log. N=238, baseline 0.004728141196, candidate 0.004728141196. |
| Sphere midpoint, Brier loss | fail | 0 | 105 | Sphere brier. N=238, baseline 2.2249911e-05, candidate 2.2249911e-05. |
| Sphere midpoint, log loss | fail | 0 | 105 | Sphere log. N=238, baseline 0.004728141196, candidate 0.004728141196. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=238, baseline 2.2249911e-05, candidate 2.2249911e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=238, baseline 0.004728141196, candidate 0.004728141196. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23938

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20938](../../question_series/browse/motor_enrichment.md#phase-20938) · [Earlier phase 20938](../../question_series/browse/motor_enrichment.md#phase-20938) (incomplete) · Follow [23939](#phase-23939) / [23940](#phase-23940)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0011694596429345 | 51 | Cross-fitted calibration. N=349, baseline 0.232887081, candidate 0.2317176213. |
| Evaluation Brier loss | fail | -0.0032922015986158 | 86 | Evaluation. N=651, baseline 0.2477423573, candidate 0.2510345589. |
| Evaluation squared angular loss | fail | -0.0034598214065161 | 86 | Evaluation angular loss. N=651, baseline 0.5949820166, candidate 0.598441838. |
| Weakest evaluation block, Brier loss | fail | -0.0083176491455609 | 86 | Four block gains 0.002548498, -0.008317649, -0.00173865, -0.004685292. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.232887081, candidate 0.2317176213. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002548498, -0.008317649, -0.00173865, -0.004685292. Score -0.0083176491455609. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23939 and 23940. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23939

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23938](#phase-23938) · [Earlier phase 20939](../../question_series/browse/motor_compression.md#phase-20939) (incomplete) · Follow [23941](#phase-23941)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.085222254930821 | 86 | Clue absent 109/158, present 52/86; direction -1. |
| Evaluation rate difference | fail | -0.067043128932009 | 79 | Clue absent 189/334, present 50/79; direction -1. |
| Matched evaluation difference | fail | -0.071923859498822 | 362 | Matched 362/413 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.079701356780111 | 79 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 109/158, present 52/86; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.079701356780111. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23941. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23940

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23938](#phase-23938) · [Earlier phase 20940](../../question_series/browse/motor_sphere.md#phase-20940) (mixed) · Follow [23942](#phase-23942)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23942. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23941

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23939](#phase-23939) · [Earlier phase 20941](../../question_series/browse/motor_erasure.md#phase-20941) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0043158615114881 | 85 | Ordinary brier. N=413, baseline 0.2525565768, candidate 0.2482407153. |
| Ordinary midpoint, log loss | pass | 0.009603585446518 | 85 | Ordinary log. N=413, baseline 0.699788071, candidate 0.6901844855. |
| Sphere midpoint, Brier loss | pass | 0.004318269882991 | 85 | Sphere brier. N=413, baseline 0.2525715158, candidate 0.2482532459. |
| Sphere midpoint, log loss | pass | 0.0096102962386179 | 85 | Sphere log. N=413, baseline 0.6998220804, candidate 0.6902117842. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=413, baseline 0.2525565768, candidate 0.2482407153. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a contact state at least ten samples old]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=413, baseline 0.6998220804, candidate 0.6902117842. Score 0.0096102962386179. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23942

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23940](#phase-23940) · [Earlier phase 20942](../../question_series/browse/motor_overlap.md#phase-20942) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 105 | Ordinary brier. N=238, baseline 0.2433278313, candidate 0.2433278313. |
| Ordinary midpoint, log loss | fail | 0 | 105 | Ordinary log. N=238, baseline 0.6820649989, candidate 0.6820649989. |
| Sphere midpoint, Brier loss | fail | 0 | 105 | Sphere brier. N=238, baseline 0.2433278313, candidate 0.2433278313. |
| Sphere midpoint, log loss | fail | 0 | 105 | Sphere log. N=238, baseline 0.6820649989, candidate 0.6820649989. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=238, baseline 0.2433278313, candidate 0.2433278313. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=238, baseline 0.6820649989, candidate 0.6820649989. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23943

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20943](../../question_series/browse/motor_enrichment.md#phase-20943) · [Earlier phase 20943](../../question_series/browse/motor_enrichment.md#phase-20943) (four_fail) · Follow [23944](#phase-23944) / [23945](#phase-23945)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -1.9937922966527e-05 | 40 | Cross-fitted calibration. N=349, baseline 0.03942651951, candidate 0.03944645743. |
| Evaluation Brier loss | pass | 1.4120700595338e-06 | 71 | Evaluation. N=651, baseline 0.07199455793, candidate 0.07199314586. |
| Evaluation squared angular loss | fail | -0.0010334894582833 | 71 | Evaluation angular loss. N=651, baseline 0.1826185992, candidate 0.1836520887. |
| Weakest evaluation block, Brier loss | fail | -5.341475141224e-06 | 71 | Four block gains -4.927859e-06, -4.59345e-06, 1.552329e-05, -5.341475e-06. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03942651951, candidate 0.03944645743. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a motor angle of at least 25°]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -4.927859e-06, -4.59345e-06, 1.552329e-05, -5.341475e-06. Score -5.341475141224e-06. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23944 and 23945. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 23944

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23943](#phase-23943) · [Earlier phase 20944](../../question_series/browse/motor_compression.md#phase-20944) (incomplete) · Follow [23946](#phase-23946)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 118 | Clue absent 0/118, present 0/160; direction +1. |
| Evaluation rate difference | fail | 0.014814814814815 | 135 | Clue absent 0/240, present 2/135; direction +1. |
| Matched evaluation difference | fail | 0 | 259 | Matched 259/375 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0074074074074074 | 135 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/118, present 0/160; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0074074074074074. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23946. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23945

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23943](#phase-23943) · [Earlier phase 20945](../../question_series/browse/motor_sphere.md#phase-20945) (mixed) · Follow [23947](#phase-23947)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23947. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23946

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23944](#phase-23944) · [Earlier phase 20946](../../question_series/browse/motor_erasure.md#phase-20946) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 2.0770973502152e-06 | 118 | Ordinary brier. N=375, baseline 0.005315119211, candidate 0.005313042113. |
| Ordinary midpoint, log loss | pass | 0.00039299008954884 | 118 | Ordinary log. N=375, baseline 0.03485520998, candidate 0.03446221989. |
| Sphere midpoint, Brier loss | pass | 1.7629085350699e-06 | 118 | Sphere brier. N=375, baseline 0.005315044944, candidate 0.005313282036. |
| Sphere midpoint, log loss | pass | 0.00034360895846379 | 118 | Sphere log. N=375, baseline 0.03485674144, candidate 0.03451313248. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=375, baseline 0.005315119211, candidate 0.005313042113. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=375, baseline 0.03485674144, candidate 0.03451313248. Score 0.00034360895846379. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23947

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23945](#phase-23945) · [Earlier phase 20947](../../question_series/browse/motor_overlap.md#phase-20947) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 71 | Ordinary brier. N=276, baseline 0.162588483, candidate 0.162588483. |
| Ordinary midpoint, log loss | fail | 0 | 71 | Ordinary log. N=276, baseline 0.5072617971, candidate 0.5072617971. |
| Sphere midpoint, Brier loss | fail | 0 | 71 | Sphere brier. N=276, baseline 0.162588483, candidate 0.162588483. |
| Sphere midpoint, log loss | fail | 0 | 71 | Sphere log. N=276, baseline 0.5072617971, candidate 0.5072617971. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=276, baseline 0.162588483, candidate 0.162588483. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=276, baseline 0.5072617971, candidate 0.5072617971. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23948

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20948](../../question_series/browse/motor_enrichment.md#phase-20948) · [Earlier phase 20948](../../question_series/browse/motor_enrichment.md#phase-20948) (four_pass) · Follow [23949](#phase-23949) / [23950](#phase-23950)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0052889915778085 | 40 | Cross-fitted calibration. N=349, baseline 0.2261929896, candidate 0.2314819812. |
| Evaluation Brier loss | fail | -0.0016505359861547 | 71 | Evaluation. N=651, baseline 0.2454303256, candidate 0.2470808616. |
| Evaluation squared angular loss | fail | -0.00086078528162759 | 71 | Evaluation angular loss. N=651, baseline 0.5936022103, candidate 0.5944629956. |
| Weakest evaluation block, Brier loss | fail | -0.0058138386757608 | 71 | Four block gains 0.000883031, 0.001501313, -0.005813839, -0.00124269. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2261929896, candidate 0.2314819812. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a motor angle of at least 25°]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.000883031, 0.001501313, -0.005813839, -0.00124269. Score -0.0058138386757608. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23949 and 23950. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23949

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23948](#phase-23948) · [Earlier phase 20949](../../question_series/browse/motor_compression.md#phase-20949) (mixed) · Follow [23951](#phase-23951)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.064088983050847 | 118 | Clue absent 85/118, present 105/160; direction -1. |
| Evaluation rate difference | fail | -0.0087962962962963 | 135 | Clue absent 149/240, present 85/135; direction -1. |
| Matched evaluation difference | fail | -0.092436974789916 | 259 | Matched 259/375 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.016203703703704 | 135 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 85/118, present 105/160; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.016203703703704. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23951. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23950

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23948](#phase-23948) · [Earlier phase 20950](../../question_series/browse/motor_sphere.md#phase-20950) (mixed) · Follow [23952](#phase-23952)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23952. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23951

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23949](#phase-23949) · [Earlier phase 20951](../../question_series/browse/motor_erasure.md#phase-20951) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00086477458637987 | 118 | Ordinary brier. N=375, baseline 0.2392416332, candidate 0.2383768586. |
| Ordinary midpoint, log loss | pass | 0.0020625983044135 | 118 | Ordinary log. N=375, baseline 0.6725725579, candidate 0.6705099596. |
| Sphere midpoint, Brier loss | pass | 0.00088091497587373 | 118 | Sphere brier. N=375, baseline 0.2392592848, candidate 0.2383783698. |
| Sphere midpoint, log loss | pass | 0.0021009290654059 | 118 | Sphere log. N=375, baseline 0.6726143843, candidate 0.6705134553. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=375, baseline 0.2392416332, candidate 0.2383768586. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=375, baseline 0.6726143843, candidate 0.6705134553. Score 0.0021009290654059. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23952

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23950](#phase-23950) · [Earlier phase 20952](../../question_series/browse/motor_overlap.md#phase-20952) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 71 | Ordinary brier. N=276, baseline 0.2554159118, candidate 0.2554159118. |
| Ordinary midpoint, log loss | fail | 0 | 71 | Ordinary log. N=276, baseline 0.7049499834, candidate 0.7049499834. |
| Sphere midpoint, Brier loss | fail | 0 | 71 | Sphere brier. N=276, baseline 0.2554159118, candidate 0.2554159118. |
| Sphere midpoint, log loss | fail | 0 | 71 | Sphere log. N=276, baseline 0.7049499834, candidate 0.7049499834. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=276, baseline 0.2554159118, candidate 0.2554159118. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=276, baseline 0.7049499834, candidate 0.7049499834. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23953

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20953](../../question_series/browse/motor_enrichment.md#phase-20953) · [Earlier phase 20953](../../question_series/browse/motor_enrichment.md#phase-20953) (incomplete) · Follow [23954](#phase-23954) / [23955](#phase-23955)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, 0.002679862, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, 0.002679862, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23954 and 23955. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23954

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23953](#phase-23953) · [Earlier phase 20954](../../question_series/browse/motor_compression.md#phase-20954) (incomplete) · Follow [23956](#phase-23956)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 158 | Clue absent 12/158, present 0/187; direction -1. |
| Evaluation rate difference | pass | 0.16108572329026 | 304 | Clue absent 56/334, present 2/304; direction -1. |
| Matched evaluation difference | pass | 0.12418640978912 | 380 | Matched 380/638 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15779624960605 | 304 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 12/158, present 0/187; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15779624960605. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23956. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23955

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23953](#phase-23953) · [Earlier phase 20955](../../question_series/browse/motor_sphere.md#phase-20955) (incomplete) · Follow [23957](#phase-23957)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23957. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23956

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23954](#phase-23954) · [Earlier phase 20956](../../question_series/browse/motor_erasure.md#phase-20956) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012619892138062 | 128 | Ordinary brier. N=638, baseline 0.08261832596, candidate 0.08388031517. |
| Ordinary midpoint, log loss | fail | -0.012642483529186 | 128 | Ordinary log. N=638, baseline 0.2982515896, candidate 0.3108940732. |
| Sphere midpoint, Brier loss | fail | -0.0011006707870901 | 128 | Sphere brier. N=638, baseline 0.08279485598, candidate 0.08389552676. |
| Sphere midpoint, log loss | fail | -0.011126827277116 | 128 | Sphere log. N=638, baseline 0.2989522993, candidate 0.3100791266. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=638, baseline 0.08261832596, candidate 0.08388031517. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=638, baseline 0.2989522993, candidate 0.3100791266. Score -0.011126827277116. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23957

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23955](#phase-23955) · [Earlier phase 20957](../../question_series/browse/motor_overlap.md#phase-20957) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 13 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 13 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23958

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20958](../../question_series/browse/motor_enrichment.md#phase-20958) · [Earlier phase 20958](../../question_series/browse/motor_enrichment.md#phase-20958) (incomplete) · Follow [23959](#phase-23959) / [23960](#phase-23960)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, 0.0009766295, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, 0.0009766295, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23959 and 23960. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23959

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23958](#phase-23958) · [Earlier phase 20959](../../question_series/browse/motor_compression.md#phase-20959) (mixed) · Follow [23961](#phase-23961)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.032119407026332 | 158 | Clue absent 109/158, present 123/187; direction -1. |
| Evaluation rate difference | fail | -0.052552789158525 | 304 | Clue absent 189/334, present 188/304; direction -1. |
| Matched evaluation difference | fail | -0.021088258266077 | 380 | Matched 380/638 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.055842262842736 | 304 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 109/158, present 123/187; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.055842262842736. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23961. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23960

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23958](#phase-23958) · [Earlier phase 20960](../../question_series/browse/motor_sphere.md#phase-20960) (incomplete) · Follow [23962](#phase-23962)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23962. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23961

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23959](#phase-23959) · [Earlier phase 20961](../../question_series/browse/motor_erasure.md#phase-20961) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00080521959393295 | 114 | Ordinary brier. N=638, baseline 0.2489135494, candidate 0.2481083298. |
| Ordinary midpoint, log loss | pass | 0.0017964606992094 | 114 | Ordinary log. N=638, baseline 0.6923007419, candidate 0.6905042812. |
| Sphere midpoint, Brier loss | pass | 0.00079775319294553 | 114 | Sphere brier. N=638, baseline 0.2489179367, candidate 0.2481201835. |
| Sphere midpoint, log loss | pass | 0.0017791323658765 | 114 | Sphere log. N=638, baseline 0.6923107767, candidate 0.6905316444. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=638, baseline 0.2489135494, candidate 0.2481083298. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=638, baseline 0.6923107767, candidate 0.6905316444. Score 0.0017791323658765. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23962

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23960](#phase-23960) · [Earlier phase 20962](../../question_series/browse/motor_overlap.md#phase-20962) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 13 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 13 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23963

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20963](../../question_series/browse/motor_enrichment.md#phase-20963) · [Earlier phase 20963](../../question_series/browse/motor_enrichment.md#phase-20963) (four_pass) · Follow [23964](#phase-23964) / [23965](#phase-23965)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0019574154425144 | 6 | Cross-fitted calibration. N=349, baseline 0.0366356636, candidate 0.03859307904. |
| Evaluation Brier loss | pass | 0.0060731794630721 | 17 | Evaluation. N=651, baseline 0.08163802464, candidate 0.07556484517. |
| Evaluation squared angular loss | pass | 0.018161667621295 | 17 | Evaluation angular loss. N=651, baseline 0.2035316867, candidate 0.1853700191. |
| Weakest evaluation block, Brier loss | fail | -0.0047097180991318 | 17 | Four block gains -0.004709718, 0.002957675, 0.004835006, 0.01713461. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.0366356636, candidate 0.03859307904. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a motor angle of at least 25°]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004709718, 0.002957675, 0.004835006, 0.01713461. Score -0.0047097180991318. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23964 and 23965. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23964

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23963](#phase-23963) · [Earlier phase 20964](../../question_series/browse/motor_compression.md#phase-20964) (incomplete) · Follow [23966](#phase-23966)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10714285714286 | 101 | Clue absent 0/101, present 12/112; direction +1. |
| Evaluation rate difference | pass | 0.17682926829268 | 235 | Clue absent 0/235, present 58/328; direction +1. |
| Matched evaluation difference | insufficient | — | 266 | Matched 266/563 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17257394914375 | 235 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/101, present 12/112; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17257394914375. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23966. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 23965

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23963](#phase-23963) · [Earlier phase 20965](../../question_series/browse/motor_sphere.md#phase-20965) (mixed) · Follow [23967](#phase-23967)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 17 | Clue absent 0/17, present 0/119; direction +1. |
| Evaluation rate difference | fail | 0 | 5 | Clue absent 0/5, present 0/83; direction +1. |
| Matched evaluation difference | insufficient | — | 23 | Matched 23/88 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.2 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/17, present 0/119; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.2. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23967. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 23966

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23964](#phase-23964) · [Earlier phase 20966](../../question_series/browse/motor_erasure.md#phase-20966) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0033643123541566 | 41 | Ordinary brier. N=563, baseline 0.09018574714, candidate 0.08682143478. |
| Ordinary midpoint, log loss | pass | 0.019373969941062 | 41 | Ordinary log. N=563, baseline 0.3103174679, candidate 0.290943498. |
| Sphere midpoint, Brier loss | pass | 0.0029701368545246 | 41 | Sphere brier. N=563, baseline 0.09022174553, candidate 0.08725160868. |
| Sphere midpoint, log loss | pass | 0.017666433663219 | 41 | Sphere log. N=563, baseline 0.3085664461, candidate 0.2909000124. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=563, baseline 0.09018574714, candidate 0.08682143478. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [two or more protein contacts]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=563, baseline 0.3085664461, candidate 0.2909000124. Score 0.017666433663219. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23967

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23965](#phase-23965) · [Earlier phase 20967](../../question_series/browse/motor_overlap.md#phase-20967) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -7.726886209083e-06 | 17 | Ordinary brier. N=88, baseline 2.843540024e-05, candidate 3.616228645e-05. |
| Ordinary midpoint, log loss | fail | -0.00098844354362051 | 17 | Ordinary log. N=88, baseline 0.004593231938, candidate 0.005581675482. |
| Sphere midpoint, Brier loss | fail | -7.63996225452e-06 | 17 | Sphere brier. N=88, baseline 2.387086796e-05, candidate 3.151083021e-05. |
| Sphere midpoint, log loss | fail | -0.00088259745284613 | 17 | Sphere log. N=88, baseline 0.00442862679, candidate 0.005311224243. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=88, baseline 2.843540024e-05, candidate 3.616228645e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=88, baseline 0.00442862679, candidate 0.005311224243. Score -0.00088259745284613. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23968

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20968](../../question_series/browse/motor_enrichment.md#phase-20968) · [Earlier phase 20968](../../question_series/browse/motor_enrichment.md#phase-20968) (four_fail) · Follow [23969](#phase-23969) / [23970](#phase-23970)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0021286748149264 | 25 | Cross-fitted calibration. N=349, baseline 0.2285337585, candidate 0.2306624333. |
| Evaluation Brier loss | pass | 0.00087196618416979 | 49 | Evaluation. N=651, baseline 0.2459395534, candidate 0.2450675873. |
| Evaluation squared angular loss | pass | 0.0010198695904459 | 49 | Evaluation angular loss. N=651, baseline 0.5952832173, candidate 0.5942633477. |
| Weakest evaluation block, Brier loss | fail | -0.00094948599501632 | 49 | Four block gains 0.002867626, -0.000949486, -0.0001522699, 0.002236688. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2285337585, candidate 0.2306624333. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002867626, -0.000949486, -0.0001522699, 0.002236688. Score -0.00094948599501632. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23969 and 23970. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23969

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23968](#phase-23968) · [Earlier phase 20969](../../question_series/browse/motor_compression.md#phase-20969) (incomplete) · Follow [23971](#phase-23971)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.014084507042254 | 71 | Clue absent 46/71, present 94/142; direction +1. |
| Evaluation rate difference | fail | 0.076314194818967 | 276 | Clue absent 153/276, present 181/287; direction +1. |
| Matched evaluation difference | pass | 0.11231884057971 | 297 | Matched 297/563 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.07269100641317 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 46/71, present 94/142; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.07269100641317. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23971. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 23970

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23968](#phase-23968) · [Earlier phase 20970](../../question_series/browse/motor_sphere.md#phase-20970) (mixed) · Follow [23972](#phase-23972)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.050668543279381 | 49 | Clue absent 63/87, present 33/49; direction -1. |
| Evaluation rate difference | fail | 0.054022988505747 | 30 | Clue absent 36/58, present 17/30; direction -1. |
| Matched evaluation difference | fail | 0.049261083743842 | 65 | Matched 65/88 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.020689655172414 | 30 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 63/87, present 33/49; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.020689655172414. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23972. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23971

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23969](#phase-23969) · [Earlier phase 20971](../../question_series/browse/motor_erasure.md#phase-20971) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00074185730010637 | 71 | Ordinary brier. N=563, baseline 0.2448467878, candidate 0.2441049305. |
| Ordinary midpoint, log loss | pass | 0.0016050700994901 | 71 | Ordinary log. N=563, baseline 0.6832874352, candidate 0.6816823651. |
| Sphere midpoint, Brier loss | pass | 0.00073384313155178 | 71 | Sphere brier. N=563, baseline 0.2448477404, candidate 0.2441138973. |
| Sphere midpoint, log loss | pass | 0.0015875833685334 | 71 | Sphere log. N=563, baseline 0.6832895332, candidate 0.6817019498. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=563, baseline 0.2448467878, candidate 0.2441049305. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=563, baseline 0.6832895332, candidate 0.6817019498. Score 0.0015875833685334. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23972

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23970](#phase-23970) · [Earlier phase 20972](../../question_series/browse/motor_overlap.md#phase-20972) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0016371967022093 | 17 | Ordinary brier. N=88, baseline 0.2494509683, candidate 0.2478137716. |
| Ordinary midpoint, log loss | pass | 0.0040249783821226 | 17 | Ordinary log. N=88, baseline 0.6946023079, candidate 0.6905773295. |
| Sphere midpoint, Brier loss | pass | 0.0016548917492417 | 17 | Sphere brier. N=88, baseline 0.2494662511, candidate 0.2478113594. |
| Sphere midpoint, log loss | pass | 0.0040698932367885 | 17 | Sphere log. N=88, baseline 0.6946384096, candidate 0.6905685163. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=88, baseline 0.2494509683, candidate 0.2478137716. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=88, baseline 0.6946384096, candidate 0.6905685163. Score 0.0040698932367885. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
