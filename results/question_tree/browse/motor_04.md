# Rotary-pump movement · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24023

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21023](../../question_series/browse/motor_enrichment.md#phase-21023) · [Earlier phase 21023](../../question_series/browse/motor_enrichment.md#phase-21023) (incomplete) · Follow [24024](#phase-24024) / [24025](#phase-24025)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 349 cases, minimum required support 2. |
| Evaluation Brier loss | pass | 0.0051300817735872 | 13 | Evaluation. N=651, baseline 0.08385988435, candidate 0.07872980258. |
| Evaluation squared angular loss | pass | 0.017721226408894 | 13 | Evaluation angular loss. N=651, baseline 0.2031405343, candidate 0.1854193079. |
| Weakest evaluation block, Brier loss | fail | -0.0021368411410573 | 13 | Four block gains -0.002136841, 0.002972737, 0.002657509, 0.01448025. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=651, baseline 0.08385988435, candidate 0.07872980258. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.002136841, 0.002972737, 0.002657509, 0.01448025. Score -0.0021368411410573. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24024 and 24025. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 24024

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24023](#phase-24023) · [Earlier phase 21024](../../question_series/browse/motor_compression.md#phase-21024) (incomplete) · Follow [24026](#phase-24026)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24026. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24025

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24023](#phase-24023) · [Earlier phase 21025](../../question_series/browse/motor_sphere.md#phase-21025) (incomplete) · Follow [24027](#phase-24027)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 158 | Clue absent 12/158, present 0/178; direction -1. |
| Evaluation rate difference | pass | 0.16131546430948 | 315 | Clue absent 56/334, present 2/315; direction -1. |
| Matched evaluation difference | fail | 0.080745341614907 | 362 | Matched 362/649 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15814086113487 | 315 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 12/158, present 0/178; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15814086113487. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24027. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 24026

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24024](#phase-24024) · [Earlier phase 21026](../../question_series/browse/motor_erasure.md#phase-21026) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 2 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 2 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a contact state at least ten samples old]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24027

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24025](#phase-24025) · [Earlier phase 21027](../../question_series/browse/motor_overlap.md#phase-21027) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00065411877551173 | 147 | Ordinary brier. N=649, baseline 0.08117684711, candidate 0.08183096588. |
| Ordinary midpoint, log loss | fail | -0.0057528555976892 | 147 | Ordinary log. N=649, baseline 0.2932093249, candidate 0.2989621805. |
| Sphere midpoint, Brier loss | fail | -0.00054674534042447 | 147 | Sphere brier. N=649, baseline 0.08133118379, candidate 0.08187792913. |
| Sphere midpoint, log loss | fail | -0.0045544500351612 | 147 | Sphere log. N=649, baseline 0.2936228454, candidate 0.2981772954. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=649, baseline 0.08117684711, candidate 0.08183096588. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=649, baseline 0.2936228454, candidate 0.2981772954. Score -0.0045544500351612. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24028

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21028](../../question_series/browse/motor_enrichment.md#phase-21028) · [Earlier phase 21028](../../question_series/browse/motor_enrichment.md#phase-21028) (incomplete) · Follow [24029](#phase-24029) / [24030](#phase-24030)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 349 cases, minimum required support 2. |
| Evaluation Brier loss | pass | 0.0019492748357921 | 13 | Evaluation. N=651, baseline 0.2472038913, candidate 0.2452546165. |
| Evaluation squared angular loss | pass | 0.0015722085084879 | 13 | Evaluation angular loss. N=651, baseline 0.5956911491, candidate 0.5941189406. |
| Weakest evaluation block, Brier loss | fail | -1.576116389454e-05 | 13 | Four block gains 0.0005732992, 0.002076564, -1.576116e-05, 0.004961353. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=651, baseline 0.2472038913, candidate 0.2452546165. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a contact state at least ten samples old]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0005732992, 0.002076564, -1.576116e-05, 0.004961353. Score -1.576116389454e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24029 and 24030. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 24029

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24028](#phase-24028) · [Earlier phase 21029](../../question_series/browse/motor_compression.md#phase-21029) (incomplete) · Follow [24031](#phase-24031)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a contact state at least ten samples old], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24031. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24030

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24028](#phase-24028) · [Earlier phase 21030](../../question_series/browse/motor_sphere.md#phase-21030) (incomplete) · Follow [24032](#phase-24032)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.043761088113542 | 89 | Clue absent 57/89, present 169/247; direction +1. |
| Evaluation rate difference | fail | 0.045551432105814 | 310 | Clue absent 177/310, present 209/339; direction +1. |
| Matched evaluation difference | fail | 0.015377020454774 | 649 | Matched 649/649 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.042325625654201 | 310 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 57/89, present 169/247; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a contact state at least ten samples old], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.042325625654201. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24032. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24031

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24029](#phase-24029) · [Earlier phase 21031](../../question_series/browse/motor_erasure.md#phase-21031) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 2 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 2 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [two or more protein contacts]. Third clue [a contact state at least ten samples old]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24032

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24030](#phase-24030) · [Earlier phase 21032](../../question_series/browse/motor_overlap.md#phase-21032) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0017419893411577 | 89 | Ordinary brier. N=649, baseline 0.2458764093, candidate 0.2476183987. |
| Ordinary midpoint, log loss | fail | -0.0039272120367023 | 89 | Ordinary log. N=649, baseline 0.6856782138, candidate 0.6896054259. |
| Sphere midpoint, Brier loss | fail | -0.0017376796944247 | 89 | Sphere brier. N=649, baseline 0.2458849322, candidate 0.2476226119. |
| Sphere midpoint, log loss | fail | -0.0039179153229159 | 89 | Sphere log. N=649, baseline 0.6856971492, candidate 0.6896150645. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [at least one water contact] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=649, baseline 0.2458764093, candidate 0.2476183987. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [two or more protein contacts]. Third clue [a contact state at least ten samples old]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=649, baseline 0.6856971492, candidate 0.6896150645. Score -0.0039179153229159. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24033

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21033](../../question_series/browse/motor_enrichment.md#phase-21033) · [Earlier phase 21033](../../question_series/browse/motor_enrichment.md#phase-21033) (four_fail) · Follow [24034](#phase-24034) / [24035](#phase-24035)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, 0.002016434, 0.002390107, 0.008623188. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one water contact]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.002016434, 0.002390107, 0.008623188. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24034 and 24035. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24034

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24033](#phase-24033) · [Earlier phase 21034](../../question_series/browse/motor_compression.md#phase-21034) (four_fail) · Follow [24036](#phase-24036)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 0/4, present 0/14; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 2/31; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/34 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/4, present 0/14; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24036. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24035

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24033](#phase-24033) · [Earlier phase 21035](../../question_series/browse/motor_sphere.md#phase-21035) (mixed) · Follow [24037](#phase-24037)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.059113300492611 | 128 | Clue absent 0/128, present 12/203; direction +1. |
| Evaluation rate difference | pass | 0.15512465373961 | 256 | Clue absent 0/256, present 56/361; direction +1. |
| Matched evaluation difference | insufficient | — | 39 | Matched 39/617 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15121840373961 | 256 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/128, present 12/203; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15121840373961. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24037. |

Ordinary decision code 16. Equivalent UAD sphere point (0.14035087719298, 0.98245614035088, -0.12280701754386).

## Phase 24036

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24034](#phase-24034) · [Earlier phase 21036](../../question_series/browse/motor_erasure.md#phase-21036) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 34 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 34 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 34 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 34 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 34 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 34 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24037

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24035](#phase-24035) · [Earlier phase 21037](../../question_series/browse/motor_overlap.md#phase-21037) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00067684844198063 | 128 | Ordinary brier. N=617, baseline 0.08339345455, candidate 0.08271660611. |
| Ordinary midpoint, log loss | pass | 0.0072774946073368 | 128 | Ordinary log. N=617, baseline 0.3066604836, candidate 0.299382989. |
| Sphere midpoint, Brier loss | pass | 0.00061908892304909 | 128 | Sphere brier. N=617, baseline 0.08341167044, candidate 0.08279258151. |
| Sphere midpoint, log loss | pass | 0.0070072348215491 | 128 | Sphere log. N=617, baseline 0.3057571017, candidate 0.2987498669. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=617, baseline 0.08339345455, candidate 0.08271660611. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=617, baseline 0.3057571017, candidate 0.2987498669. Score 0.0070072348215491. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24038

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21038](../../question_series/browse/motor_enrichment.md#phase-21038) · [Earlier phase 21038](../../question_series/browse/motor_enrichment.md#phase-21038) (mixed) · Follow [24039](#phase-24039) / [24040](#phase-24040)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, -0.0004697145, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [water fraction q of at least one half]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, -0.0004697145, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24039 and 24040. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24039

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24038](#phase-24038) · [Earlier phase 21039](../../question_series/browse/motor_compression.md#phase-21039) (four_pass) · Follow [24041](#phase-24041)

**Conclusion** · Supported — Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 4/4, present 7/14; direction -1. |
| Evaluation rate difference | pass | 0.1025641025641 | 13 | Clue absent 10/13, present 14/21; direction -1. |
| Matched evaluation difference | fail | 0.033333333333333 | 31 | Matched 31/34 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.025641025641026 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 10/13, present 14/21; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.025641025641026. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24041. |

Ordinary decision code 63. Equivalent UAD sphere point (0.99115044247788, 0, -0.13274336283186).

## Phase 24040

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24038](#phase-24038) · [Earlier phase 21040](../../question_series/browse/motor_sphere.md#phase-21040) (mixed) · Follow [24042](#phase-24042)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.011611721611722 | 156 | Clue absent 107/156, present 118/175; direction -1. |
| Evaluation rate difference | fail | 0.049959624293425 | 276 | Clue absent 170/276, present 193/341; direction -1. |
| Matched evaluation difference | fail | -0.065982404692082 | 359 | Matched 359/617 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.046336435887628 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 107/156, present 118/175; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.046336435887628. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24042. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24041

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24039](#phase-24039) · [Earlier phase 21041](../../question_series/browse/motor_erasure.md#phase-21041) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 34 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 34 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 34 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 34 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 34 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 34 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24042

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24040](#phase-24040) · [Earlier phase 21042](../../question_series/browse/motor_overlap.md#phase-21042) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.37628777048e-05 | 114 | Ordinary brier. N=617, baseline 0.2502512337, candidate 0.2502074708. |
| Ordinary midpoint, log loss | pass | 6.3605907392961e-05 | 114 | Ordinary log. N=617, baseline 0.6951672945, candidate 0.6951036886. |
| Sphere midpoint, Brier loss | pass | 3.5233833436954e-05 | 114 | Sphere brier. N=617, baseline 0.250251851, candidate 0.2502166171. |
| Sphere midpoint, log loss | pass | 4.3770870449822e-05 | 114 | Sphere log. N=617, baseline 0.6951687082, candidate 0.6951249374. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [two or more protein contacts] with [a contact state at least ten samples old] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=617, baseline 0.2502512337, candidate 0.2502074708. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=617, baseline 0.6951687082, candidate 0.6951249374. Score 4.3770870449822e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24043

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21043](../../question_series/browse/motor_enrichment.md#phase-21043) · [Earlier phase 21043](../../question_series/browse/motor_enrichment.md#phase-21043) (incomplete) · Follow [24044](#phase-24044) / [24045](#phase-24045)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00061377887027651 | 46 | Cross-fitted calibration. N=349, baseline 0.03531703777, candidate 0.0347032589. |
| Evaluation Brier loss | pass | 0.0027349599826894 | 77 | Evaluation. N=651, baseline 0.08144677609, candidate 0.07871181611. |
| Evaluation squared angular loss | pass | 0.0046449410075567 | 77 | Evaluation angular loss. N=651, baseline 0.1907116874, candidate 0.1860667464. |
| Weakest evaluation block, Brier loss | fail | -0.0011667381803809 | 77 | Four block gains -0.001166738, 0.001530593, 0.0007979302, 0.008480918. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03531703777, candidate 0.0347032589. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001166738, 0.001530593, 0.0007979302, 0.008480918. Score -0.0011667381803809. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24044 and 24045. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24044

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24043](#phase-24043) · [Earlier phase 21044](../../question_series/browse/motor_compression.md#phase-21044) (incomplete) · Follow [24046](#phase-24046)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24046. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24045

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24043](#phase-24043) · [Earlier phase 21045](../../question_series/browse/motor_sphere.md#phase-21045) (mixed) · Follow [24047](#phase-24047)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 77 | Clue absent 12/158, present 0/77; direction -1. |
| Evaluation rate difference | pass | 0.14266467065868 | 80 | Clue absent 56/334, present 2/80; direction -1. |
| Matched evaluation difference | fail | 0.096236099230111 | 362 | Matched 362/414 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13016467065868 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 12/158, present 0/77; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13016467065868. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24047. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 24046

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24044](#phase-24044) · [Earlier phase 21046](../../question_series/browse/motor_erasure.md#phase-21046) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 114 | Ordinary brier. N=237, baseline 1.890359168e-05, candidate 1.890359168e-05. |
| Ordinary midpoint, log loss | fail | 0 | 114 | Ordinary log. N=237, baseline 0.004357305369, candidate 0.004357305369. |
| Sphere midpoint, Brier loss | fail | 0 | 114 | Sphere brier. N=237, baseline 1.890359168e-05, candidate 1.890359168e-05. |
| Sphere midpoint, log loss | fail | 0 | 114 | Sphere log. N=237, baseline 0.004357305369, candidate 0.004357305369. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=237, baseline 1.890359168e-05, candidate 1.890359168e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=237, baseline 0.004357305369, candidate 0.004357305369. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24047

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24045](#phase-24045) · [Earlier phase 21047](../../question_series/browse/motor_overlap.md#phase-21047) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0015859146689246 | 31 | Ordinary brier. N=414, baseline 0.125673563, candidate 0.1272594777. |
| Ordinary midpoint, log loss | fail | -0.014008028871107 | 31 | Ordinary log. N=414, baseline 0.4364618278, candidate 0.4504698567. |
| Sphere midpoint, Brier loss | fail | -0.0014944946396586 | 31 | Sphere brier. N=414, baseline 0.1257662162, candidate 0.1272607108. |
| Sphere midpoint, log loss | fail | -0.013239011348831 | 31 | Sphere log. N=414, baseline 0.4371771903, candidate 0.4504162017. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=414, baseline 0.125673563, candidate 0.1272594777. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=414, baseline 0.4371771903, candidate 0.4504162017. Score -0.013239011348831. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24048

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21048](../../question_series/browse/motor_enrichment.md#phase-21048) · [Earlier phase 21048](../../question_series/browse/motor_enrichment.md#phase-21048) (incomplete) · Follow [24049](#phase-24049) / [24050](#phase-24050)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0012745658431673 | 46 | Cross-fitted calibration. N=349, baseline 0.2313647312, candidate 0.232639297. |
| Evaluation Brier loss | fail | -0.0036444748265388 | 77 | Evaluation. N=651, baseline 0.2476833683, candidate 0.2513278431. |
| Evaluation squared angular loss | fail | -0.004114433178673 | 77 | Evaluation angular loss. N=651, baseline 0.5952498898, candidate 0.599364323. |
| Weakest evaluation block, Brier loss | fail | -0.008552852019973 | 77 | Four block gains 0.001635525, -0.008552852, -0.001891555, -0.004992397. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2313647312, candidate 0.232639297. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001635525, -0.008552852, -0.001891555, -0.004992397. Score -0.008552852019973. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24049 and 24050. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24049

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24048](#phase-24048) · [Earlier phase 21049](../../question_series/browse/motor_compression.md#phase-21049) (incomplete) · Follow [24051](#phase-24051)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24051. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24050

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24048](#phase-24048) · [Earlier phase 21050](../../question_series/browse/motor_sphere.md#phase-21050) (mixed) · Follow [24052](#phase-24052)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.092470820318922 | 77 | Clue absent 109/158, present 46/77; direction -1. |
| Evaluation rate difference | fail | -0.084131736526946 | 80 | Clue absent 189/334, present 52/80; direction -1. |
| Matched evaluation difference | fail | -0.076988879384089 | 362 | Matched 362/414 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.096631736526946 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 109/158, present 46/77; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.096631736526946. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24052. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24051

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24049](#phase-24049) · [Earlier phase 21051](../../question_series/browse/motor_erasure.md#phase-21051) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 114 | Ordinary brier. N=237, baseline 0.2451223948, candidate 0.2451223948. |
| Ordinary midpoint, log loss | fail | 0 | 114 | Ordinary log. N=237, baseline 0.685697209, candidate 0.685697209. |
| Sphere midpoint, Brier loss | fail | 0 | 114 | Sphere brier. N=237, baseline 0.2451223948, candidate 0.2451223948. |
| Sphere midpoint, log loss | fail | 0 | 114 | Sphere log. N=237, baseline 0.685697209, candidate 0.685697209. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=237, baseline 0.2451223948, candidate 0.2451223948. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=237, baseline 0.685697209, candidate 0.685697209. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24052

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24050](#phase-24050) · [Earlier phase 21052](../../question_series/browse/motor_overlap.md#phase-21052) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0023750072503526 | 46 | Ordinary brier. N=414, baseline 0.2516457679, candidate 0.2492707606. |
| Ordinary midpoint, log loss | pass | 0.0053377173763225 | 46 | Ordinary log. N=414, baseline 0.6979175998, candidate 0.6925798824. |
| Sphere midpoint, Brier loss | pass | 0.002387928603921 | 46 | Sphere brier. N=414, baseline 0.2516587256, candidate 0.249270797. |
| Sphere midpoint, log loss | pass | 0.0053674301339411 | 46 | Sphere log. N=414, baseline 0.6979473936, candidate 0.6925799635. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=414, baseline 0.2516457679, candidate 0.2492707606. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=414, baseline 0.6979473936, candidate 0.6925799635. Score 0.0053674301339411. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24053

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21053](../../question_series/browse/motor_enrichment.md#phase-21053) · [Earlier phase 21053](../../question_series/browse/motor_enrichment.md#phase-21053) (incomplete) · Follow [24054](#phase-24054) / [24055](#phase-24055)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00057024615138534 | 16 | Cross-fitted calibration. N=349, baseline 0.03531141853, candidate 0.03474117238. |
| Evaluation Brier loss | pass | 0.0013379535471134 | 35 | Evaluation. N=651, baseline 0.08000833534, candidate 0.0786703818. |
| Evaluation squared angular loss | pass | 0.0017331334349451 | 35 | Evaluation angular loss. N=651, baseline 0.1872892123, candidate 0.1855560788. |
| Weakest evaluation block, Brier loss | fail | -0.00048104666584028 | 35 | Four block gains -0.0004810467, 0.0008961828, -0.0002298096, 0.00466664. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03531141853, candidate 0.03474117238. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0004810467, 0.0008961828, -0.0002298096, 0.00466664. Score -0.00048104666584028. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24054 and 24055. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24054

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24053](#phase-24053) · [Earlier phase 21054](../../question_series/browse/motor_compression.md#phase-21054) (incomplete) · Follow [24056](#phase-24056)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24056. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24055

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24053](#phase-24053) · [Earlier phase 21055](../../question_series/browse/motor_sphere.md#phase-21055) (mixed) · Follow [24057](#phase-24057)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 35 | Clue absent 12/158, present 0/35; direction -1. |
| Evaluation rate difference | pass | 0.1188841828538 | 41 | Clue absent 56/334, present 2/41; direction -1. |
| Matched evaluation difference | pass | 0.11503309171131 | 372 | Matched 372/375 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.094493938951366 | 41 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 12/158, present 0/35; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.094493938951366. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24057. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24056

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24054](#phase-24054) · [Earlier phase 21056](../../question_series/browse/motor_erasure.md#phase-21056) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.9761999323887e-06 | 28 | Ordinary brier. N=276, baseline 1.014239929e-05, candidate 1.911859922e-05. |
| Ordinary midpoint, log loss | fail | -0.00083439868271681 | 28 | Ordinary log. N=276, baseline 0.003189795368, candidate 0.004024194051. |
| Sphere midpoint, Brier loss | fail | -7.0047765027165e-06 | 28 | Sphere brier. N=276, baseline 1.014239929e-05, candidate 1.714717579e-05. |
| Sphere midpoint, log loss | fail | -0.00072491244898688 | 28 | Sphere log. N=276, baseline 0.003189795368, candidate 0.003914707817. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=276, baseline 1.014239929e-05, candidate 1.911859922e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=276, baseline 0.003189795368, candidate 0.003914707817. Score -0.00072491244898688. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24057

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24055](#phase-24055) · [Earlier phase 21057](../../question_series/browse/motor_overlap.md#phase-21057) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 375 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 375 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 375 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 375 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 375 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 375 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24058

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21058](../../question_series/browse/motor_enrichment.md#phase-21058) · [Earlier phase 21058](../../question_series/browse/motor_enrichment.md#phase-21058) (incomplete) · Follow [24059](#phase-24059) / [24060](#phase-24060)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0020927156198297 | 16 | Cross-fitted calibration. N=349, baseline 0.2307172894, candidate 0.232810005. |
| Evaluation Brier loss | fail | -0.0032322758934424 | 35 | Evaluation. N=651, baseline 0.2472895664, candidate 0.2505218422. |
| Evaluation squared angular loss | fail | -0.0039571384469766 | 35 | Evaluation angular loss. N=651, baseline 0.5953003085, candidate 0.5992574469. |
| Weakest evaluation block, Brier loss | fail | -0.0068993288496876 | 35 | Four block gains 0.0001008601, -0.006899329, -0.001374989, -0.004456061. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2307172894, candidate 0.232810005. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0001008601, -0.006899329, -0.001374989, -0.004456061. Score -0.0068993288496876. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24059 and 24060. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24059

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24058](#phase-24058) · [Earlier phase 21059](../../question_series/browse/motor_compression.md#phase-21059) (incomplete) · Follow [24061](#phase-24061)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24061. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24060

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24058](#phase-24058) · [Earlier phase 21060](../../question_series/browse/motor_sphere.md#phase-21060) (mixed) · Follow [24062](#phase-24062)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11844484629295 | 35 | Clue absent 109/158, present 20/35; direction -1. |
| Evaluation rate difference | fail | -0.11705856579524 | 41 | Clue absent 189/334, present 28/41; direction -1. |
| Matched evaluation difference | fail | -0.092026473369051 | 372 | Matched 372/375 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14144880969768 | 41 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 109/158, present 20/35; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14144880969768. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24062. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24061

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24059](#phase-24059) · [Earlier phase 21061](../../question_series/browse/motor_erasure.md#phase-21061) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.0122819917499e-05 | 28 | Ordinary brier. N=276, baseline 0.2412869441, candidate 0.2412468212. |
| Ordinary midpoint, log loss | pass | 8.3752590529285e-05 | 28 | Ordinary log. N=276, baseline 0.6765988957, candidate 0.6765151431. |
| Sphere midpoint, Brier loss | pass | 3.8055473254583e-05 | 28 | Sphere brier. N=276, baseline 0.2412869441, candidate 0.2412488886. |
| Sphere midpoint, log loss | pass | 7.889525652871e-05 | 28 | Sphere log. N=276, baseline 0.6765988957, candidate 0.6765200004. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=276, baseline 0.2412869441, candidate 0.2412468212. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=276, baseline 0.6765988957, candidate 0.6765200004. Score 7.889525652871e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24062

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24060](#phase-24060) · [Earlier phase 21062](../../question_series/browse/motor_overlap.md#phase-21062) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 375 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 375 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 375 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 375 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 375 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 375 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24063

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21063](../../question_series/browse/motor_enrichment.md#phase-21063) · [Earlier phase 21063](../../question_series/browse/motor_enrichment.md#phase-21063) (incomplete) · Follow [24064](#phase-24064) / [24065](#phase-24065)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00034751528191893 | 40 | Cross-fitted calibration. N=349, baseline 0.0350462984, candidate 0.03469878312. |
| Evaluation Brier loss | pass | 0.0022873080236656 | 63 | Evaluation. N=651, baseline 0.08099020344, candidate 0.07870289542. |
| Evaluation squared angular loss | pass | 0.0032539235941913 | 63 | Evaluation angular loss. N=651, baseline 0.1891255857, candidate 0.1858716621. |
| Weakest evaluation block, Brier loss | fail | -0.00094497604156516 | 63 | Four block gains -0.000944976, 0.001312799, 0.0003643923, 0.007386963. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.0350462984, candidate 0.03469878312. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.000944976, 0.001312799, 0.0003643923, 0.007386963. Score -0.00094497604156516. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24064 and 24065. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24064

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24063](#phase-24063) · [Earlier phase 21064](../../question_series/browse/motor_compression.md#phase-21064) (incomplete) · Follow [24066](#phase-24066)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24066. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24065

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24063](#phase-24063) · [Earlier phase 21065](../../question_series/browse/motor_sphere.md#phase-21065) (mixed) · Follow [24067](#phase-24067)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 63 | Clue absent 12/158, present 0/63; direction -1. |
| Evaluation rate difference | pass | 0.13487778541278 | 61 | Clue absent 56/334, present 2/61; direction -1. |
| Matched evaluation difference | fail | 0.096236099230111 | 362 | Matched 362/395 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11848434278983 | 61 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 12/158, present 0/63; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11848434278983. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24067. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 24066

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24064](#phase-24064) · [Earlier phase 21066](../../question_series/browse/motor_erasure.md#phase-21066) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 128 | Ordinary brier. N=256, baseline 1.502313563e-05, candidate 1.502313563e-05. |
| Ordinary midpoint, log loss | fail | 0 | 128 | Ordinary log. N=256, baseline 0.003883500026, candidate 0.003883500026. |
| Sphere midpoint, Brier loss | fail | 0 | 128 | Sphere brier. N=256, baseline 1.502313563e-05, candidate 1.502313563e-05. |
| Sphere midpoint, log loss | fail | 0 | 128 | Sphere log. N=256, baseline 0.003883500026, candidate 0.003883500026. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=256, baseline 1.502313563e-05, candidate 1.502313563e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=256, baseline 0.003883500026, candidate 0.003883500026. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24067

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24065](#phase-24065) · [Earlier phase 21067](../../question_series/browse/motor_overlap.md#phase-21067) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010401391137214 | 32 | Ordinary brier. N=395, baseline 0.1313894531, candidate 0.1324295922. |
| Ordinary midpoint, log loss | fail | -0.0083963707965909 | 32 | Ordinary log. N=395, baseline 0.453688292, candidate 0.4620846627. |
| Sphere midpoint, Brier loss | fail | -0.00095895260925177 | 32 | Sphere brier. N=395, baseline 0.1314683406, candidate 0.1324272933. |
| Sphere midpoint, log loss | fail | -0.0075746943181348 | 32 | Sphere log. N=395, baseline 0.454374318, candidate 0.4619490123. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=395, baseline 0.1313894531, candidate 0.1324295922. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=395, baseline 0.454374318, candidate 0.4619490123. Score -0.0075746943181348. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24068

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21068](../../question_series/browse/motor_enrichment.md#phase-21068) · [Earlier phase 21068](../../question_series/browse/motor_enrichment.md#phase-21068) (incomplete) · Follow [24069](#phase-24069) / [24070](#phase-24070)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0011346084953185 | 19 | Cross-fitted calibration. N=349, baseline 0.2318822299, candidate 0.2330168384. |
| Evaluation Brier loss | pass | 0.00065220982547765 | 32 | Evaluation. N=651, baseline 0.2475038908, candidate 0.2468516809. |
| Evaluation squared angular loss | pass | 0.00050048217001308 | 32 | Evaluation angular loss. N=651, baseline 0.5955859009, candidate 0.5950854187. |
| Weakest evaluation block, Brier loss | fail | -0.0043489620654925 | 32 | Four block gains -0.004348962, 0.003581666, 0.0001729673, 0.002030022. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2318822299, candidate 0.2330168384. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [water fraction q of at least one half]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004348962, 0.003581666, 0.0001729673, 0.002030022. Score -0.0043489620654925. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24069 and 24070. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24069

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24068](#phase-24068) · [Earlier phase 21069](../../question_series/browse/motor_compression.md#phase-21069) (incomplete) · Follow [24071](#phase-24071)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24071. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24070

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24068](#phase-24068) · [Earlier phase 21070](../../question_series/browse/motor_sphere.md#phase-21070) (mixed) · Follow [24072](#phase-24072)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.088624338624339 | 32 | Clue absent 24/32, present 125/189; direction -1. |
| Evaluation rate difference | fail | 0.034237401640717 | 33 | Clue absent 20/33, present 207/362; direction -1. |
| Matched evaluation difference | insufficient | — | 56 | Matched 56/395 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0039343713376863 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 24/32, present 125/189; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0039343713376863. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24072. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 24071

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24069](#phase-24069) · [Earlier phase 21071](../../question_series/browse/motor_erasure.md#phase-21071) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 128 | Ordinary brier. N=256, baseline 0.2372153116, candidate 0.2372153116. |
| Ordinary midpoint, log loss | fail | 0 | 128 | Ordinary log. N=256, baseline 0.6679031233, candidate 0.6679031233. |
| Sphere midpoint, Brier loss | fail | 0 | 128 | Sphere brier. N=256, baseline 0.2372153116, candidate 0.2372153116. |
| Sphere midpoint, log loss | fail | 0 | 128 | Sphere log. N=256, baseline 0.6679031233, candidate 0.6679031233. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=256, baseline 0.2372153116, candidate 0.2372153116. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [two or more protein contacts]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=256, baseline 0.6679031233, candidate 0.6679031233. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24072

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24070](#phase-24070) · [Earlier phase 21072](../../question_series/browse/motor_overlap.md#phase-21072) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00069224568802523 | 17 | Ordinary brier. N=395, baseline 0.2534969273, candidate 0.2528046816. |
| Ordinary midpoint, log loss | pass | 0.0016294263977483 | 17 | Ordinary log. N=395, baseline 0.7017009923, candidate 0.7000715659. |
| Sphere midpoint, Brier loss | pass | 0.00070665740311598 | 17 | Sphere brier. N=395, baseline 0.2535099268, candidate 0.2528032694. |
| Sphere midpoint, log loss | pass | 0.0016650679093124 | 17 | Sphere log. N=395, baseline 0.7017319869, candidate 0.700066919. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · [a contact state at least ten samples old] with [at least one water contact] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=395, baseline 0.2534969273, candidate 0.2528046816. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=395, baseline 0.7017319869, candidate 0.700066919. Score 0.0016650679093124. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
