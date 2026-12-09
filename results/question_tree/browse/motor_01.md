# Rotary-pump movement · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23873

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20873](../../question_series/browse/motor_enrichment.md#phase-20873) · [Earlier phase 20873](../../question_series/browse/motor_enrichment.md#phase-20873) (four_fail) · Follow [23874](#phase-23874) / [23875](#phase-23875)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 349 cases, minimum required support 2. |
| Evaluation Brier loss | pass | 0.0061746101508661 | 13 | Evaluation. N=651, baseline 0.08173690787, candidate 0.07556229772. |
| Evaluation squared angular loss | pass | 0.01825611556778 | 13 | Evaluation angular loss. N=651, baseline 0.2034766175, candidate 0.1852205019. |
| Weakest evaluation block, Brier loss | fail | -0.0047005200363341 | 13 | Four block gains -0.00470052, 0.003016128, 0.004827523, 0.01745515. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=651, baseline 0.08173690787, candidate 0.07556229772. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a motor angle of at least 25°]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00470052, 0.003016128, 0.004827523, 0.01745515. Score -0.0047005200363341. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23874 and 23875. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 23874

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23873](#phase-23873) · [Earlier phase 20874](../../question_series/browse/motor_compression.md#phase-20874) (incomplete) · Follow [23876](#phase-23876)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 13 | Clue absent 0/13, present 0/119; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 0/83; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/85 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/13, present 0/119; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23876. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 23875

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23873](#phase-23873) · [Earlier phase 20875](../../question_series/browse/motor_sphere.md#phase-20875) (mixed) · Follow [23877](#phase-23877)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10714285714286 | 105 | Clue absent 0/105, present 12/112; direction +1. |
| Evaluation rate difference | pass | 0.17682926829268 | 238 | Clue absent 0/238, present 58/328; direction +1. |
| Matched evaluation difference | insufficient | — | 269 | Matched 269/566 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17262758762041 | 238 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/105, present 12/112; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a motor angle of at least 25°], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17262758762041. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23877. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 23876

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23874](#phase-23874) · [Earlier phase 20876](../../question_series/browse/motor_erasure.md#phase-20876) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -1.5323121277111e-05 | 13 | Ordinary brier. N=85, baseline 2.450179922e-05, candidate 3.98249205e-05. |
| Ordinary midpoint, log loss | fail | -0.0014023354017123 | 13 | Ordinary log. N=85, baseline 0.004346513468, candidate 0.005748848869. |
| Sphere midpoint, Brier loss | fail | -1.2944554915213e-05 | 13 | Sphere brier. N=85, baseline 2.113575404e-05, candidate 3.408030896e-05. |
| Sphere midpoint, log loss | fail | -0.0012013024696967 | 13 | Sphere log. N=85, baseline 0.004247908598, candidate 0.005449211068. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=85, baseline 2.450179922e-05, candidate 3.98249205e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=85, baseline 0.004247908598, candidate 0.005449211068. Score -0.0012013024696967. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23877

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23875](#phase-23875) · [Earlier phase 20877](../../question_series/browse/motor_overlap.md#phase-20877) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0033580808718878 | 41 | Ordinary brier. N=566, baseline 0.08975398149, candidate 0.08639590061. |
| Ordinary midpoint, log loss | pass | 0.019416197489549 | 41 | Ordinary log. N=566, baseline 0.3089430703, candidate 0.2895268728. |
| Sphere midpoint, Brier loss | pass | 0.0029574011777432 | 41 | Sphere brier. N=566, baseline 0.08980445115, candidate 0.08684704997. |
| Sphere midpoint, log loss | pass | 0.017683130160521 | 41 | Sphere log. N=566, baseline 0.3072791057, candidate 0.2895959755. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=566, baseline 0.08975398149, candidate 0.08639590061. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [two or more protein contacts]. Third clue [a motor angle of at least 25°]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=566, baseline 0.3072791057, candidate 0.2895959755. Score 0.017683130160521. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23878

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20878](../../question_series/browse/motor_enrichment.md#phase-20878) · [Earlier phase 20878](../../question_series/browse/motor_enrichment.md#phase-20878) (mixed) · Follow [23879](#phase-23879) / [23880](#phase-23880)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00022582465333357 | 25 | Cross-fitted calibration. N=349, baseline 0.2302033416, candidate 0.2304291663. |
| Evaluation Brier loss | pass | 0.0015015035108769 | 45 | Evaluation. N=651, baseline 0.2465255755, candidate 0.245024072. |
| Evaluation squared angular loss | pass | 0.0019205189948439 | 45 | Evaluation angular loss. N=651, baseline 0.5955439746, candidate 0.5936234556. |
| Weakest evaluation block, Brier loss | fail | -0.0012811018136564 | 45 | Four block gains 0.005279526, -0.001281102, -0.0004559637, 0.003551225. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2302033416, candidate 0.2304291663. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005279526, -0.001281102, -0.0004559637, 0.003551225. Score -0.0012811018136564. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23879 and 23880. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23879

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23878](#phase-23878) · [Earlier phase 20879](../../question_series/browse/motor_compression.md#phase-20879) (incomplete) · Follow [23881](#phase-23881)

**Conclusion** · Supported — Evaluation rate difference. Failed — Calibration rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.079693486590038 | 45 | Clue absent 63/87, present 29/45; direction -1. |
| Evaluation rate difference | pass | 0.1021711366539 | 27 | Clue absent 36/58, present 14/27; direction -1. |
| Matched evaluation difference | fail | 0.049261083743842 | 65 | Matched 65/85 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.065134099616858 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference. Failed — Calibration rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 63/87, present 29/45; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.065134099616858. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23881. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 23880

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23878](#phase-23878) · [Earlier phase 20880](../../question_series/browse/motor_sphere.md#phase-20880) (mixed) · Follow [23882](#phase-23882)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.023345552768667 | 71 | Clue absent 46/71, present 98/146; direction +1. |
| Evaluation rate difference | fail | 0.080134932533733 | 276 | Clue absent 153/276, present 184/290; direction +1. |
| Matched evaluation difference | pass | 0.11231884057971 | 297 | Matched 297/566 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.076511744127936 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 46/71, present 98/146; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.076511744127936. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23882. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 23881

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23879](#phase-23879) · [Earlier phase 20881](../../question_series/browse/motor_erasure.md#phase-20881) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0015944507955833 | 28 | Ordinary brier. N=85, baseline 0.2523535203, candidate 0.2539479711. |
| Ordinary midpoint, log loss | fail | -0.0035792230911856 | 28 | Ordinary log. N=85, baseline 0.7001922076, candidate 0.7037714307. |
| Sphere midpoint, Brier loss | fail | -0.0015592926469284 | 28 | Sphere brier. N=85, baseline 0.2523904958, candidate 0.2539497884. |
| Sphere midpoint, log loss | fail | -0.0034984138959262 | 28 | Sphere log. N=85, baseline 0.7002773415, candidate 0.7037757554. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=85, baseline 0.2523535203, candidate 0.2539479711. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=85, baseline 0.7002773415, candidate 0.7037757554. Score -0.0034984138959262. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23882

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23880](#phase-23880) · [Earlier phase 20882](../../question_series/browse/motor_overlap.md#phase-20882) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0007356295122041 | 71 | Ordinary brier. N=566, baseline 0.2446924287, candidate 0.2439567991. |
| Ordinary midpoint, log loss | pass | 0.0015898823626936 | 71 | Ordinary log. N=566, baseline 0.6830458913, candidate 0.6814560089. |
| Sphere midpoint, Brier loss | pass | 0.00072472830269218 | 71 | Sphere brier. N=566, baseline 0.2446949966, candidate 0.2439702683. |
| Sphere midpoint, log loss | pass | 0.0015659731896233 | 71 | Sphere log. N=566, baseline 0.6830515743, candidate 0.6814856011. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=566, baseline 0.2446924287, candidate 0.2439567991. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=566, baseline 0.6830515743, candidate 0.6814856011. Score 0.0015659731896233. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23883

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20883](../../question_series/browse/motor_enrichment.md#phase-20883) · [Earlier phase 20883](../../question_series/browse/motor_enrichment.md#phase-20883) (incomplete) · Follow [23884](#phase-23884) / [23885](#phase-23885)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00057301018823289 | 24 | Cross-fitted calibration. N=349, baseline 0.03528746672, candidate 0.03471445654. |
| Evaluation Brier loss | pass | 0.0017723635065832 | 46 | Evaluation. N=651, baseline 0.08046070675, candidate 0.07868834324. |
| Evaluation squared angular loss | pass | 0.0029019803141691 | 46 | Evaluation angular loss. N=651, baseline 0.1886634368, candidate 0.1857614564. |
| Weakest evaluation block, Brier loss | fail | -0.00060391313682374 | 46 | Four block gains -0.0006039131, 0.001062244, 0.0001077732, 0.005799199. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03528746672, candidate 0.03471445654. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0006039131, 0.001062244, 0.0001077732, 0.005799199. Score -0.00060391313682374. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23884 and 23885. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23884

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23883](#phase-23883) · [Earlier phase 20884](../../question_series/browse/motor_compression.md#phase-20884) (incomplete) · Follow [23886](#phase-23886)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 46 | Clue absent 12/158, present 0/46; direction -1. |
| Evaluation rate difference | pass | 0.1319503849444 | 56 | Clue absent 56/334, present 2/56; direction -1. |
| Matched evaluation difference | fail | 0.080745341614907 | 362 | Matched 362/390 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11409324208725 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 12/158, present 0/46; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11409324208725. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23886. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 23885

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23883](#phase-23883) · [Earlier phase 20885](../../question_series/browse/motor_sphere.md#phase-20885) (mixed) · Follow [23887](#phase-23887)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23887. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23886

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23884](#phase-23884) · [Earlier phase 20886](../../question_series/browse/motor_erasure.md#phase-20886) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010844809146946 | 15 | Ordinary brier. N=390, baseline 0.1326628103, candidate 0.1337472912. |
| Ordinary midpoint, log loss | fail | -0.0087200474076944 | 15 | Ordinary log. N=390, baseline 0.455958865, candidate 0.4646789124. |
| Sphere midpoint, Brier loss | fail | -0.0010337309113092 | 15 | Sphere brier. N=390, baseline 0.1327097269, candidate 0.1337434578. |
| Sphere midpoint, log loss | fail | -0.0082736674698092 | 15 | Sphere log. N=390, baseline 0.4563493242, candidate 0.4646229917. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.1326628103, candidate 0.1337472912. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=390, baseline 0.4563493242, candidate 0.4646229917. Score -0.0082736674698092. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23887

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23885](#phase-23885) · [Earlier phase 20887](../../question_series/browse/motor_overlap.md#phase-20887) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 145 | Ordinary brier. N=261, baseline 1.172827923e-05, candidate 1.172827923e-05. |
| Ordinary midpoint, log loss | fail | 0 | 145 | Ordinary log. N=261, baseline 0.003430535097, candidate 0.003430535097. |
| Sphere midpoint, Brier loss | fail | 0 | 145 | Sphere brier. N=261, baseline 1.172827923e-05, candidate 1.172827923e-05. |
| Sphere midpoint, log loss | fail | 0 | 145 | Sphere log. N=261, baseline 0.003430535097, candidate 0.003430535097. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=261, baseline 1.172827923e-05, candidate 1.172827923e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=261, baseline 0.003430535097, candidate 0.003430535097. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23888

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20888](../../question_series/browse/motor_enrichment.md#phase-20888) · [Earlier phase 20888](../../question_series/browse/motor_enrichment.md#phase-20888) (incomplete) · Follow [23889](#phase-23889) / [23890](#phase-23890)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0013239424399679 | 24 | Cross-fitted calibration. N=349, baseline 0.2313163932, candidate 0.2326403357. |
| Evaluation Brier loss | fail | -0.0030094816863934 | 46 | Evaluation. N=651, baseline 0.2468635604, candidate 0.2498730421. |
| Evaluation squared angular loss | fail | -0.0032167703012187 | 46 | Evaluation angular loss. N=651, baseline 0.5945000453, candidate 0.5977168156. |
| Weakest evaluation block, Brier loss | fail | -0.0084909932153702 | 46 | Four block gains 0.005888728, -0.008490993, -0.002090771, -0.005310928. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2313163932, candidate 0.2326403357. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005888728, -0.008490993, -0.002090771, -0.005310928. Score -0.0084909932153702. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23889 and 23890. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23889

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23888](#phase-23888) · [Earlier phase 20889](../../question_series/browse/motor_compression.md#phase-20889) (incomplete) · Follow [23891](#phase-23891)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12465602641717 | 46 | Clue absent 109/158, present 26/46; direction -1. |
| Evaluation rate difference | fail | -0.041274593669803 | 56 | Clue absent 189/334, present 34/56; direction -1. |
| Matched evaluation difference | fail | -0.071923859498822 | 362 | Matched 362/390 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.059131736526946 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 109/158, present 26/46; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.059131736526946. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23891. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23890

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23888](#phase-23888) · [Earlier phase 20890](../../question_series/browse/motor_sphere.md#phase-20890) (mixed) · Follow [23892](#phase-23892)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23892. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23891

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23889](#phase-23889) · [Earlier phase 20891](../../question_series/browse/motor_erasure.md#phase-20891) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0024401231144504 | 14 | Ordinary brier. N=390, baseline 0.254807363, candidate 0.2523672399. |
| Ordinary midpoint, log loss | pass | 0.005542482687672 | 14 | Ordinary log. N=390, baseline 0.7044872493, candidate 0.6989447666. |
| Sphere midpoint, Brier loss | pass | 0.0024561155430309 | 14 | Sphere brier. N=390, baseline 0.2548225399, candidate 0.2523664244. |
| Sphere midpoint, log loss | pass | 0.0055752767718973 | 14 | Sphere log. N=390, baseline 0.7045216794, candidate 0.6989464026. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=390, baseline 0.254807363, candidate 0.2523672399. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a contact state at least ten samples old]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=390, baseline 0.7045216794, candidate 0.6989464026. Score 0.0055752767718973. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23892

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23890](#phase-23890) · [Earlier phase 20892](../../question_series/browse/motor_overlap.md#phase-20892) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 145 | Ordinary brier. N=261, baseline 0.2379949603, candidate 0.2379949603. |
| Ordinary midpoint, log loss | fail | 0 | 145 | Ordinary log. N=261, baseline 0.669997065, candidate 0.669997065. |
| Sphere midpoint, Brier loss | fail | 0 | 145 | Sphere brier. N=261, baseline 0.2379949603, candidate 0.2379949603. |
| Sphere midpoint, log loss | fail | 0 | 145 | Sphere log. N=261, baseline 0.669997065, candidate 0.669997065. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [at least one water contact] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=261, baseline 0.2379949603, candidate 0.2379949603. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=261, baseline 0.669997065, candidate 0.669997065. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23893

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20893](../../question_series/browse/motor_enrichment.md#phase-20893) · [Earlier phase 20893](../../question_series/browse/motor_enrichment.md#phase-20893) (four_fail) · Follow [23894](#phase-23894) / [23895](#phase-23895)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, 5.149624e-05, 9.830344e-05, 0.0005110985. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one water contact]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 5.149624e-05, 9.830344e-05, 0.0005110985. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23894 and 23895. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23894

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23893](#phase-23893) · [Earlier phase 20894](../../question_series/browse/motor_compression.md#phase-20894) (four_fail) · Follow [23896](#phase-23896)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 45 | Clue absent 0/128, present 0/45; direction +1. |
| Evaluation rate difference | fail | 0 | 27 | Clue absent 0/256, present 0/27; direction +1. |
| Matched evaluation difference | insufficient | — | 39 | Matched 39/283 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.00390625 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/128, present 0/45; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.00390625. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23896. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 23895

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23893](#phase-23893) · [Earlier phase 20895](../../question_series/browse/motor_sphere.md#phase-20895) (mixed) · Follow [23897](#phase-23897)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 0/4, present 12/172; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 58/365; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/368 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/4, present 12/172; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23897. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23896

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23894](#phase-23894) · [Earlier phase 20896](../../question_series/browse/motor_erasure.md#phase-20896) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -1.214279354832e-06 | 45 | Ordinary brier. N=283, baseline 1.480739401e-05, candidate 1.602167336e-05. |
| Ordinary midpoint, log loss | fail | -0.00022683014706429 | 45 | Ordinary log. N=283, baseline 0.003715808574, candidate 0.003942638721. |
| Sphere midpoint, Brier loss | fail | -1.2739228448391e-06 | 45 | Sphere brier. N=283, baseline 1.389688852e-05, candidate 1.517081137e-05. |
| Sphere midpoint, log loss | fail | -0.00021541849175997 | 45 | Sphere log. N=283, baseline 0.0036376707, candidate 0.003853089192. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=283, baseline 1.480739401e-05, candidate 1.602167336e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=283, baseline 0.0036376707, candidate 0.003853089192. Score -0.00021541849175997. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23897

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23895](#phase-23895) · [Earlier phase 20897](../../question_series/browse/motor_overlap.md#phase-20897) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 368 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 368 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 368 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 368 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 368 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 368 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23898

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20898](../../question_series/browse/motor_enrichment.md#phase-20898) · [Earlier phase 20898](../../question_series/browse/motor_enrichment.md#phase-20898) (mixed) · Follow [23899](#phase-23899) / [23900](#phase-23900)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 651 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 651 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, -0.002833887, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 349 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [water fraction q of at least one half]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, -0.002833887, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23899 and 23900. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23899

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23898](#phase-23898) · [Earlier phase 20899](../../question_series/browse/motor_compression.md#phase-20899) (four_fail) · Follow [23901](#phase-23901)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15648567119155 | 17 | Clue absent 107/156, present 9/17; direction -1. |
| Evaluation rate difference | fail | 0.044513457556936 | 7 | Clue absent 170/276, present 4/7; direction -1. |
| Matched evaluation difference | insufficient | — | 25 | Matched 25/283 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.098343685300207 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 107/156, present 9/17; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.098343685300207. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23901. |

Ordinary decision code 33. Equivalent UAD sphere point (0.44036697247706, 0.88073394495413, -0.1743119266055).

## Phase 23900

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23898](#phase-23898) · [Earlier phase 20900](../../question_series/browse/motor_sphere.md#phase-20900) (mixed) · Follow [23902](#phase-23902)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 4/4, present 116/172; direction -1. |
| Evaluation rate difference | pass | 0.19739978331528 | 13 | Clue absent 10/13, present 203/355; direction -1. |
| Matched evaluation difference | pass | 0.12816901408451 | 365 | Matched 365/368 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1204767063922 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 10/13, present 203/355; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [water fraction q of at least one half], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1204767063922. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23902. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 23901

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23899](#phase-23899) · [Earlier phase 20901](../../question_series/browse/motor_erasure.md#phase-20901) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.9732366739794e-06 | 17 | Ordinary brier. N=283, baseline 0.2404330685, candidate 0.2404260953. |
| Ordinary midpoint, log loss | pass | 8.0922249630078e-06 | 17 | Ordinary log. N=283, baseline 0.6745797231, candidate 0.6745716309. |
| Sphere midpoint, Brier loss | pass | 5.0075266070926e-06 | 17 | Sphere brier. N=283, baseline 0.2404372924, candidate 0.2404322849. |
| Sphere midpoint, log loss | pass | 3.42718324986e-06 | 17 | Sphere log. N=283, baseline 0.674589088, candidate 0.6745856608. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=283, baseline 0.2404330685, candidate 0.2404260953. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one water contact]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=283, baseline 0.674589088, candidate 0.6745856608. Score 3.42718324986e-06. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23902

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23900](#phase-23900) · [Earlier phase 20902](../../question_series/browse/motor_overlap.md#phase-20902) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 368 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 368 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 368 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 368 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [two or more protein contacts] and [a contact state at least ten samples old]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 368 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least one water contact]. Third clue [water fraction q of at least one half]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 368 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23903

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20903](../../question_series/browse/motor_enrichment.md#phase-20903) · [Earlier phase 20903](../../question_series/browse/motor_enrichment.md#phase-20903) (four_fail) · Follow [23904](#phase-23904) / [23905](#phase-23905)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0011475124458516 | 9 | Cross-fitted calibration. N=349, baseline 0.03669303324, candidate 0.03784054568. |
| Evaluation Brier loss | pass | 0.0071489764891182 | 27 | Evaluation. N=651, baseline 0.08133196225, candidate 0.07418298576. |
| Evaluation squared angular loss | pass | 0.019305835069971 | 27 | Evaluation angular loss. N=651, baseline 0.2029344824, candidate 0.1836286473. |
| Weakest evaluation block, Brier loss | fail | -0.0062333600009151 | 27 | Four block gains -0.00623336, 0.002937353, 0.006365217, 0.02031543. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03669303324, candidate 0.03784054568. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one water contact]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00623336, 0.002937353, 0.006365217, 0.02031543. Score -0.0062333600009151. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23904 and 23905. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23904

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23903](#phase-23903) · [Earlier phase 20904](../../question_series/browse/motor_compression.md#phase-20904) (incomplete) · Follow [23906](#phase-23906)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 27 | Clue absent 0/27, present 0/119; direction +1. |
| Evaluation rate difference | fail | 0 | 21 | Clue absent 0/21, present 0/83; direction +1. |
| Matched evaluation difference | insufficient | — | 39 | Matched 39/104 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.047619047619048 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/27, present 0/119; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.047619047619048. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23906. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 23905

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23903](#phase-23903) · [Earlier phase 20905](../../question_series/browse/motor_sphere.md#phase-20905) (mixed) · Follow [23907](#phase-23907)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12244897959184 | 98 | Clue absent 0/105, present 12/98; direction +1. |
| Evaluation rate difference | pass | 0.18770226537217 | 238 | Clue absent 0/238, present 58/309; direction +1. |
| Matched evaluation difference | insufficient | — | 250 | Matched 250/547 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1835005846999 | 238 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/105, present 12/98; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1835005846999. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23907. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 23906

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23904](#phase-23904) · [Earlier phase 20906](../../question_series/browse/motor_erasure.md#phase-20906) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 7.5111816056418e-06 | 27 | Ordinary brier. N=104, baseline 3.424094058e-05, candidate 2.672975897e-05. |
| Ordinary midpoint, log loss | pass | 4.2047147265713e-05 | 27 | Ordinary log. N=104, baseline 0.005183441549, candidate 0.005141394402. |
| Sphere midpoint, Brier loss | pass | 3.5554171343443e-06 | 27 | Sphere brier. N=104, baseline 2.855138554e-05, candidate 2.49959684e-05. |
| Sphere midpoint, log loss | fail | -9.1428584549206e-05 | 27 | Sphere log. N=104, baseline 0.004889220777, candidate 0.004980649361. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=104, baseline 3.424094058e-05, candidate 2.672975897e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [two or more protein contacts]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=104, baseline 0.004889220777, candidate 0.004980649361. Score -9.1428584549206e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23907

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23905](#phase-23905) · [Earlier phase 20907](../../question_series/browse/motor_overlap.md#phase-20907) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0023640288810934 | 27 | Ordinary brier. N=547, baseline 0.09158840491, candidate 0.08922437603. |
| Ordinary midpoint, log loss | pass | 0.012537947463518 | 27 | Ordinary log. N=547, baseline 0.3107509172, candidate 0.2982129697. |
| Sphere midpoint, Brier loss | pass | 0.0020774557164363 | 27 | Sphere brier. N=547, baseline 0.09167236318, candidate 0.08959490747. |
| Sphere midpoint, log loss | pass | 0.011333915407169 | 27 | Sphere log. N=547, baseline 0.3089355955, candidate 0.2976016801. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=547, baseline 0.09158840491, candidate 0.08922437603. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [two or more protein contacts]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=547, baseline 0.3089355955, candidate 0.2976016801. Score 0.011333915407169. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23908

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20908](../../question_series/browse/motor_enrichment.md#phase-20908) · [Earlier phase 20908](../../question_series/browse/motor_enrichment.md#phase-20908) (mixed) · Follow [23909](#phase-23909) / [23910](#phase-23910)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00017561233630903 | 25 | Cross-fitted calibration. N=349, baseline 0.2291253266, candidate 0.2289497143. |
| Evaluation Brier loss | pass | 0.0017605401844316 | 59 | Evaluation. N=651, baseline 0.2480402603, candidate 0.2462797201. |
| Evaluation squared angular loss | pass | 0.0019420213298923 | 59 | Evaluation angular loss. N=651, baseline 0.5960349065, candidate 0.5940928852. |
| Weakest evaluation block, Brier loss | fail | -0.0026961917414818 | 59 | Four block gains 0.006041604, -0.002696192, -0.001809038, 0.006693699. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2291253266, candidate 0.2289497143. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.006041604, -0.002696192, -0.001809038, 0.006693699. Score -0.0026961917414818. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23909 and 23910. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23909

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23908](#phase-23908) · [Earlier phase 20909](../../question_series/browse/motor_compression.md#phase-20909) (incomplete) · Follow [23911](#phase-23911)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13091759205143 | 59 | Clue absent 63/87, present 35/59; direction -1. |
| Evaluation rate difference | fail | 0.011994002998501 | 46 | Clue absent 36/58, present 28/46; direction -1. |
| Matched evaluation difference | fail | 0.049261083743842 | 65 | Matched 65/104 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0097451274362819 | 46 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 63/87, present 35/59; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0097451274362819. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23911. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23910

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23908](#phase-23908) · [Earlier phase 20910](../../question_series/browse/motor_sphere.md#phase-20910) (mixed) · Follow [23912](#phase-23912)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.049082373026035 | 71 | Clue absent 46/71, present 92/132; direction +1. |
| Evaluation rate difference | fail | 0.072958446975774 | 271 | Clue absent 153/276, present 170/271; direction +1. |
| Matched evaluation difference | pass | 0.11231884057971 | 297 | Matched 297/547 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.069268410075405 | 271 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 46/71, present 92/132; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.069268410075405. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23912. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 23911

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23909](#phase-23909) · [Earlier phase 20911](../../question_series/browse/motor_erasure.md#phase-20911) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -1.2775718153196e-05 | 17 | Ordinary brier. N=104, baseline 0.2400170627, candidate 0.2400298385. |
| Ordinary midpoint, log loss | fail | -3.654566550948e-05 | 17 | Ordinary log. N=104, baseline 0.6738110514, candidate 0.6738475971. |
| Sphere midpoint, Brier loss | fail | -1.2909745592204e-05 | 17 | Sphere brier. N=104, baseline 0.2400515209, candidate 0.2400644307. |
| Sphere midpoint, log loss | fail | -3.6721043906729e-05 | 17 | Sphere log. N=104, baseline 0.6738906255, candidate 0.6739273466. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=104, baseline 0.2400170627, candidate 0.2400298385. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=104, baseline 0.6738906255, candidate 0.6739273466. Score -3.6721043906729e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23912

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23910](#phase-23910) · [Earlier phase 20912](../../question_series/browse/motor_overlap.md#phase-20912) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00050432210340115 | 71 | Ordinary brier. N=547, baseline 0.2481463631, candidate 0.247642041. |
| Ordinary midpoint, log loss | pass | 0.0010230965037616 | 71 | Ordinary log. N=547, baseline 0.690556116, candidate 0.6895330194. |
| Sphere midpoint, Brier loss | pass | 0.00047857754829064 | 71 | Sphere brier. N=547, baseline 0.2481589868, candidate 0.2476804093. |
| Sphere midpoint, log loss | pass | 0.00096486059811163 | 71 | Sphere log. N=547, baseline 0.690584502, candidate 0.6896196414. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=547, baseline 0.2481463631, candidate 0.247642041. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [water fraction q of at least one half]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=547, baseline 0.690584502, candidate 0.6896196414. Score 0.00096486059811163. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23913

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20913](../../question_series/browse/motor_enrichment.md#phase-20913) · [Earlier phase 20913](../../question_series/browse/motor_enrichment.md#phase-20913) (four_fail) · Follow [23914](#phase-23914) / [23915](#phase-23915)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0010663754924694 | 40 | Cross-fitted calibration. N=349, baseline 0.03606577394, candidate 0.03713214944. |
| Evaluation Brier loss | pass | 0.006763226258515 | 104 | Evaluation. N=651, baseline 0.08236589031, candidate 0.07560266405. |
| Evaluation squared angular loss | pass | 0.018647113310006 | 104 | Evaluation angular loss. N=651, baseline 0.2032016674, candidate 0.1845545541. |
| Weakest evaluation block, Brier loss | fail | -0.005536592166668 | 104 | Four block gains -0.005536592, 0.003478282, 0.005377269, 0.01912695. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.03606577394, candidate 0.03713214944. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one water contact]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.005536592, 0.003478282, 0.005377269, 0.01912695. Score -0.005536592166668. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23914 and 23915. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23914

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23913](#phase-23913) · [Earlier phase 20914](../../question_series/browse/motor_compression.md#phase-20914) (incomplete) · Follow [23916](#phase-23916)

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
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23916. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23915

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23913](#phase-23913) · [Earlier phase 20915](../../question_series/browse/motor_sphere.md#phase-20915) (mixed) · Follow [23917](#phase-23917)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10619469026549 | 113 | Clue absent 0/132, present 12/113; direction +1. |
| Evaluation rate difference | pass | 0.17737003058104 | 259 | Clue absent 0/259, present 58/327; direction +1. |
| Matched evaluation difference | insufficient | — | 70 | Matched 70/586 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17350902672004 | 259 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 0/132, present 12/113; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one water contact], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17350902672004. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23917. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 23916

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23914](#phase-23914) · [Earlier phase 20916](../../question_series/browse/motor_erasure.md#phase-20916) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 65 | Ordinary brier. N=65, baseline 2.267573696e-05, candidate 2.267573696e-05. |
| Ordinary midpoint, log loss | fail | 0 | 65 | Ordinary log. N=65, baseline 0.004773278753, candidate 0.004773278753. |
| Sphere midpoint, Brier loss | fail | 0 | 65 | Sphere brier. N=65, baseline 2.267573696e-05, candidate 2.267573696e-05. |
| Sphere midpoint, log loss | fail | 0 | 65 | Sphere log. N=65, baseline 0.004773278753, candidate 0.004773278753. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=65, baseline 2.267573696e-05, candidate 2.267573696e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=65, baseline 0.004773278753, candidate 0.004773278753. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23917

Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23915](#phase-23915) · [Earlier phase 20917](../../question_series/browse/motor_overlap.md#phase-20917) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0033545364618676 | 42 | Ordinary brier. N=586, baseline 0.08701525301, candidate 0.08366071655. |
| Ordinary midpoint, log loss | pass | 0.019892998389218 | 42 | Ordinary log. N=586, baseline 0.3003200307, candidate 0.2804270323. |
| Sphere midpoint, Brier loss | pass | 0.0029088288541183 | 42 | Sphere brier. N=586, baseline 0.08715653409, candidate 0.08424770524. |
| Sphere midpoint, log loss | pass | 0.01798596281413 | 42 | Sphere log. N=586, baseline 0.2992683561, candidate 0.2812823933. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · a protein-contact state change in the next five nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=586, baseline 0.08701525301, candidate 0.08366071655. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [two or more protein contacts]. Third clue [at least one water contact]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=586, baseline 0.2992683561, candidate 0.2812823933. Score 0.01798596281413. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23918

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20918](../../question_series/browse/motor_enrichment.md#phase-20918) · [Earlier phase 20918](../../question_series/browse/motor_enrichment.md#phase-20918) (four_pass) · Follow [23919](#phase-23919) / [23920](#phase-23920)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0029996285657149 | 7 | Cross-fitted calibration. N=349, baseline 0.2313162555, candidate 0.2283166269. |
| Evaluation Brier loss | pass | 0.0012752985885149 | 17 | Evaluation. N=651, baseline 0.2468645763, candidate 0.2455892777. |
| Evaluation squared angular loss | pass | 0.0015638662695636 | 17 | Evaluation angular loss. N=651, baseline 0.5954022489, candidate 0.5938383826. |
| Weakest evaluation block, Brier loss | fail | -0.0013215304811613 | 17 | Four block gains 0.00409935, -0.001154514, -0.00132153, 0.004377466. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=349, baseline 0.2313162555, candidate 0.2283166269. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two or more protein contacts]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00409935, -0.001154514, -0.00132153, 0.004377466. Score -0.0013215304811613. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23919 and 23920. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23919

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23918](#phase-23918) · [Earlier phase 20919](../../question_series/browse/motor_compression.md#phase-20919) (incomplete) · Follow [23921](#phase-23921)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1947261663286 | 17 | Clue absent 63/87, present 9/17; direction -1. |
| Evaluation rate difference | fail | 0.049261083743842 | 7 | Clue absent 36/58, present 4/7; direction -1. |
| Matched evaluation difference | fail | 0.049261083743842 | 65 | Matched 65/65 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0935960591133 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 63/87, present 9/17; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0935960591133. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23921. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23920

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23918](#phase-23918) · [Earlier phase 20920](../../question_series/browse/motor_sphere.md#phase-20920) (mixed) · Follow [23922](#phase-23922)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.030273595596568 | 71 | Clue absent 46/71, present 118/174; direction +1. |
| Evaluation rate difference | fail | 0.071458625525947 | 276 | Clue absent 153/276, present 194/310; direction +1. |
| Matched evaluation difference | fail | 0.057897071872227 | 325 | Matched 325/586 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.06783543712015 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 46/71, present 118/174; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two or more protein contacts], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.06783543712015. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23922. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23921

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23919](#phase-23919) · [Earlier phase 20921](../../question_series/browse/motor_erasure.md#phase-20921) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | 0 | 17 | Ordinary brier. N=65, baseline 0.2431054459, candidate 0.2431054459. |
| Ordinary midpoint, log loss | fail | 0 | 17 | Ordinary log. N=65, baseline 0.6810266832, candidate 0.6810266832. |
| Sphere midpoint, Brier loss | fail | 0 | 17 | Sphere brier. N=65, baseline 0.2431366304, candidate 0.2431366304. |
| Sphere midpoint, log loss | fail | 0 | 17 | Sphere log. N=65, baseline 0.6810978608, candidate 0.6810978608. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=65, baseline 0.2431054459, candidate 0.2431054459. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one water contact]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=65, baseline 0.6810978608, candidate 0.6810978608. Score 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23922

Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23920](#phase-23920) · [Earlier phase 20922](../../question_series/browse/motor_overlap.md#phase-20922) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00017760061654165 | 71 | Ordinary brier. N=586, baseline 0.2463991672, candidate 0.2462215666. |
| Ordinary midpoint, log loss | pass | 0.00027690033701477 | 71 | Ordinary log. N=586, baseline 0.6866935139, candidate 0.6864166136. |
| Sphere midpoint, Brier loss | pass | 0.00015004876171382 | 71 | Sphere brier. N=586, baseline 0.2464039429, candidate 0.2462538941. |
| Sphere midpoint, log loss | pass | 0.00021406016085734 | 71 | Sphere log. N=586, baseline 0.6867041324, candidate 0.6864900723. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Checkpoints of the simulated rotary motor in runs 5 and 35. |
| **What** | What specific proposition does this phase test? | Rotary-pump movement · positive net motor rotation across the preceding three nanoseconds · both [a contact state at least ten samples old] and [water fraction q of at least one half]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The simulated rotary pump. Source `results/pump_state/phases.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=586, baseline 0.2463991672, candidate 0.2462215666. |
| **When** | When were the measurements or evaluation partitions defined? | Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a motor angle of at least 25°]. Third clue [two or more protein contacts]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=586, baseline 0.6867041324, candidate 0.6864900723. Score 0.00021406016085734. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
