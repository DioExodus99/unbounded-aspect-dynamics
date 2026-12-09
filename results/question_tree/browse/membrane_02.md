# Membrane network and sham pulses · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25023

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22023](../../question_series/browse/membrane_enrichment.md#phase-22023) · [Earlier phase 22023](../../question_series/browse/membrane_enrichment.md#phase-22023) (mixed) · Follow [25024](#phase-25024) / [25025](#phase-25025)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0013184213808635 | 18 | Cross-fitted calibration. N=399, baseline 0.2307241883, candidate 0.2294057669. |
| Evaluation Brier loss | fail | -0.0011897070865251 | 27 | Evaluation. N=369, baseline 0.2467495097, candidate 0.2479392168. |
| Evaluation squared angular loss | pass | 0.0029277542661823 | 27 | Evaluation angular loss. N=369, baseline 0.5976934067, candidate 0.5947656524. |
| Weakest evaluation block, Brier loss | fail | -0.0066881968188184 | 27 | Four block gains 0.006138947, -0.006262962, -0.006688197, 0.003703057. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2307241883, candidate 0.2294057669. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.006138947, -0.006262962, -0.006688197, 0.003703057. Score -0.0066881968188184. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25024 and 25025. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25024

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25023](#phase-25023) · [Earlier phase 22024](../../question_series/browse/membrane_compression.md#phase-22024) (four_fail) · Follow [25026](#phase-25026)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14575866188769 | 27 | Clue absent 17/27, present 15/31; direction -1. |
| Evaluation rate difference | fail | -0.13725490196078 | 17 | Clue absent 7/21, present 8/17; direction -1. |
| Matched evaluation difference | fail | -0.2 | 34 | Matched 34/38 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.19607843137255 | 17 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 17/27, present 15/31; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.19607843137255. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25026. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25025

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25023](#phase-25023) · [Earlier phase 22025](../../question_series/browse/membrane_sphere.md#phase-22025) (mixed) · Follow [25027](#phase-25027)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13978494623656 | 155 | Clue absent 74/186, present 40/155; direction -1. |
| Evaluation rate difference | pass | 0.10640883977901 | 150 | Clue absent 69/150, present 64/181; direction -1. |
| Matched evaluation difference | pass | 0.10673611111111 | 331 | Matched 331/331 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.099742173112339 | 150 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 74/186, present 40/155; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.099742173112339. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25027. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25026

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25024](#phase-25024) · [Earlier phase 22026](../../question_series/browse/membrane_erasure.md#phase-22026) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0036893294108801 | 9 | Ordinary brier. N=38, baseline 0.2710708473, candidate 0.2747601767. |
| Ordinary midpoint, log loss | fail | -0.0074185236951015 | 9 | Ordinary log. N=38, baseline 0.7357645478, candidate 0.7431830715. |
| Sphere midpoint, Brier loss | fail | -0.0037180197636752 | 9 | Sphere brier. N=38, baseline 0.2711430305, candidate 0.2748610502. |
| Sphere midpoint, log loss | fail | -0.0074776796093449 | 9 | Sphere log. N=38, baseline 0.7359134332, candidate 0.7433911128. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=38, baseline 0.2710708473, candidate 0.2747601767. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=38, baseline 0.7359134332, candidate 0.7433911128. Score -0.0074776796093449. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25027

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25025](#phase-25025) · [Earlier phase 22027](../../question_series/browse/membrane_overlap.md#phase-22027) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00057261743704043 | 51 | Ordinary brier. N=331, baseline 0.2432455869, candidate 0.2438182043. |
| Ordinary midpoint, log loss | fail | -0.0017328879069864 | 51 | Ordinary log. N=331, baseline 0.6802042455, candidate 0.6819371334. |
| Sphere midpoint, Brier loss | fail | -0.00080566041984509 | 51 | Sphere brier. N=331, baseline 0.2433131397, candidate 0.2441188001. |
| Sphere midpoint, log loss | fail | -0.0023945685396966 | 51 | Sphere log. N=331, baseline 0.6803600854, candidate 0.6827546539. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=331, baseline 0.2432455869, candidate 0.2438182043. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=331, baseline 0.6803600854, candidate 0.6827546539. Score -0.0023945685396966. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25028

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22028](../../question_series/browse/membrane_enrichment.md#phase-22028) · [Earlier phase 22028](../../question_series/browse/membrane_enrichment.md#phase-22028) (mixed) · Follow [25029](#phase-25029) / [25030](#phase-25030)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 3.9970160495006e-06 | 18 | Cross-fitted calibration. N=399, baseline 0.1973231651, candidate 0.197319168. |
| Evaluation Brier loss | fail | -0.0012018569002703 | 27 | Evaluation. N=369, baseline 0.2215671222, candidate 0.2227689791. |
| Evaluation squared angular loss | pass | 0.0015209343484364 | 27 | Evaluation angular loss. N=369, baseline 0.539328007, candidate 0.5378070727. |
| Weakest evaluation block, Brier loss | fail | -0.0050248863702889 | 27 | Four block gains 0.003885576, -0.0005257586, -0.005024886, -0.002818834. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1973231651, candidate 0.197319168. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003885576, -0.0005257586, -0.005024886, -0.002818834. Score -0.0050248863702889. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25029 and 25030. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25029

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25028](#phase-25028) · [Earlier phase 22029](../../question_series/browse/membrane_compression.md#phase-22029) (mixed) · Follow [25031](#phase-25031)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.015531660692951 | 27 | Clue absent 10/27, present 11/31; direction -1. |
| Evaluation rate difference | fail | -0.25770308123249 | 17 | Clue absent 2/21, present 6/17; direction -1. |
| Matched evaluation difference | fail | -0.25 | 34 | Matched 34/38 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.31652661064426 | 17 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 10/27, present 11/31; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.31652661064426. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25031. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25030

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25028](#phase-25028) · [Earlier phase 22030](../../question_series/browse/membrane_sphere.md#phase-22030) (mixed) · Follow [25032](#phase-25032)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10752688172043 | 155 | Clue absent 56/186, present 30/155; direction -1. |
| Evaluation rate difference | fail | 0.061657458563536 | 150 | Clue absent 54/150, present 54/181; direction -1. |
| Matched evaluation difference | fail | 0.062222222222222 | 331 | Matched 331/331 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.054990791896869 | 150 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 56/186, present 30/155; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.054990791896869. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25032. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25031

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25029](#phase-25029) · [Earlier phase 22031](../../question_series/browse/membrane_erasure.md#phase-22031) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013328274845531 | 20 | Ordinary brier. N=38, baseline 0.1914524622, candidate 0.1901196347. |
| Ordinary midpoint, log loss | pass | 0.0028719339575304 | 20 | Ordinary log. N=38, baseline 0.5736847362, candidate 0.5708128022. |
| Sphere midpoint, Brier loss | pass | 0.0013316480899393 | 20 | Sphere brier. N=38, baseline 0.1914500675, candidate 0.1901184194. |
| Sphere midpoint, log loss | pass | 0.0028694167521559 | 20 | Sphere log. N=38, baseline 0.5736795975, candidate 0.5708101808. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=38, baseline 0.1914524622, candidate 0.1901196347. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=38, baseline 0.5736795975, candidate 0.5708101808. Score 0.0028694167521559. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25032

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25030](#phase-25030) · [Earlier phase 22032](../../question_series/browse/membrane_overlap.md#phase-22032) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.001106979343819 | 47 | Ordinary brier. N=331, baseline 0.2249672053, candidate 0.2238602259. |
| Ordinary midpoint, log loss | pass | 0.0026164043239711 | 47 | Ordinary log. N=331, baseline 0.6447332858, candidate 0.6421168815. |
| Sphere midpoint, Brier loss | pass | 0.0010672830101532 | 47 | Sphere brier. N=331, baseline 0.2250459315, candidate 0.2239786485. |
| Sphere midpoint, log loss | pass | 0.0025226162010634 | 47 | Sphere log. N=331, baseline 0.6449501569, candidate 0.6424275407. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=331, baseline 0.2249672053, candidate 0.2238602259. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [receiver-localized potassium]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=331, baseline 0.6449501569, candidate 0.6424275407. Score 0.0025226162010634. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25033

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22033](../../question_series/browse/membrane_enrichment.md#phase-22033) · [Earlier phase 22033](../../question_series/browse/membrane_enrichment.md#phase-22033) (four_pass) · Follow [25034](#phase-25034) / [25035](#phase-25035)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0033511332792807 | 18 | Cross-fitted calibration. N=399, baseline 0.2335166341, candidate 0.2301655009. |
| Evaluation Brier loss | fail | -0.00042336634351625 | 27 | Evaluation. N=369, baseline 0.2400950537, candidate 0.24051842. |
| Evaluation squared angular loss | pass | 0.0036313560404998 | 27 | Evaluation angular loss. N=369, baseline 0.5903863001, candidate 0.5867549441. |
| Weakest evaluation block, Brier loss | fail | -0.00666138183073 | 27 | Four block gains 0.006277972, -0.003127977, -0.006661382, 0.00288215. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2335166341, candidate 0.2301655009. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.006277972, -0.003127977, -0.006661382, 0.00288215. Score -0.00666138183073. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25034 and 25035. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25034

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25033](#phase-25033) · [Earlier phase 22034](../../question_series/browse/membrane_compression.md#phase-22034) (four_fail) · Follow [25036](#phase-25036)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.025925925925926 | 27 | Clue absent 13/30, present 11/27; direction -1. |
| Evaluation rate difference | pass | 0.13492063492063 | 18 | Clue absent 11/18, present 10/21; direction -1. |
| Matched evaluation difference | pass | 0.16876456876457 | 35 | Matched 35/39 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.079365079365079 | 18 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 13/30, present 11/27; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.079365079365079. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25036. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 25035

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25033](#phase-25033) · [Earlier phase 22035](../../question_series/browse/membrane_sphere.md#phase-22035) (mixed) · Follow [25037](#phase-25037)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14949994844829 | 159 | Clue absent 78/183, present 44/159; direction -1. |
| Evaluation rate difference | fail | 0.074554115431483 | 153 | Clue absent 65/153, present 62/177; direction -1. |
| Matched evaluation difference | fail | 0.071030889181776 | 330 | Matched 330/330 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.068018167719065 | 153 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 78/183, present 44/159; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.068018167719065. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25037. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25036

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25034](#phase-25034) · [Earlier phase 22036](../../question_series/browse/membrane_erasure.md#phase-22036) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0081845505845752 | 18 | Ordinary brier. N=39, baseline 0.2612264178, candidate 0.2694109684. |
| Ordinary midpoint, log loss | fail | -0.016777851333323 | 18 | Ordinary log. N=39, baseline 0.7158129853, candidate 0.7325908366. |
| Sphere midpoint, Brier loss | fail | -0.0081924504995221 | 18 | Sphere brier. N=39, baseline 0.2612278367, candidate 0.2694202872. |
| Sphere midpoint, log loss | fail | -0.016794839772834 | 18 | Sphere log. N=39, baseline 0.7158158876, candidate 0.7326107274. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=39, baseline 0.2612264178, candidate 0.2694109684. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=39, baseline 0.7158158876, candidate 0.7326107274. Score -0.016794839772834. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25037

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25035](#phase-25035) · [Earlier phase 22037](../../question_series/browse/membrane_overlap.md#phase-22037) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021173459313094 | 53 | Ordinary brier. N=330, baseline 0.2364329943, candidate 0.2385503403. |
| Ordinary midpoint, log loss | fail | -0.0053193162575537 | 53 | Ordinary log. N=330, baseline 0.6658131293, candidate 0.6711324456. |
| Sphere midpoint, Brier loss | fail | -0.0024947709361119 | 53 | Sphere brier. N=330, baseline 0.236464814, candidate 0.2389595849. |
| Sphere midpoint, log loss | fail | -0.0063527255900853 | 53 | Sphere log. N=330, baseline 0.6658848047, candidate 0.6722375303. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=330, baseline 0.2364329943, candidate 0.2385503403. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=330, baseline 0.6658848047, candidate 0.6722375303. Score -0.0063527255900853. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25038

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22038](../../question_series/browse/membrane_enrichment.md#phase-22038) · [Earlier phase 22038](../../question_series/browse/membrane_enrichment.md#phase-22038) (four_fail) · Follow [25039](#phase-25039) / [25040](#phase-25040)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0035872854417917 | 18 | Cross-fitted calibration. N=399, baseline 0.1919051262, candidate 0.1883178408. |
| Evaluation Brier loss | fail | -0.00078167965227274 | 27 | Evaluation. N=369, baseline 0.2117150335, candidate 0.2124967132. |
| Evaluation squared angular loss | pass | 0.0036913461848589 | 27 | Evaluation angular loss. N=369, baseline 0.5230104566, candidate 0.5193191104. |
| Weakest evaluation block, Brier loss | fail | -0.0047753770832976 | 27 | Four block gains 0.004060256, -0.0003871313, -0.004775377, -0.001687152. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1919051262, candidate 0.1883178408. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.004060256, -0.0003871313, -0.004775377, -0.001687152. Score -0.0047753770832976. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25039 and 25040. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25039

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25038](#phase-25038) · [Earlier phase 22039](../../question_series/browse/membrane_compression.md#phase-22039) (mixed) · Follow [25041](#phase-25041)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18518518518519 | 27 | Clue absent 0/30, present 5/27; direction +1. |
| Evaluation rate difference | pass | 0.19047619047619 | 18 | Clue absent 0/18, present 4/21; direction +1. |
| Matched evaluation difference | pass | 0.23776223776224 | 35 | Matched 35/39 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13492063492063 | 18 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/30, present 5/27; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13492063492063. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25041. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25040

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25038](#phase-25038) · [Earlier phase 22040](../../question_series/browse/membrane_sphere.md#phase-22040) (four_pass) · Follow [25042](#phase-25042)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1342406433653 | 159 | Clue absent 66/183, present 36/159; direction -1. |
| Evaluation rate difference | fail | 0.049628891104464 | 153 | Clue absent 56/153, present 56/177; direction -1. |
| Matched evaluation difference | fail | 0.045148792430085 | 330 | Matched 330/330 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.043092943392046 | 153 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 66/183, present 36/159; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.043092943392046. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25042. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25041

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25039](#phase-25039) · [Earlier phase 22041](../../question_series/browse/membrane_erasure.md#phase-22041) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 39 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 39 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 39 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 39 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 39 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 39 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25042

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25040](#phase-25040) · [Earlier phase 22042](../../question_series/browse/membrane_overlap.md#phase-22042) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0018172590344606 | 53 | Ordinary brier. N=330, baseline 0.225691624, candidate 0.227508883. |
| Ordinary midpoint, log loss | fail | -0.0053832019410945 | 53 | Ordinary log. N=330, baseline 0.6443152487, candidate 0.6496984506. |
| Sphere midpoint, Brier loss | fail | -0.0022815709046381 | 53 | Sphere brier. N=330, baseline 0.2257480901, candidate 0.228029661. |
| Sphere midpoint, log loss | fail | -0.0068868421392213 | 53 | Sphere log. N=330, baseline 0.6444568654, candidate 0.6513437075. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=330, baseline 0.225691624, candidate 0.227508883. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=330, baseline 0.6444568654, candidate 0.6513437075. Score -0.0068868421392213. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25043

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22043](../../question_series/browse/membrane_enrichment.md#phase-22043) · [Earlier phase 22043](../../question_series/browse/membrane_enrichment.md#phase-22043) (mixed) · Follow [25044](#phase-25044) / [25045](#phase-25045)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0030243952711683 | 12 | Cross-fitted calibration. N=399, baseline 0.2331282878, candidate 0.2301038925. |
| Evaluation Brier loss | pass | 0.00058140670194329 | 17 | Evaluation. N=369, baseline 0.2420685764, candidate 0.2414871697. |
| Evaluation squared angular loss | pass | 0.004860082509223 | 17 | Evaluation angular loss. N=369, baseline 0.5939592375, candidate 0.589099155. |
| Weakest evaluation block, Brier loss | fail | -0.0055343987123617 | 17 | Four block gains 0.005004876, -0.005534399, -0.003333219, 0.007749162. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2331282878, candidate 0.2301038925. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005004876, -0.005534399, -0.003333219, 0.007749162. Score -0.0055343987123617. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25044 and 25045. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25044

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25043](#phase-25043) · [Earlier phase 22044](../../question_series/browse/membrane_compression.md#phase-22044) (mixed) · Follow [25046](#phase-25046)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31470588235294 | 17 | Clue absent 11/20, present 4/17; direction -1. |
| Evaluation rate difference | pass | 0.15 | 12 | Clue absent 5/12, present 4/15; direction -1. |
| Matched evaluation difference | fail | -0.047619047619048 | 20 | Matched 20/27 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.066666666666667 | 12 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference. Failed — Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 11/20, present 4/17; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.066666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25046. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 25045

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25043](#phase-25043) · [Earlier phase 22045](../../question_series/browse/membrane_sphere.md#phase-22045) (mixed) · Follow [25047](#phase-25047)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11273262409173 | 169 | Clue absent 80/193, present 51/169; direction -1. |
| Evaluation rate difference | fail | 0.074956181049593 | 159 | Clue absent 71/159, present 68/183; direction -1. |
| Matched evaluation difference | fail | 0.078891805212251 | 342 | Matched 342/342 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.068666872873492 | 159 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 80/193, present 51/169; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.068666872873492. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25047. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25046

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25044](#phase-25044) · [Earlier phase 22046](../../question_series/browse/membrane_erasure.md#phase-22046) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.009573345013769 | 6 | Ordinary brier. N=27, baseline 0.2204802769, candidate 0.2109069318. |
| Ordinary midpoint, log loss | pass | 0.025607763517941 | 6 | Ordinary log. N=27, baseline 0.6324457675, candidate 0.606838004. |
| Sphere midpoint, Brier loss | pass | 0.011630852459154 | 6 | Sphere brier. N=27, baseline 0.2203003051, candidate 0.2086694527. |
| Sphere midpoint, log loss | pass | 0.031674993941645 | 6 | Sphere log. N=27, baseline 0.632040508, candidate 0.6003655141. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=27, baseline 0.2204802769, candidate 0.2109069318. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=27, baseline 0.632040508, candidate 0.6003655141. Score 0.031674993941645. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25047

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25045](#phase-25045) · [Earlier phase 22047](../../question_series/browse/membrane_overlap.md#phase-22047) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0034786767019986 | 83 | Ordinary brier. N=342, baseline 0.2422212853, candidate 0.2387426086. |
| Ordinary midpoint, log loss | pass | 0.0075963261627139 | 83 | Ordinary log. N=342, baseline 0.677670143, candidate 0.6700738169. |
| Sphere midpoint, Brier loss | pass | 0.0034787814103502 | 83 | Sphere brier. N=342, baseline 0.2422440289, candidate 0.2387652475. |
| Sphere midpoint, log loss | pass | 0.0075975944410009 | 83 | Sphere log. N=342, baseline 0.6777200797, candidate 0.6701224853. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=342, baseline 0.2422212853, candidate 0.2387426086. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=342, baseline 0.6777200797, candidate 0.6701224853. Score 0.0075975944410009. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25048

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22048](../../question_series/browse/membrane_enrichment.md#phase-22048) · [Earlier phase 22048](../../question_series/browse/membrane_enrichment.md#phase-22048) (mixed) · Follow [25049](#phase-25049) / [25050](#phase-25050)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0015628730960208 | 12 | Cross-fitted calibration. N=399, baseline 0.1974363552, candidate 0.1958734821. |
| Evaluation Brier loss | fail | -0.0013385496642588 | 17 | Evaluation. N=369, baseline 0.2188796176, candidate 0.2202181673. |
| Evaluation squared angular loss | pass | 0.00053938313567903 | 17 | Evaluation angular loss. N=369, baseline 0.5362116742, candidate 0.5356722911. |
| Weakest evaluation block, Brier loss | fail | -0.0050090586995569 | 17 | Four block gains 0.001333061, -0.005009059, -0.003830971, 0.003083927. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1974363552, candidate 0.1958734821. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001333061, -0.005009059, -0.003830971, 0.003083927. Score -0.0050090586995569. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25049 and 25050. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25049

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25048](#phase-25048) · [Earlier phase 22049](../../question_series/browse/membrane_compression.md#phase-22049) (mixed) · Follow [25051](#phase-25051)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27352941176471 | 17 | Clue absent 9/20, present 3/17; direction -1. |
| Evaluation rate difference | fail | 0.05 | 12 | Clue absent 3/12, present 3/15; direction -1. |
| Matched evaluation difference | fail | -0.047619047619048 | 20 | Matched 20/27 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.033333333333333 | 12 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 9/20, present 3/17; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.033333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25051. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25050

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25048](#phase-25048) · [Earlier phase 22050](../../question_series/browse/membrane_sphere.md#phase-22050) (mixed) · Follow [25052](#phase-25052)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.07048471655885 | 169 | Clue absent 57/193, present 38/169; direction -1. |
| Evaluation rate difference | fail | 0.021857923497268 | 159 | Clue absent 53/159, present 57/183; direction -1. |
| Matched evaluation difference | fail | 0.021555714921908 | 342 | Matched 342/342 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.015568615321167 | 159 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 57/193, present 38/169; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.015568615321167. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25052. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25051

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25049](#phase-25049) · [Earlier phase 22051](../../question_series/browse/membrane_erasure.md#phase-22051) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 27 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 27 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 27 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 27 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 27 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [receiver-localized potassium]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 27 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25052

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25050](#phase-25050) · [Earlier phase 22052](../../question_series/browse/membrane_overlap.md#phase-22052) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0024968761116265 | 103 | Ordinary brier. N=342, baseline 0.2217837136, candidate 0.2192868375. |
| Ordinary midpoint, log loss | pass | 0.0065103803221737 | 103 | Ordinary log. N=342, baseline 0.6371208459, candidate 0.6306104656. |
| Sphere midpoint, Brier loss | pass | 0.0025088157070228 | 103 | Sphere brier. N=342, baseline 0.2218078648, candidate 0.2192990491. |
| Sphere midpoint, log loss | pass | 0.0065446757575023 | 103 | Sphere log. N=342, baseline 0.6371844955, candidate 0.6306398198. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=342, baseline 0.2217837136, candidate 0.2192868375. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [receiver-localized potassium]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=342, baseline 0.6371844955, candidate 0.6306398198. Score 0.0065446757575023. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25053

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22053](../../question_series/browse/membrane_enrichment.md#phase-22053) · [Earlier phase 22053](../../question_series/browse/membrane_enrichment.md#phase-22053) (four_fail) · Follow [25054](#phase-25054) / [25055](#phase-25055)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0044027741185563 | 9 | Cross-fitted calibration. N=399, baseline 0.2329873209, candidate 0.2285845467. |
| Evaluation Brier loss | pass | 0.0012148634213827 | 16 | Evaluation. N=369, baseline 0.2412852638, candidate 0.2400704004. |
| Evaluation squared angular loss | pass | 0.0052665141546804 | 16 | Evaluation angular loss. N=369, baseline 0.5928886845, candidate 0.5876221703. |
| Weakest evaluation block, Brier loss | fail | -0.013846855605963 | 16 | Four block gains -0.0005114064, 0.01425597, 0.002240819, -0.01384686. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2329873209, candidate 0.2285845467. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005114064, 0.01425597, 0.002240819, -0.01384686. Score -0.013846855605963. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25054 and 25055. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25054

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25053](#phase-25053) · [Earlier phase 22054](../../question_series/browse/membrane_compression.md#phase-22054) (mixed) · Follow [25056](#phase-25056)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.375 | 16 | Clue absent 2/16, present 9/18; direction +1. |
| Evaluation rate difference | fail | -0.017857142857143 | 14 | Clue absent 6/16, present 5/14; direction +1. |
| Matched evaluation difference | fail | 0.028571428571429 | 23 | Matched 23/30 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.089285714285714 | 14 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/16, present 9/18; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.089285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25056. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25055

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25053](#phase-25053) · [Earlier phase 22055](../../question_series/browse/membrane_sphere.md#phase-22055) (mixed) · Follow [25057](#phase-25057)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12805500510419 | 182 | Clue absent 56/183, present 79/182; direction +1. |
| Evaluation rate difference | pass | 0.13331012878524 | 169 | Clue absent 57/169, present 80/170; direction +1. |
| Matched evaluation difference | pass | 0.12205090872463 | 339 | Matched 339/339 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12739296902193 | 169 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 56/183, present 79/182; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12739296902193. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25057. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25056

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25054](#phase-25054) · [Earlier phase 22056](../../question_series/browse/membrane_erasure.md#phase-22056) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 30 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 30 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 30 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 30 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 30 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 30 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25057

Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25055](#phase-25055) · [Earlier phase 22057](../../question_series/browse/membrane_overlap.md#phase-22057) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0017494288701128 | 83 | Ordinary brier. N=339, baseline 0.2387039571, candidate 0.2369545282. |
| Ordinary midpoint, log loss | pass | 0.0039721941351385 | 83 | Ordinary log. N=339, baseline 0.6701806867, candidate 0.6662084925. |
| Sphere midpoint, Brier loss | pass | 0.0017916164358845 | 83 | Sphere brier. N=339, baseline 0.2387179349, candidate 0.2369263184. |
| Sphere midpoint, log loss | pass | 0.0040729415325006 | 83 | Sphere log. N=339, baseline 0.6702096886, candidate 0.6661367471. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=339, baseline 0.2387039571, candidate 0.2369545282. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=339, baseline 0.6702096886, candidate 0.6661367471. Score 0.0040729415325006. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25058

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22058](../../question_series/browse/membrane_enrichment.md#phase-22058) · [Earlier phase 22058](../../question_series/browse/membrane_enrichment.md#phase-22058) (four_fail) · Follow [25059](#phase-25059) / [25060](#phase-25060)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00087969871938043 | 7 | Cross-fitted calibration. N=399, baseline 0.1952704845, candidate 0.1943907858. |
| Evaluation Brier loss | fail | -0.0014773160761598 | 16 | Evaluation. N=369, baseline 0.2163936089, candidate 0.217870925. |
| Evaluation squared angular loss | fail | -0.00016213332988035 | 16 | Evaluation angular loss. N=369, baseline 0.5315794528, candidate 0.5317415861. |
| Weakest evaluation block, Brier loss | fail | -0.0073666019986841 | 16 | Four block gains 0.003827047, -0.002631491, -0.007366602, 0.0008594014. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1952704845, candidate 0.1943907858. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003827047, -0.002631491, -0.007366602, 0.0008594014. Score -0.0073666019986841. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25059 and 25060. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25059

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25058](#phase-25058) · [Earlier phase 22059](../../question_series/browse/membrane_compression.md#phase-22059) (four_fail) · Follow [25061](#phase-25061)

**Conclusion** · Supported — Evaluation rate difference. Failed — Calibration rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.013888888888889 | 16 | Clue absent 2/16, present 2/18; direction -1. |
| Evaluation rate difference | pass | 0.10714285714286 | 14 | Clue absent 4/16, present 2/14; direction -1. |
| Matched evaluation difference | fail | 0.057142857142857 | 23 | Matched 23/30 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.035714285714286 | 14 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference. Failed — Calibration rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/16, present 2/18; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.035714285714286. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25061. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 25060

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25058](#phase-25058) · [Earlier phase 22060](../../question_series/browse/membrane_sphere.md#phase-22060) (mixed) · Follow [25062](#phase-25062)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.092730239303843 | 168 | Clue absent 64/197, present 39/168; direction -1. |
| Evaluation rate difference | fail | 0.020266479663394 | 155 | Clue absent 52/155, present 58/184; direction -1. |
| Matched evaluation difference | fail | 0.019049359289713 | 339 | Matched 339/339 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.013814866760168 | 155 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 64/197, present 39/168; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.013814866760168. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25062. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25061

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25059](#phase-25059) · [Earlier phase 22061](../../question_series/browse/membrane_erasure.md#phase-22061) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.001031991744066 | 16 | Ordinary brier. N=30, baseline 0.1639313382, candidate 0.1628993465. |
| Ordinary midpoint, log loss | pass | 0.0044491689859588 | 16 | Ordinary log. N=30, baseline 0.515275418, candidate 0.510826249. |
| Sphere midpoint, Brier loss | pass | 0.0010150980605387 | 16 | Sphere brier. N=30, baseline 0.1639469954, candidate 0.1629318974. |
| Sphere midpoint, log loss | pass | 0.0043781556419157 | 16 | Sphere log. N=30, baseline 0.5153413386, candidate 0.5109631829. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=30, baseline 0.1639313382, candidate 0.1628993465. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=30, baseline 0.5153413386, candidate 0.5109631829. Score 0.0043781556419157. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25062

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25060](#phase-25060) · [Earlier phase 22062](../../question_series/browse/membrane_overlap.md#phase-22062) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00055613028512752 | 93 | Ordinary brier. N=339, baseline 0.2212985368, candidate 0.2218546671. |
| Ordinary midpoint, log loss | fail | -0.0012908493037139 | 93 | Ordinary log. N=339, baseline 0.6354057731, candidate 0.6366966224. |
| Sphere midpoint, Brier loss | fail | -0.00053296269238681 | 93 | Sphere brier. N=339, baseline 0.2213282935, candidate 0.2218612562. |
| Sphere midpoint, log loss | fail | -0.0012324785636137 | 93 | Sphere log. N=339, baseline 0.6354819547, candidate 0.6367144332. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=339, baseline 0.2212985368, candidate 0.2218546671. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=339, baseline 0.6354819547, candidate 0.6367144332. Score -0.0012324785636137. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25063

Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22063](../../question_series/browse/membrane_enrichment.md#phase-22063) · [Earlier phase 22063](../../question_series/browse/membrane_enrichment.md#phase-22063) (mixed) · Follow [25064](#phase-25064) / [25065](#phase-25065)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0040419476554793 | 7 | Cross-fitted calibration. N=399, baseline 0.2331022234, candidate 0.2290602757. |
| Evaluation Brier loss | fail | -0.0011917039535891 | 11 | Evaluation. N=369, baseline 0.2417890819, candidate 0.2429807859. |
| Evaluation squared angular loss | pass | 0.0023396492253468 | 11 | Evaluation angular loss. N=369, baseline 0.5934302016, candidate 0.5910905524. |
| Weakest evaluation block, Brier loss | fail | -0.0083944558959602 | 11 | Four block gains 0.005960572, -0.008394456, -0.005761653, 0.005522494. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2331022234, candidate 0.2290602757. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005960572, -0.008394456, -0.005761653, 0.005522494. Score -0.0083944558959602. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25064 and 25065. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25064

Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25063](#phase-25063) · [Earlier phase 22064](../../question_series/browse/membrane_compression.md#phase-22064) (mixed) · Follow [25066](#phase-25066)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.006993006993007 | 11 | Clue absent 5/11, present 6/13; direction +1. |
| Evaluation rate difference | fail | -0.26573426573427 | 11 | Clue absent 7/13, present 3/11; direction +1. |
| Matched evaluation difference | fail | -0.21666666666667 | 17 | Matched 17/24 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.35664335664336 | 11 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/11, present 6/13; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.35664335664336. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25066. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25065

Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25063](#phase-25063) · [Earlier phase 22065](../../question_series/browse/membrane_sphere.md#phase-22065) (four_fail) · Follow [25067](#phase-25067)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14250558003777 | 173 | Clue absent 86/202, present 49/173; direction -1. |
| Evaluation rate difference | fail | 0.067724903540242 | 158 | Clue absent 69/158, present 69/187; direction -1. |
| Matched evaluation difference | fail | 0.068014545917035 | 345 | Matched 345/345 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.061395789616192 | 158 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 86/202, present 49/173; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.061395789616192. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25067. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25066

Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25064](#phase-25064) · [Earlier phase 22066](../../question_series/browse/membrane_erasure.md#phase-22066) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0066608950913123 | 11 | Ordinary brier. N=24, baseline 0.2453745046, candidate 0.2387136095. |
| Ordinary midpoint, log loss | pass | 0.013541733940105 | 11 | Ordinary log. N=24, baseline 0.6838833694, candidate 0.6703416355. |
| Sphere midpoint, Brier loss | pass | 0.0067042629281181 | 11 | Sphere brier. N=24, baseline 0.2453744487, candidate 0.2386701858. |
| Sphere midpoint, log loss | pass | 0.01363206330657 | 11 | Sphere log. N=24, baseline 0.6838832572, candidate 0.6702511939. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=24, baseline 0.2453745046, candidate 0.2387136095. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=24, baseline 0.6838832572, candidate 0.6702511939. Score 0.01363206330657. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25067

Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25065](#phase-25065) · [Earlier phase 22067](../../question_series/browse/membrane_overlap.md#phase-22067) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011506098988071 | 56 | Ordinary brier. N=345, baseline 0.2409016249, candidate 0.2420522348. |
| Ordinary midpoint, log loss | fail | -0.0029328061577857 | 56 | Ordinary log. N=345, baseline 0.6750612996, candidate 0.6779941057. |
| Sphere midpoint, Brier loss | fail | -0.0013772760352606 | 56 | Sphere brier. N=345, baseline 0.2409412046, candidate 0.2423184807. |
| Sphere midpoint, log loss | fail | -0.0035299793274247 | 56 | Sphere log. N=345, baseline 0.675150049, candidate 0.6786800283. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=345, baseline 0.2409016249, candidate 0.2420522348. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=345, baseline 0.675150049, candidate 0.6786800283. Score -0.0035299793274247. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25068

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22068](../../question_series/browse/membrane_enrichment.md#phase-22068) · [Earlier phase 22068](../../question_series/browse/membrane_enrichment.md#phase-22068) (four_fail) · Follow [25069](#phase-25069) / [25070](#phase-25070)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.001119488212416 | 7 | Cross-fitted calibration. N=399, baseline 0.1974327627, candidate 0.1963132745. |
| Evaluation Brier loss | fail | -0.001415102380886 | 11 | Evaluation. N=369, baseline 0.2174923944, candidate 0.2189074968. |
| Evaluation squared angular loss | pass | 0.00010642788358761 | 11 | Evaluation angular loss. N=369, baseline 0.5343645548, candidate 0.534258127. |
| Weakest evaluation block, Brier loss | fail | -0.0047882535443683 | 11 | Four block gains 0.002450143, -0.002689121, -0.004788254, -6.307371e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1974327627, candidate 0.1963132745. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002450143, -0.002689121, -0.004788254, -6.307371e-05. Score -0.0047882535443683. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25069 and 25070. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25069

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25068](#phase-25068) · [Earlier phase 22069](../../question_series/browse/membrane_compression.md#phase-22069) (four_fail) · Follow [25071](#phase-25071)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.041958041958042 | 11 | Clue absent 3/11, present 3/13; direction -1. |
| Evaluation rate difference | fail | -0.041958041958042 | 11 | Clue absent 3/13, present 3/11; direction -1. |
| Matched evaluation difference | fail | -0.083333333333333 | 17 | Matched 17/24 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.13286713286713 | 11 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/11, present 3/13; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.13286713286713. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25071. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25070

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25068](#phase-25068) · [Earlier phase 22070](../../question_series/browse/membrane_sphere.md#phase-22070) (four_pass) · Follow [25072](#phase-25072)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.09222800892806 | 173 | Clue absent 63/202, present 38/173; direction -1. |
| Evaluation rate difference | fail | 0.030630203750085 | 158 | Clue absent 53/158, present 57/187; direction -1. |
| Matched evaluation difference | fail | 0.029733614924794 | 345 | Matched 345/345 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.024301089826034 | 158 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 63/202, present 38/173; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.024301089826034. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25072. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25071

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25069](#phase-25069) · [Earlier phase 22071](../../question_series/browse/membrane_erasure.md#phase-22071) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.005524330381602 | 11 | Ordinary brier. N=24, baseline 0.1883069734, candidate 0.182782643. |
| Ordinary midpoint, log loss | pass | 0.014376594025606 | 11 | Ordinary log. N=24, baseline 0.5644023405, candidate 0.5500257465. |
| Sphere midpoint, Brier loss | pass | 0.0055442823391261 | 11 | Sphere brier. N=24, baseline 0.1883003702, candidate 0.1827560878. |
| Sphere midpoint, log loss | pass | 0.014449240353968 | 11 | Sphere log. N=24, baseline 0.5643858429, candidate 0.5499366025. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=24, baseline 0.1883069734, candidate 0.182782643. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=24, baseline 0.5643858429, candidate 0.5499366025. Score 0.014449240353968. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25072

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25070](#phase-25070) · [Earlier phase 22072](../../question_series/browse/membrane_overlap.md#phase-22072) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00013813804252003 | 123 | Ordinary brier. N=345, baseline 0.2197377323, candidate 0.2195995942. |
| Ordinary midpoint, log loss | pass | 0.00042150411641428 | 123 | Ordinary log. N=345, baseline 0.632435931, candidate 0.6320144268. |
| Sphere midpoint, Brier loss | pass | 0.00015251990912357 | 123 | Sphere brier. N=345, baseline 0.2197734311, candidate 0.2196209112. |
| Sphere midpoint, log loss | pass | 0.00045880255016961 | 123 | Sphere log. N=345, baseline 0.6325297057, candidate 0.6320709031. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=345, baseline 0.2197377323, candidate 0.2195995942. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=345, baseline 0.6325297057, candidate 0.6320709031. Score 0.00045880255016961. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
