# Rotary-pump movement · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23973

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20973](../../question_series/browse/motor_enrichment.md#phase-20973) · [Earlier phase 20973](../../question_series/browse/motor_enrichment.md#phase-20973) (incomplete) · Follow [23974](#phase-23974) / [23975](#phase-23975)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0006205482216444 | 21 | Cross-fitted calibration. N=349, baseline 0.03534245712, candidate 0.0347219089. |
| Evaluation Brier loss | pass | 0.0047532461151578 | 40 | Evaluation. N=651, baseline 0.08348244705, candidate 0.07872920093. |
| Evaluation squared angular loss | pass | 0.017273923044546 | 40 | Evaluation angular loss. N=651, baseline 0.2031056226, candidate 0.1858316996. |
| Weakest evaluation block, Brier loss | fail | -0.001929112269363 | 40 | Four block gains -0.001929112, 0.00273742, 0.002461464, 0.01339838. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03534245712, candidate 0.0347219089. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001929112, 0.00273742, 0.002461464, 0.01339838. Score -0.001929112269363. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23974 and 23975. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23974

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23973](#phase-23973) · [Earlier phase 20974](../../question_series/browse/motor_compression.md#phase-20974) (incomplete) · Follow [23976](#phase-23976)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23976. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23975

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23973](#phase-23973) · [Earlier phase 20975](../../question_series/browse/motor_sphere.md#phase-20975) (mixed) · Follow [23977](#phase-23977)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 151 | Clue absent 12/158, present 0/151; direction -1. |
| Evaluation rate difference | pass | 0.16086194957025 | 294 | Clue absent 56/334, present 2/294; direction -1. |
| Matched evaluation difference | fail | 0.080745341614907 | 362 | Matched 362/628 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15746058902603 | 294 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 12/158, present 0/151; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15746058902603. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23977. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 23976

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23974](#phase-23974) · [Earlier phase 20976](../../question_series/browse/motor_erasure.md#phase-20976) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 23 | Ordinary brier. N=23, baseline 0.0001487209994, candidate 0.0001487209994. |
| Ordinary midpoint, log loss | fail | 0 | 23 | Ordinary log. N=23, baseline 0.01227009259, candidate 0.01227009259. |
| Sphere midpoint, Brier loss | fail | 0 | 23 | Sphere brier. N=23, baseline 0.0001487209994, candidate 0.0001487209994. |
| Sphere midpoint, log loss | fail | 0 | 23 | Sphere log. N=23, baseline 0.01227009259, candidate 0.01227009259. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=23, baseline 0.0001487209994, candidate 0.0001487209994. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a contact state at least ten samples old]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=23, baseline 0.01227009259, candidate 0.01227009259. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23977

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23975](#phase-23975) · [Earlier phase 20977](../../question_series/browse/motor_overlap.md#phase-20977) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00067309788284595 | 120 | Ordinary brier. N=628, baseline 0.08371532437, candidate 0.08438842225. |
| Ordinary midpoint, log loss | fail | -0.0058624731145242 | 120 | Ordinary log. N=628, baseline 0.3012449333, candidate 0.3071074064. |
| Sphere midpoint, Brier loss | fail | -0.00057350795907454 | 120 | Sphere brier. N=628, baseline 0.08382843251, candidate 0.08440194047. |
| Sphere midpoint, log loss | fail | -0.0047943467926971 | 120 | Sphere log. N=628, baseline 0.3012451421, candidate 0.3060394889. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=628, baseline 0.08371532437, candidate 0.08438842225. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=628, baseline 0.3012451421, candidate 0.3060394889. Score -0.0047943467926971. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23978

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20978](../../question_series/browse/motor_enrichment.md#phase-20978) · [Earlier phase 20978](../../question_series/browse/motor_enrichment.md#phase-20978) (mixed) · Follow [23979](#phase-23979) / [23980](#phase-23980)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00026133078257751 | 21 | Cross-fitted calibration. N=349, baseline 0.2286781919, candidate 0.2284168611. |
| Evaluation Brier loss | pass | 0.0021992457244555 | 40 | Evaluation. N=651, baseline 0.2483023263, candidate 0.2461030805. |
| Evaluation squared angular loss | pass | 0.0017306700958895 | 40 | Evaluation angular loss. N=651, baseline 0.5963799088, candidate 0.5946492387. |
| Weakest evaluation block, Brier loss | fail | -0.0003080992812676 | 40 | Four block gains 0.0004186915, 0.002266277, -0.0003080993, 0.006138367. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2286781919, candidate 0.2284168611. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a contact state at least ten samples old]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0004186915, 0.002266277, -0.0003080993, 0.006138367. Score -0.0003080992812676. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23979 and 23980. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23979

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23978](#phase-23978) · [Earlier phase 20979](../../question_series/browse/motor_compression.md#phase-20979) (incomplete) · Follow [23981](#phase-23981)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a contact state at least ten samples old], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23981. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23980

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23978](#phase-23978) · [Earlier phase 20980](../../question_series/browse/motor_sphere.md#phase-20980) (mixed) · Follow [23982](#phase-23982)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.055005107252298 | 89 | Clue absent 57/89, present 153/220; direction +1. |
| Evaluation rate difference | fail | 0.039095151146277 | 310 | Clue absent 177/310, present 194/318; direction +1. |
| Matched evaluation difference | fail | 0.014028242289112 | 628 | Matched 628/628 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.035869344694664 | 310 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 57/89, present 153/220; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a contact state at least ten samples old], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.035869344694664. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23982. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23981

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23979](#phase-23979) · [Earlier phase 20981](../../question_series/browse/motor_erasure.md#phase-20981) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 23 | Ordinary brier. N=23, baseline 0.214151773, candidate 0.214151773. |
| Ordinary midpoint, log loss | fail | 0 | 23 | Ordinary log. N=23, baseline 0.6199478809, candidate 0.6199478809. |
| Sphere midpoint, Brier loss | fail | 0 | 23 | Sphere brier. N=23, baseline 0.214151773, candidate 0.214151773. |
| Sphere midpoint, log loss | fail | 0 | 23 | Sphere log. N=23, baseline 0.6199478809, candidate 0.6199478809. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=23, baseline 0.214151773, candidate 0.214151773. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [two or more protein contacts]. Third clue [a contact state at least ten samples old]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=23, baseline 0.6199478809, candidate 0.6199478809. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23982

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23980](#phase-23980) · [Earlier phase 20982](../../question_series/browse/motor_overlap.md#phase-20982) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0016607199025296 | 89 | Ordinary brier. N=628, baseline 0.2481837346, candidate 0.2498444545. |
| Ordinary midpoint, log loss | fail | -0.0037427830963683 | 89 | Ordinary log. N=628, baseline 0.6906727047, candidate 0.6944154878. |
| Sphere midpoint, Brier loss | fail | -0.0016481541025883 | 89 | Sphere brier. N=628, baseline 0.2481981792, candidate 0.2498463333. |
| Sphere midpoint, log loss | fail | -0.0037147599886166 | 89 | Sphere log. N=628, baseline 0.6907050479, candidate 0.6944198079. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=628, baseline 0.2481837346, candidate 0.2498444545. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [two or more protein contacts]. Third clue [a contact state at least ten samples old]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=628, baseline 0.6907050479, candidate 0.6944198079. Score -0.0037147599886166. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23983

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20983](../../question_series/browse/motor_enrichment.md#phase-20983) · [Earlier phase 20983](../../question_series/browse/motor_enrichment.md#phase-20983) (four_fail) · Follow [23984](#phase-23984) / [23985](#phase-23985)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, 0.004063087, 0.004150241, 0.01857764. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one water contact]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.004063087, 0.004150241, 0.01857764. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23984 and 23985. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23984

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23983](#phase-23983) · [Earlier phase 20984](../../question_series/browse/motor_compression.md#phase-20984) (four_fail) · Follow [23986](#phase-23986)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 0/4, present 0/101; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 2/89; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/92 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/4, present 0/101; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23986. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23985

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23983](#phase-23983) · [Earlier phase 20985](../../question_series/browse/motor_sphere.md#phase-20985) (mixed) · Follow [23987](#phase-23987)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10344827586207 | 116 | Clue absent 0/128, present 12/116; direction +1. |
| Evaluation rate difference | pass | 0.18481848184818 | 256 | Clue absent 0/256, present 56/303; direction +1. |
| Matched evaluation difference | insufficient | — | 39 | Matched 39/559 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18091223184818 | 256 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/128, present 12/116; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18091223184818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23987. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 23986

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23984](#phase-23984) · [Earlier phase 20986](../../question_series/browse/motor_erasure.md#phase-20986) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 92 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 92 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 92 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 92 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 92 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 92 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23987

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23985](#phase-23985) · [Earlier phase 20987](../../question_series/browse/motor_overlap.md#phase-20987) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0007336308566757 | 13 | Ordinary brier. N=559, baseline 0.08808666936, candidate 0.08735303851. |
| Ordinary midpoint, log loss | pass | 0.0045894052782187 | 13 | Ordinary log. N=559, baseline 0.3034497718, candidate 0.2988603665. |
| Sphere midpoint, Brier loss | pass | 0.00062473070586214 | 13 | Sphere brier. N=559, baseline 0.08821298919, candidate 0.08758825848. |
| Sphere midpoint, log loss | pass | 0.0036730440773233 | 13 | Sphere log. N=559, baseline 0.3022678855, candidate 0.2985948414. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=559, baseline 0.08808666936, candidate 0.08735303851. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a motor angle of at least 25°]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=559, baseline 0.3022678855, candidate 0.2985948414. Score 0.0036730440773233. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23988

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20988](../../question_series/browse/motor_enrichment.md#phase-20988) · [Earlier phase 20988](../../question_series/browse/motor_enrichment.md#phase-20988) (four_pass) · Follow [23989](#phase-23989) / [23990](#phase-23990)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, -0.00172121, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [water fraction q of at least one half]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, -0.00172121, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23989 and 23990. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23989

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23988](#phase-23988) · [Earlier phase 20989](../../question_series/browse/motor_compression.md#phase-20989) (mixed) · Follow [23991](#phase-23991)

**Conclusion** · Supported — Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 4/4, present 70/101; direction -1. |
| Evaluation rate difference | pass | 0.13631937682571 | 13 | Clue absent 10/13, present 50/79; direction -1. |
| Matched evaluation difference | fail | 0.067088607594937 | 89 | Matched 89/92 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.059396299902629 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 10/13, present 50/79; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.059396299902629. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23991. |

Ordinary decision code 63. Equivalent UAD sphere point (0.99115044247788, 0, -0.13274336283186).

## Phase 23990

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23988](#phase-23988) · [Earlier phase 20990](../../question_series/browse/motor_sphere.md#phase-20990) (mixed) · Follow [23992](#phase-23992)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.060897435897436 | 88 | Clue absent 107/156, present 55/88; direction -1. |
| Evaluation rate difference | fail | 0.061171710964306 | 276 | Clue absent 170/276, present 157/283; direction -1. |
| Matched evaluation difference | fail | -0.054770318021201 | 301 | Matched 301/559 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.057548522558509 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 107/156, present 55/88; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.057548522558509. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23992. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23991

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23989](#phase-23989) · [Earlier phase 20991](../../question_series/browse/motor_erasure.md#phase-20991) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 92 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 92 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 92 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 92 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 92 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 92 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23992

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23990](#phase-23990) · [Earlier phase 20992](../../question_series/browse/motor_overlap.md#phase-20992) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00039750797528462 | 88 | Ordinary brier. N=559, baseline 0.2474873837, candidate 0.2478848916. |
| Ordinary midpoint, log loss | fail | -0.00093443696980455 | 88 | Ordinary log. N=559, baseline 0.6888044645, candidate 0.6897389014. |
| Sphere midpoint, Brier loss | fail | -0.00040932128438589 | 88 | Sphere brier. N=559, baseline 0.2475010592, candidate 0.2479103805. |
| Sphere midpoint, log loss | fail | -0.00096179314593958 | 88 | Sphere log. N=559, baseline 0.6888345214, candidate 0.6897963145. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=559, baseline 0.2474873837, candidate 0.2478848916. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=559, baseline 0.6888345214, candidate 0.6897963145. Score -0.00096179314593958. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23993

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20993](../../question_series/browse/motor_enrichment.md#phase-20993) · [Earlier phase 20993](../../question_series/browse/motor_enrichment.md#phase-20993) (four_pass) · Follow [23994](#phase-23994) / [23995](#phase-23995)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0011195734403452 | 13 | Cross-fitted calibration. N=349, baseline 0.03665644927, candidate 0.03777602271. |
| Evaluation Brier loss | pass | 0.0070407605721559 | 31 | Evaluation. N=651, baseline 0.0812230003, candidate 0.07418223973. |
| Evaluation squared angular loss | pass | 0.019330301452724 | 31 | Evaluation angular loss. N=651, baseline 0.2030037303, candidate 0.1836734289. |
| Weakest evaluation block, Brier loss | fail | -0.0062221629574996 | 31 | Four block gains -0.006222163, 0.00287798, 0.006376526, 0.01995344. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03665644927, candidate 0.03777602271. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one water contact]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.006222163, 0.00287798, 0.006376526, 0.01995344. Score -0.0062221629574996. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23994 and 23995. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23994

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23993](#phase-23993) · [Earlier phase 20994](../../question_series/browse/motor_compression.md#phase-20994) (incomplete) · Follow [23996](#phase-23996)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12244897959184 | 98 | Clue absent 0/101, present 12/98; direction +1. |
| Evaluation rate difference | pass | 0.18770226537217 | 235 | Clue absent 0/235, present 58/309; direction +1. |
| Matched evaluation difference | insufficient | — | 247 | Matched 247/544 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18344694622323 | 235 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/101, present 12/98; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18344694622323. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23996. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 23995

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23993](#phase-23993) · [Earlier phase 20995](../../question_series/browse/motor_sphere.md#phase-20995) (mixed) · Follow [23997](#phase-23997)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 31 | Clue absent 0/31, present 0/119; direction +1. |
| Evaluation rate difference | fail | 0 | 24 | Clue absent 0/24, present 0/83; direction +1. |
| Matched evaluation difference | insufficient | — | 42 | Matched 42/107 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.041666666666667 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/31, present 0/119; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.041666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23997. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 23996

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23994](#phase-23994) · [Earlier phase 20996](../../question_series/browse/motor_erasure.md#phase-20996) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0023663756548734 | 27 | Ordinary brier. N=544, baseline 0.09204262964, candidate 0.08967625399. |
| Ordinary midpoint, log loss | pass | 0.012499671891906 | 27 | Ordinary log. N=544, baseline 0.3122123814, candidate 0.2997127095. |
| Sphere midpoint, Brier loss | pass | 0.0020843662755034 | 27 | Sphere brier. N=544, baseline 0.09210776715, candidate 0.09002340088. |
| Sphere midpoint, log loss | pass | 0.011308409355436 | 27 | Sphere log. N=544, baseline 0.310287866, candidate 0.2989794567. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=544, baseline 0.09204262964, candidate 0.08967625399. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [two or more protein contacts]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=544, baseline 0.310287866, candidate 0.2989794567. Score 0.011308409355436. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23997

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23995](#phase-23995) · [Earlier phase 20997](../../question_series/browse/motor_overlap.md#phase-20997) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.8255503433268e-06 | 31 | Ordinary brier. N=107, baseline 3.095157024e-05, candidate 2.51260199e-05. |
| Ordinary midpoint, log loss | pass | 4.2551959845361e-05 | 31 | Ordinary log. N=107, baseline 0.005039562454, candidate 0.004997010494. |
| Sphere midpoint, Brier loss | pass | 2.811004451385e-06 | 31 | Sphere brier. N=107, baseline 2.637501495e-05, candidate 2.35640105e-05. |
| Sphere midpoint, log loss | fail | -7.022063552255e-05 | 31 | Sphere log. N=107, baseline 0.004774755, candidate 0.004844975636. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=107, baseline 3.095157024e-05, candidate 2.51260199e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [two or more protein contacts]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=107, baseline 0.004774755, candidate 0.004844975636. Score -7.022063552255e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23998

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20998](../../question_series/browse/motor_enrichment.md#phase-20998) · [Earlier phase 20998](../../question_series/browse/motor_enrichment.md#phase-20998) (four_fail) · Follow [23999](#phase-23999) / [24000](#phase-24000)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.001422304964211 | 25 | Cross-fitted calibration. N=349, baseline 0.2289227731, candidate 0.2303450781. |
| Evaluation Brier loss | pass | 0.0012801581036469 | 63 | Evaluation. N=651, baseline 0.2472666968, candidate 0.2459865387. |
| Evaluation squared angular loss | pass | 0.0012490885175648 | 63 | Evaluation angular loss. N=651, baseline 0.5955570661, candidate 0.5943079776. |
| Weakest evaluation block, Brier loss | fail | -0.0024116986958617 | 63 | Four block gains 0.003751918, -0.002411699, -0.00106943, 0.005386142. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2289227731, candidate 0.2303450781. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003751918, -0.002411699, -0.00106943, 0.005386142. Score -0.0024116986958617. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23999 and 24000. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23999

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23998](#phase-23998) · [Earlier phase 20999](../../question_series/browse/motor_compression.md#phase-20999) (incomplete) · Follow [24001](#phase-24001)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.039612676056338 | 71 | Clue absent 46/71, present 88/128; direction +1. |
| Evaluation rate difference | fail | 0.068786502271252 | 268 | Clue absent 153/276, present 167/268; direction +1. |
| Matched evaluation difference | pass | 0.11231884057971 | 297 | Matched 297/544 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.06505515898767 | 268 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 46/71, present 88/128; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.06505515898767. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24001. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 24000

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23998](#phase-23998) · [Earlier phase 21000](../../question_series/browse/motor_sphere.md#phase-21000) (mixed) · Follow [24002](#phase-24002)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10509031198686 | 63 | Clue absent 63/87, present 39/63; direction -1. |
| Evaluation rate difference | fail | -0.011963406052076 | 49 | Clue absent 36/58, present 31/49; direction -1. |
| Matched evaluation difference | fail | 0.049261083743842 | 65 | Matched 65/107 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.032371569317382 | 49 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 63/87, present 39/63; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.032371569317382. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24002. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24001

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23999](#phase-23999) · [Earlier phase 21001](../../question_series/browse/motor_erasure.md#phase-21001) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0005090709038455 | 71 | Ordinary brier. N=544, baseline 0.2481587905, candidate 0.2476497196. |
| Ordinary midpoint, log loss | pass | 0.0010502767128879 | 71 | Ordinary log. N=544, baseline 0.6904367776, candidate 0.6893865009. |
| Sphere midpoint, Brier loss | pass | 0.00048826858604847 | 71 | Sphere brier. N=544, baseline 0.2481665395, candidate 0.2476782709. |
| Sphere midpoint, log loss | pass | 0.0010036387768292 | 71 | Sphere log. N=544, baseline 0.6904540965, candidate 0.6894504577. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=544, baseline 0.2481587905, candidate 0.2476497196. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=544, baseline 0.6904540965, candidate 0.6894504577. Score 0.0010036387768292. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24002

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24000](#phase-24000) · [Earlier phase 21002](../../question_series/browse/motor_overlap.md#phase-21002) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00015415016124698 | 17 | Ordinary brier. N=107, baseline 0.2375806507, candidate 0.2374265005. |
| Ordinary midpoint, log loss | pass | 0.00031793275515501 | 17 | Ordinary log. N=107, baseline 0.6689355406, candidate 0.6686176078. |
| Sphere midpoint, Brier loss | pass | 0.00015184934549639 | 17 | Sphere brier. N=107, baseline 0.2376039109, candidate 0.2374520616. |
| Sphere midpoint, log loss | pass | 0.00031336769471835 | 17 | Sphere log. N=107, baseline 0.6689901218, candidate 0.6686767541. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=107, baseline 0.2375806507, candidate 0.2374265005. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=107, baseline 0.6689901218, candidate 0.6686767541. Score 0.00031336769471835. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24003

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21003](../../question_series/browse/motor_enrichment.md#phase-21003) · [Earlier phase 21003](../../question_series/browse/motor_enrichment.md#phase-21003) (four_pass) · Follow [24004](#phase-24004) / [24005](#phase-24005)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.003530238858802 | 11 | Cross-fitted calibration. N=349, baseline 0.03605290847, candidate 0.03958314733. |
| Evaluation Brier loss | pass | 0.010232280062769 | 21 | Evaluation. N=651, baseline 0.08224067888, candidate 0.07200839882. |
| Evaluation squared angular loss | pass | 0.018457741466787 | 21 | Evaluation angular loss. N=651, baseline 0.2024759923, candidate 0.1840182508. |
| Weakest evaluation block, Brier loss | fail | -0.012004407726757 | 21 | Four block gains -0.01200441, 0.004100807, 0.005574379, 0.0351723. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03605290847, candidate 0.03958314733. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.01200441, 0.004100807, 0.005574379, 0.0351723. Score -0.012004407726757. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24004 and 24005. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24004

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24003](#phase-24003) · [Earlier phase 21004](../../question_series/browse/motor_compression.md#phase-21004) (incomplete) · Follow [24006](#phase-24006)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16901408450704 | 71 | Clue absent 12/71, present 0/170; direction -1. |
| Evaluation rate difference | pass | 0.19616454399063 | 276 | Clue absent 56/276, present 2/297; direction -1. |
| Matched evaluation difference | pass | 0.15161649944259 | 315 | Matched 315/573 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19254135558483 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 12/71, present 0/170; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19254135558483. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24006. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24005

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24003](#phase-24003) · [Earlier phase 21005](../../question_series/browse/motor_sphere.md#phase-21005) (mixed) · Follow [24007](#phase-24007)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 21 | Clue absent 0/87, present 0/21; direction +1. |
| Evaluation rate difference | fail | 0 | 20 | Clue absent 0/58, present 0/20; direction +1. |
| Matched evaluation difference | fail | 0 | 75 | Matched 75/78 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.017241379310345 | 20 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/87, present 0/21; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.017241379310345. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24007. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24006

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24004](#phase-24004) · [Earlier phase 21006](../../question_series/browse/motor_erasure.md#phase-21006) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 3.2231551377881e-07 | 42 | Ordinary brier. N=573, baseline 0.08551230855, candidate 0.08551198624. |
| Ordinary midpoint, log loss | fail | -7.4000789196949e-06 | 42 | Ordinary log. N=573, baseline 0.2861026297, candidate 0.2861100298. |
| Sphere midpoint, Brier loss | pass | 7.825524776392e-06 | 42 | Sphere brier. N=573, baseline 0.08610253877, candidate 0.08609471325. |
| Sphere midpoint, log loss | pass | 0.00010222658316444 | 42 | Sphere log. N=573, baseline 0.2870370155, candidate 0.2869347889. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=573, baseline 0.08551230855, candidate 0.08551198624. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=573, baseline 0.2870370155, candidate 0.2869347889. Score 0.00010222658316444. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 31. Equivalent UAD sphere point (0.53932584269663, 0.71910112359551, -0.43820224719101).

## Phase 24007

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24005](#phase-24005) · [Earlier phase 21007](../../question_series/browse/motor_overlap.md#phase-21007) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 78 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 78 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 78 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 78 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 78 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 78 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24008

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21008](../../question_series/browse/motor_enrichment.md#phase-21008) · [Earlier phase 21008](../../question_series/browse/motor_enrichment.md#phase-21008) (four_fail) · Follow [24009](#phase-24009) / [24010](#phase-24010)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0024685566423443 | 11 | Cross-fitted calibration. N=349, baseline 0.2287949071, candidate 0.2312634638. |
| Evaluation Brier loss | pass | 0.00065535688452689 | 21 | Evaluation. N=651, baseline 0.2461864115, candidate 0.2455310546. |
| Evaluation squared angular loss | pass | 0.0002359466012325 | 21 | Evaluation angular loss. N=651, baseline 0.594806256, candidate 0.5945703094. |
| Weakest evaluation block, Brier loss | fail | -0.0013333076579687 | 21 | Four block gains 0.003145063, -0.001333308, -0.0006166499, 0.002114978. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2287949071, candidate 0.2312634638. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003145063, -0.001333308, -0.0006166499, 0.002114978. Score -0.0013333076579687. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24009 and 24010. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24009

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24008](#phase-24008) · [Earlier phase 21009](../../question_series/browse/motor_compression.md#phase-21009) (incomplete) · Follow [24011](#phase-24011)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.022700911350456 | 71 | Clue absent 46/71, present 114/170; direction +1. |
| Evaluation rate difference | fail | 0.065180793441663 | 276 | Clue absent 153/276, present 184/297; direction +1. |
| Matched evaluation difference | fail | 0.035395763656633 | 315 | Matched 315/573 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.061557605035866 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 46/71, present 114/170; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.061557605035866. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24011. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24010

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24008](#phase-24008) · [Earlier phase 21010](../../question_series/browse/motor_sphere.md#phase-21010) (mixed) · Follow [24012](#phase-24012)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10509031198686 | 21 | Clue absent 63/87, present 13/21; direction -1. |
| Evaluation rate difference | fail | -0.079310344827586 | 20 | Clue absent 36/58, present 14/20; direction -1. |
| Matched evaluation difference | fail | -0.026369168356998 | 75 | Matched 75/78 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.12931034482759 | 20 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 63/87, present 13/21; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.12931034482759. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24012. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24011

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24009](#phase-24009) · [Earlier phase 21011](../../question_series/browse/motor_erasure.md#phase-21011) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0002536021656355 | 71 | Ordinary brier. N=573, baseline 0.2471451366, candidate 0.2468915345. |
| Ordinary midpoint, log loss | pass | 0.00046902386152703 | 71 | Ordinary log. N=573, baseline 0.6881499346, candidate 0.6876809107. |
| Sphere midpoint, Brier loss | pass | 0.00023143086937016 | 71 | Sphere brier. N=573, baseline 0.2471478151, candidate 0.2469163842. |
| Sphere midpoint, log loss | pass | 0.00041899454426331 | 71 | Sphere log. N=573, baseline 0.6881558643, candidate 0.6877368698. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=573, baseline 0.2471451366, candidate 0.2468915345. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=573, baseline 0.6881558643, candidate 0.6877368698. Score 0.00041899454426331. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24012

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24010](#phase-24010) · [Earlier phase 21012](../../question_series/browse/motor_overlap.md#phase-21012) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 78 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 78 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 78 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 78 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 78 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 78 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24013

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21013](../../question_series/browse/motor_enrichment.md#phase-21013) · [Earlier phase 21013](../../question_series/browse/motor_enrichment.md#phase-21013) (four_pass) · Follow [24014](#phase-24014) / [24015](#phase-24015)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00059660688567955 | 5 | Cross-fitted calibration. N=349, baseline 0.04031015178, candidate 0.03971354489. |
| Evaluation Brier loss | pass | 0.0013008715350576 | 14 | Evaluation. N=651, baseline 0.0731590305, candidate 0.07185815896. |
| Evaluation squared angular loss | fail | -7.3004097350976e-05 | 14 | Evaluation angular loss. N=651, baseline 0.1834969379, candidate 0.183569942. |
| Weakest evaluation block, Brier loss | fail | -0.0021706001829358 | 14 | Four block gains -0.0021706, 0.0008586479, -0.001473967, 0.007074535. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.04031015178, candidate 0.03971354489. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0021706, 0.0008586479, -0.001473967, 0.007074535. Score -0.0021706001829358. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24014 and 24015. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 24014

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24013](#phase-24013) · [Earlier phase 21014](../../question_series/browse/motor_compression.md#phase-21014) (incomplete) · Follow [24016](#phase-24016)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16901408450704 | 14 | Clue absent 12/71, present 0/14; direction -1. |
| Evaluation rate difference | pass | 0.13838242169238 | 31 | Clue absent 56/276, present 2/31; direction -1. |
| Matched evaluation difference | pass | 0.10766045548654 | 297 | Matched 297/307 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10612435717625 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 12/71, present 0/14; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10612435717625. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24016. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24015

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24013](#phase-24013) · [Earlier phase 21015](../../question_series/browse/motor_sphere.md#phase-21015) (mixed) · Follow [24017](#phase-24017)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 87 | Clue absent 0/87, present 0/177; direction +1. |
| Evaluation rate difference | fail | 0 | 58 | Clue absent 0/58, present 0/286; direction +1. |
| Matched evaluation difference | insufficient | — | 65 | Matched 65/344 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.017241379310345 | 58 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/87, present 0/177; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.017241379310345. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24017. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 24016

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24014](#phase-24014) · [Earlier phase 21016](../../question_series/browse/motor_erasure.md#phase-21016) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 14 | Ordinary brier. N=307, baseline 0.1532510138, candidate 0.1532510138. |
| Ordinary midpoint, log loss | fail | 0 | 14 | Ordinary log. N=307, baseline 0.4839513487, candidate 0.4839513487. |
| Sphere midpoint, Brier loss | fail | 0 | 14 | Sphere brier. N=307, baseline 0.1532339602, candidate 0.1532339602. |
| Sphere midpoint, log loss | fail | 0 | 14 | Sphere log. N=307, baseline 0.4837882706, candidate 0.4837882706. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=307, baseline 0.1532510138, candidate 0.1532510138. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=307, baseline 0.4837882706, candidate 0.4837882706. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24017

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24015](#phase-24015) · [Earlier phase 21017](../../question_series/browse/motor_overlap.md#phase-21017) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -1.5814884179817e-06 | 87 | Ordinary brier. N=344, baseline 6.997723544e-06, candidate 8.579211962e-06. |
| Ordinary midpoint, log loss | fail | -0.00033397366816288 | 87 | Ordinary log. N=344, baseline 0.002593582319, candidate 0.002927555987. |
| Sphere midpoint, Brier loss | fail | -1.4210636778451e-06 | 87 | Sphere brier. N=344, baseline 6.595685316e-06, candidate 8.016748994e-06. |
| Sphere midpoint, log loss | fail | -0.00029948919082597 | 87 | Sphere log. N=344, baseline 0.002531567866, candidate 0.002831057056. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=344, baseline 6.997723544e-06, candidate 8.579211962e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=344, baseline 0.002531567866, candidate 0.002831057056. Score -0.00029948919082597. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24018

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21018](../../question_series/browse/motor_enrichment.md#phase-21018) · [Earlier phase 21018](../../question_series/browse/motor_enrichment.md#phase-21018) (four_fail) · Follow [24019](#phase-24019) / [24020](#phase-24020)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0014262390725922 | 5 | Cross-fitted calibration. N=349, baseline 0.2252407259, candidate 0.226666965. |
| Evaluation Brier loss | fail | -0.0025083303661455 | 14 | Evaluation. N=651, baseline 0.2446705321, candidate 0.2471788625. |
| Evaluation squared angular loss | fail | -0.0037007070389784 | 14 | Evaluation angular loss. N=651, baseline 0.5933577598, candidate 0.5970584669. |
| Weakest evaluation block, Brier loss | fail | -0.0084788277154264 | 14 | Four block gains 0.0008180335, -0.008478828, 0.001721613, -0.004483968. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2252407259, candidate 0.226666965. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0008180335, -0.008478828, 0.001721613, -0.004483968. Score -0.0084788277154264. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24019 and 24020. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24019

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24018](#phase-24018) · [Earlier phase 21019](../../question_series/browse/motor_compression.md#phase-21019) (incomplete) · Follow [24021](#phase-24021)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14788732394366 | 14 | Clue absent 46/71, present 7/14; direction -1. |
| Evaluation rate difference | fail | -0.12307152875175 | 31 | Clue absent 153/276, present 21/31; direction -1. |
| Matched evaluation difference | fail | -0.11231884057971 | 297 | Matched 297/307 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.15532959326788 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 46/71, present 7/14; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.15532959326788. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24021. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24020

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24018](#phase-24018) · [Earlier phase 21020](../../question_series/browse/motor_sphere.md#phase-21020) (mixed) · Follow [24022](#phase-24022)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.046171829339568 | 87 | Clue absent 63/87, present 120/177; direction -1. |
| Evaluation rate difference | fail | 0.0018085362912949 | 58 | Clue absent 36/58, present 177/286; direction -1. |
| Matched evaluation difference | insufficient | — | 65 | Matched 65/344 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.01543284301905 | 58 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 63/87, present 120/177; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.01543284301905. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24022. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 24021

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24019](#phase-24019) · [Earlier phase 21021](../../question_series/browse/motor_erasure.md#phase-21021) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 14 | Ordinary brier. N=307, baseline 0.2512320936, candidate 0.2512320936. |
| Ordinary midpoint, log loss | fail | 0 | 14 | Ordinary log. N=307, baseline 0.6961569328, candidate 0.6961569328. |
| Sphere midpoint, Brier loss | fail | 0 | 14 | Sphere brier. N=307, baseline 0.2512269595, candidate 0.2512269595. |
| Sphere midpoint, log loss | fail | 0 | 14 | Sphere log. N=307, baseline 0.6961472318, candidate 0.6961472318. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=307, baseline 0.2512320936, candidate 0.2512320936. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=307, baseline 0.6961472318, candidate 0.6961472318. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24022

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24020](#phase-24020) · [Earlier phase 21022](../../question_series/browse/motor_overlap.md#phase-21022) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0014444774962178 | 87 | Ordinary brier. N=344, baseline 0.2406536358, candidate 0.2420981133. |
| Ordinary midpoint, log loss | fail | -0.0034170416577719 | 87 | Ordinary log. N=344, baseline 0.6754200582, candidate 0.6788370999. |
| Sphere midpoint, Brier loss | fail | -0.0014505674204858 | 87 | Sphere brier. N=344, baseline 0.2406595375, candidate 0.2421101049. |
| Sphere midpoint, log loss | fail | -0.0034317118537586 | 87 | Sphere log. N=344, baseline 0.6754340301, candidate 0.678865742. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=344, baseline 0.2406536358, candidate 0.2420981133. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=344, baseline 0.6754340301, candidate 0.678865742. Score -0.0034317118537586. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
