# Membrane network and sham pulses · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25073

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22073](../../question_series/browse/membrane_enrichment.md#phase-22073) · [Earlier phase 22073](../../question_series/browse/membrane_enrichment.md#phase-22073) (four_fail) · Follow [25074](#phase-25074) / [25075](#phase-25075)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0012771368001509 | 17 | Cross-fitted calibration. N=399, baseline 0.2326369749, candidate 0.2339141117. |
| Evaluation Brier loss | fail | -4.7434141739522e-05 | 27 | Evaluation. N=369, baseline 0.2413414992, candidate 0.2413889333. |
| Evaluation squared angular loss | fail | -0.00029529310908993 | 27 | Evaluation angular loss. N=369, baseline 0.5929337806, candidate 0.5932290738. |
| Weakest evaluation block, Brier loss | fail | -0.00028533610108161 | 27 | Four block gains 0.0001153848, -0.0002853361, 3.551899e-05, 1.698738e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2326369749, candidate 0.2339141117. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0001153848, -0.0002853361, 3.551899e-05, 1.698738e-05. Score -0.00028533610108161. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25074 and 25075. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25074

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25073](#phase-25073) · [Earlier phase 22074](../../question_series/browse/membrane_compression.md#phase-22074) (four_fail) · Follow [25076](#phase-25076)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.014208581983518 | 85 | Clue absent 76/207, present 30/85; direction -1. |
| Evaluation rate difference | fail | -0.037062146892655 | 59 | Clue absent 87/225, present 25/59; direction -1. |
| Matched evaluation difference | fail | -0.048913539411243 | 284 | Matched 284/284 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.054011299435028 | 59 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 76/207, present 30/85; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.054011299435028. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25076. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25075

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25073](#phase-25073) · [Earlier phase 22075](../../question_series/browse/membrane_sphere.md#phase-22075) (mixed) · Follow [25077](#phase-25077)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0046296296296296 | 27 | Clue absent 30/80, present 10/27; direction -1. |
| Evaluation rate difference | fail | -0.0066964285714286 | 21 | Clue absent 27/64, present 9/21; direction -1. |
| Matched evaluation difference | fail | -0.014396284829721 | 80 | Matched 80/85 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.054315476190476 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 30/80, present 10/27; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.054315476190476. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25077. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25076

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25074](#phase-25074) · [Earlier phase 22076](../../question_series/browse/membrane_erasure.md#phase-22076) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00028392275029246 | 85 | Ordinary brier. N=284, baseline 0.2398345056, candidate 0.2395505829. |
| Ordinary midpoint, log loss | pass | 0.00058388820337962 | 85 | Ordinary log. N=284, baseline 0.6727847463, candidate 0.6722008581. |
| Sphere midpoint, Brier loss | pass | 0.00027501599877686 | 85 | Sphere brier. N=284, baseline 0.2398347108, candidate 0.2395596948. |
| Sphere midpoint, log loss | pass | 0.00056411444639426 | 85 | Sphere log. N=284, baseline 0.6727851913, candidate 0.6722210768. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=284, baseline 0.2398345056, candidate 0.2395505829. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=284, baseline 0.6727851913, candidate 0.6722210768. Score 0.00056411444639426. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25077

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25075](#phase-25075) · [Earlier phase 22077](../../question_series/browse/membrane_overlap.md#phase-22077) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0027433257625482 | 27 | Ordinary brier. N=85, baseline 0.246453335, candidate 0.2437100092. |
| Ordinary midpoint, log loss | pass | 0.0057734935592377 | 27 | Ordinary log. N=85, baseline 0.6862381141, candidate 0.6804646205. |
| Sphere midpoint, Brier loss | pass | 0.002728486399799 | 27 | Sphere brier. N=85, baseline 0.2464533459, candidate 0.2437248595. |
| Sphere midpoint, log loss | pass | 0.0057426422902366 | 27 | Sphere log. N=85, baseline 0.6862381374, candidate 0.6804954951. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=85, baseline 0.246453335, candidate 0.2437100092. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=85, baseline 0.6862381374, candidate 0.6804954951. Score 0.0057426422902366. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25078

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22078](../../question_series/browse/membrane_enrichment.md#phase-22078) · [Earlier phase 22078](../../question_series/browse/membrane_enrichment.md#phase-22078) (four_fail) · Follow [25079](#phase-25079) / [25080](#phase-25080)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0019525436244202 | 17 | Cross-fitted calibration. N=399, baseline 0.1933667861, candidate 0.1914142425. |
| Evaluation Brier loss | pass | 0.0049320892675816 | 27 | Evaluation. N=369, baseline 0.2145413076, candidate 0.2096092183. |
| Evaluation squared angular loss | pass | 0.0078018164195565 | 27 | Evaluation angular loss. N=369, baseline 0.5256315708, candidate 0.5178297544. |
| Weakest evaluation block, Brier loss | pass | 0.00053995742524421 | 27 | Four block gains 0.0005399574, 0.007293028, 0.003735328, 0.007060192. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1933667861, candidate 0.1914142425. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0005399574, 0.007293028, 0.003735328, 0.007060192. Score 0.00053995742524421. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25079 and 25080. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25079

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25078](#phase-25078) · [Earlier phase 22079](../../question_series/browse/membrane_compression.md#phase-22079) (mixed) · Follow [25081](#phase-25081)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1411196362603 | 85 | Clue absent 56/207, present 11/85; direction -1. |
| Evaluation rate difference | pass | 0.18440677966102 | 59 | Clue absent 72/225, present 8/59; direction -1. |
| Matched evaluation difference | pass | 0.17558966431582 | 284 | Matched 284/284 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16745762711864 | 59 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 56/207, present 11/85; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16745762711864. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25081. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25080

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25078](#phase-25078) · [Earlier phase 22080](../../question_series/browse/membrane_sphere.md#phase-22080) (mixed) · Follow [25082](#phase-25082)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0046296296296296 | 27 | Clue absent 30/80, present 10/27; direction -1. |
| Evaluation rate difference | fail | -0.0066964285714286 | 21 | Clue absent 27/64, present 9/21; direction -1. |
| Matched evaluation difference | fail | -0.014396284829721 | 80 | Matched 80/85 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.054315476190476 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 30/80, present 10/27; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.054315476190476. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25082. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25081

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25079](#phase-25079) · [Earlier phase 22081](../../question_series/browse/membrane_erasure.md#phase-22081) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0031036440053363 | 17 | Ordinary brier. N=284, baseline 0.200963553, candidate 0.2040671971. |
| Ordinary midpoint, log loss | fail | -0.0083043180856875 | 17 | Ordinary log. N=284, baseline 0.5902157123, candidate 0.5985200303. |
| Sphere midpoint, Brier loss | fail | -0.0030177904655974 | 17 | Sphere brier. N=284, baseline 0.2009466075, candidate 0.203964398. |
| Sphere midpoint, log loss | fail | -0.0080876311829042 | 17 | Sphere log. N=284, baseline 0.5901363565, candidate 0.5982239877. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=284, baseline 0.200963553, candidate 0.2040671971. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=284, baseline 0.5901363565, candidate 0.5982239877. Score -0.0080876311829042. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25082

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25080](#phase-25080) · [Earlier phase 22082](../../question_series/browse/membrane_overlap.md#phase-22082) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0027433257625482 | 27 | Ordinary brier. N=85, baseline 0.246453335, candidate 0.2437100092. |
| Ordinary midpoint, log loss | pass | 0.0057734935592377 | 27 | Ordinary log. N=85, baseline 0.6862381141, candidate 0.6804646205. |
| Sphere midpoint, Brier loss | pass | 0.002728486399799 | 27 | Sphere brier. N=85, baseline 0.2464533459, candidate 0.2437248595. |
| Sphere midpoint, log loss | pass | 0.0057426422902366 | 27 | Sphere log. N=85, baseline 0.6862381374, candidate 0.6804954951. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=85, baseline 0.246453335, candidate 0.2437100092. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=85, baseline 0.6862381374, candidate 0.6804954951. Score 0.0057426422902366. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25083

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22083](../../question_series/browse/membrane_enrichment.md#phase-22083) · [Earlier phase 22083](../../question_series/browse/membrane_enrichment.md#phase-22083) (four_fail) · Follow [25084](#phase-25084) / [25085](#phase-25085)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00069245070458399 | 48 | Cross-fitted calibration. N=399, baseline 0.2327279893, candidate 0.2320355386. |
| Evaluation Brier loss | pass | 0.0030930594196968 | 70 | Evaluation. N=369, baseline 0.2402518697, candidate 0.2371588102. |
| Evaluation squared angular loss | pass | 0.0088092383348249 | 70 | Evaluation angular loss. N=369, baseline 0.5893994214, candidate 0.5805901831. |
| Weakest evaluation block, Brier loss | fail | -0.013296510014059 | 70 | Four block gains 0.004820112, 0.01421258, 0.004777301, -0.01329651. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2327279893, candidate 0.2320355386. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.004820112, 0.01421258, 0.004777301, -0.01329651. Score -0.013296510014059. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25084 and 25085. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25084

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25083](#phase-25083) · [Earlier phase 22084](../../question_series/browse/membrane_compression.md#phase-22084) (mixed) · Follow [25086](#phase-25086)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20051272660685 | 127 | Clue absent 30/129, present 55/127; direction +1. |
| Evaluation rate difference | pass | 0.13477385094305 | 127 | Clue absent 39/127, present 57/129; direction +1. |
| Matched evaluation difference | pass | 0.13109161793372 | 256 | Matched 256/256 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12689983519502 | 127 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/129, present 55/127; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12689983519502. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25086. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25085

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25083](#phase-25083) · [Earlier phase 22085](../../question_series/browse/membrane_sphere.md#phase-22085) (mixed) · Follow [25087](#phase-25087)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.052054794520548 | 70 | Clue absent 28/70, present 33/73; direction +1. |
| Evaluation rate difference | fail | 0.095297805642633 | 55 | Clue absent 24/58, present 28/55; direction +1. |
| Matched evaluation difference | fail | 0.096840659340659 | 113 | Matched 113/113 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.077115987460815 | 55 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 28/70, present 33/73; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.077115987460815. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25087. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25086

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25084](#phase-25084) · [Earlier phase 22086](../../question_series/browse/membrane_erasure.md#phase-22086) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0017310465347014 | 27 | Ordinary brier. N=256, baseline 0.2318443266, candidate 0.2335753732. |
| Ordinary midpoint, log loss | fail | -0.0038596565788106 | 27 | Ordinary log. N=256, baseline 0.6561076276, candidate 0.6599672842. |
| Sphere midpoint, Brier loss | fail | -0.0017390308670614 | 27 | Sphere brier. N=256, baseline 0.2319130507, candidate 0.2336520815. |
| Sphere midpoint, log loss | fail | -0.003891220033523 | 27 | Sphere log. N=256, baseline 0.6562638313, candidate 0.6601550513. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=256, baseline 0.2318443266, candidate 0.2335753732. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=256, baseline 0.6562638313, candidate 0.6601550513. Score -0.003891220033523. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25087

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25085](#phase-25085) · [Earlier phase 22087](../../question_series/browse/membrane_overlap.md#phase-22087) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00094870622570725 | 35 | Ordinary brier. N=113, baseline 0.2484760274, candidate 0.2494247337. |
| Ordinary midpoint, log loss | fail | -0.001951939563075 | 35 | Ordinary log. N=113, baseline 0.6900918176, candidate 0.6920437571. |
| Sphere midpoint, Brier loss | fail | -0.00095013538246014 | 35 | Sphere brier. N=113, baseline 0.2484773634, candidate 0.2494274988. |
| Sphere midpoint, log loss | fail | -0.0019548921986853 | 35 | Sphere log. N=113, baseline 0.6900945284, candidate 0.6920494206. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=113, baseline 0.2484760274, candidate 0.2494247337. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=113, baseline 0.6900945284, candidate 0.6920494206. Score -0.0019548921986853. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25088

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22088](../../question_series/browse/membrane_enrichment.md#phase-22088) · [Earlier phase 22088](../../question_series/browse/membrane_enrichment.md#phase-22088) (four_fail) · Follow [25089](#phase-25089) / [25090](#phase-25090)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00045655224933339 | 26 | Cross-fitted calibration. N=399, baseline 0.1983327578, candidate 0.1978762056. |
| Evaluation Brier loss | pass | 0.003426983909814 | 41 | Evaluation. N=369, baseline 0.2175208183, candidate 0.2140938344. |
| Evaluation squared angular loss | pass | 0.0051790034297758 | 41 | Evaluation angular loss. N=369, baseline 0.5330577367, candidate 0.5278787332. |
| Weakest evaluation block, Brier loss | fail | -0.0033622931770643 | 41 | Four block gains -0.003362293, 0.002283826, 0.005553105, 0.008686952. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1983327578, candidate 0.1978762056. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003362293, 0.002283826, 0.005553105, 0.008686952. Score -0.0033622931770643. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25089 and 25090. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25089

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25088](#phase-25088) · [Earlier phase 22089](../../question_series/browse/membrane_compression.md#phase-22089) (mixed) · Follow [25091](#phase-25091)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.087171678720974 | 71 | Clue absent 50/185, present 13/71; direction -1. |
| Evaluation rate difference | pass | 0.11610685003967 | 57 | Clue absent 65/199, present 12/57; direction -1. |
| Matched evaluation difference | pass | 0.11034940291906 | 256 | Matched 256/256 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.098562990390549 | 57 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 50/185, present 13/71; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.098562990390549. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25091. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 25090

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25088](#phase-25088) · [Earlier phase 22090](../../question_series/browse/membrane_sphere.md#phase-22090) (mixed) · Follow [25092](#phase-25092)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15781922525108 | 41 | Clue absent 36/102, present 8/41; direction -1. |
| Evaluation rate difference | pass | 0.16038647342995 | 23 | Clue absent 34/90, present 5/23; direction -1. |
| Matched evaluation difference | pass | 0.14200665773556 | 113 | Matched 113/113 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11690821256039 | 23 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 36/102, present 8/41; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11690821256039. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25092. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25091

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25089](#phase-25089) · [Earlier phase 22091](../../question_series/browse/membrane_erasure.md#phase-22091) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0038205719023881 | 67 | Ordinary brier. N=256, baseline 0.2115137773, candidate 0.2153343492. |
| Ordinary midpoint, log loss | fail | -0.010304673680904 | 67 | Ordinary log. N=256, baseline 0.6144524062, candidate 0.6247570799. |
| Sphere midpoint, Brier loss | fail | -0.0038214931149405 | 67 | Sphere brier. N=256, baseline 0.2115214621, candidate 0.2153429552. |
| Sphere midpoint, log loss | fail | -0.010317746472312 | 67 | Sphere log. N=256, baseline 0.6144716966, candidate 0.6247894431. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=256, baseline 0.2115137773, candidate 0.2153343492. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=256, baseline 0.6144716966, candidate 0.6247894431. Score -0.010317746472312. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25092

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25090](#phase-25090) · [Earlier phase 22092](../../question_series/browse/membrane_overlap.md#phase-22092) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0070690441620447 | 20 | Ordinary brier. N=113, baseline 0.2238359178, candidate 0.2167668736. |
| Ordinary midpoint, log loss | pass | 0.019008169241518 | 20 | Ordinary log. N=113, baseline 0.6391437516, candidate 0.6201355824. |
| Sphere midpoint, Brier loss | pass | 0.0080208381955686 | 20 | Sphere brier. N=113, baseline 0.2238220737, candidate 0.2158012355. |
| Sphere midpoint, log loss | pass | 0.022859841707043 | 20 | Sphere log. N=113, baseline 0.639101866, candidate 0.6162420242. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=113, baseline 0.2238359178, candidate 0.2167668736. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=113, baseline 0.639101866, candidate 0.6162420242. Score 0.022859841707043. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25093

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22093](../../question_series/browse/membrane_enrichment.md#phase-22093) · [Earlier phase 22093](../../question_series/browse/membrane_enrichment.md#phase-22093) (four_fail) · Follow [25094](#phase-25094) / [25095](#phase-25095)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00025040611215546 | 55 | Cross-fitted calibration. N=399, baseline 0.2331109683, candidate 0.2328605622. |
| Evaluation Brier loss | pass | 0.0022707001638183 | 79 | Evaluation. N=369, baseline 0.2408271449, candidate 0.2385564447. |
| Evaluation squared angular loss | pass | 0.0074401347368462 | 79 | Evaluation angular loss. N=369, baseline 0.5916297089, candidate 0.5841895742. |
| Weakest evaluation block, Brier loss | fail | -0.0099147726531469 | 79 | Four block gains -0.0004014884, 0.01247023, 0.004717721, -0.009914773. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2331109683, candidate 0.2328605622. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0004014884, 0.01247023, 0.004717721, -0.009914773. Score -0.0099147726531469. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25094 and 25095. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25094

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25093](#phase-25093) · [Earlier phase 22094](../../question_series/browse/membrane_compression.md#phase-22094) (incomplete) · Follow [25096](#phase-25096)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19628099173554 | 120 | Clue absent 30/120, present 54/121; direction +1. |
| Evaluation rate difference | pass | 0.11197478991597 | 119 | Clue absent 39/120, present 52/119; direction +1. |
| Matched evaluation difference | pass | 0.1109208427768 | 239 | Matched 239/239 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10357142857143 | 119 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/120, present 54/121; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10357142857143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25096. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25095

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25093](#phase-25093) · [Earlier phase 22095](../../question_series/browse/membrane_sphere.md#phase-22095) (mixed) · Follow [25097](#phase-25097)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075949367088608 | 79 | Clue absent 28/79, present 34/79; direction +1. |
| Evaluation rate difference | pass | 0.13846153846154 | 65 | Clue absent 24/65, present 33/65; direction +1. |
| Matched evaluation difference | pass | 0.14866828087167 | 130 | Matched 130/130 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12307692307692 | 65 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 28/79, present 34/79; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12307692307692. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25097. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25096

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25094](#phase-25094) · [Earlier phase 22096](../../question_series/browse/membrane_erasure.md#phase-22096) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00016428539866309 | 40 | Ordinary brier. N=239, baseline 0.233702473, candidate 0.2338667584. |
| Ordinary midpoint, log loss | fail | -0.00031001642641504 | 40 | Ordinary log. N=239, baseline 0.6600335285, candidate 0.660343545. |
| Sphere midpoint, Brier loss | fail | -0.0001760994201829 | 40 | Sphere brier. N=239, baseline 0.2337507493, candidate 0.2339268487. |
| Sphere midpoint, log loss | fail | -0.00035125045524942 | 40 | Sphere log. N=239, baseline 0.6601426013, candidate 0.6604938518. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=239, baseline 0.233702473, candidate 0.2338667584. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=239, baseline 0.6601426013, candidate 0.6604938518. Score -0.00035125045524942. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25097

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25095](#phase-25095) · [Earlier phase 22097](../../question_series/browse/membrane_overlap.md#phase-22097) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0022461150906713 | 46 | Ordinary brier. N=130, baseline 0.2459975377, candidate 0.2482436528. |
| Ordinary midpoint, log loss | fail | -0.0046789278535451 | 46 | Ordinary log. N=130, baseline 0.6850795143, candidate 0.6897584421. |
| Sphere midpoint, Brier loss | fail | -0.0022402907522989 | 46 | Sphere brier. N=130, baseline 0.2460033641, candidate 0.2482436549. |
| Sphere midpoint, log loss | fail | -0.0046669425293375 | 46 | Sphere log. N=130, baseline 0.6850915039, candidate 0.6897584464. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=130, baseline 0.2459975377, candidate 0.2482436528. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [receiver-localized potassium]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=130, baseline 0.6850915039, candidate 0.6897584464. Score -0.0046669425293375. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25098

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22098](../../question_series/browse/membrane_enrichment.md#phase-22098) · [Earlier phase 22098](../../question_series/browse/membrane_enrichment.md#phase-22098) (four_fail) · Follow [25099](#phase-25099) / [25100](#phase-25100)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0013052661400013 | 31 | Cross-fitted calibration. N=399, baseline 0.1972687329, candidate 0.1959634668. |
| Evaluation Brier loss | pass | 0.0027728212646486 | 46 | Evaluation. N=369, baseline 0.2175998215, candidate 0.2148270002. |
| Evaluation squared angular loss | pass | 0.0039042762657213 | 46 | Evaluation angular loss. N=369, baseline 0.5343129611, candidate 0.5304086849. |
| Weakest evaluation block, Brier loss | fail | -0.005598299929339 | 46 | Four block gains -0.0055983, 0.004352002, 0.004495469, 0.006534881. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1972687329, candidate 0.1959634668. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0055983, 0.004352002, 0.004495469, 0.006534881. Score -0.005598299929339. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25099 and 25100. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25099

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25098](#phase-25098) · [Earlier phase 22099](../../question_series/browse/membrane_compression.md#phase-22099) (mixed) · Follow [25101](#phase-25101)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.067878787878788 | 66 | Clue absent 49/175, present 14/66; direction -1. |
| Evaluation rate difference | pass | 0.13683683683684 | 54 | Clue absent 63/185, present 11/54; direction -1. |
| Matched evaluation difference | pass | 0.13551124269515 | 239 | Matched 239/239 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11831831831832 | 54 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 49/175, present 14/66; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11831831831832. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25101. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25100

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25098](#phase-25098) · [Earlier phase 22100](../../question_series/browse/membrane_sphere.md#phase-22100) (mixed) · Follow [25102](#phase-25102)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17818322981366 | 46 | Clue absent 37/112, present 7/46; direction -1. |
| Evaluation rate difference | pass | 0.11538461538462 | 26 | Clue absent 36/104, present 6/26; direction -1. |
| Matched evaluation difference | pass | 0.12327084680026 | 130 | Matched 130/130 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.076923076923077 | 26 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 37/112, present 7/46; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.076923076923077. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25102. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25101

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25099](#phase-25099) · [Earlier phase 22101](../../question_series/browse/membrane_erasure.md#phase-22101) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0015033826298722 | 66 | Ordinary brier. N=239, baseline 0.2144251937, candidate 0.2159285763. |
| Ordinary midpoint, log loss | fail | -0.0040652052687578 | 66 | Ordinary log. N=239, baseline 0.6203202489, candidate 0.6243854542. |
| Sphere midpoint, Brier loss | fail | -0.0015448025148357 | 66 | Sphere brier. N=239, baseline 0.214424558, candidate 0.2159693606. |
| Sphere midpoint, log loss | fail | -0.0041804629001742 | 66 | Sphere log. N=239, baseline 0.6203172967, candidate 0.6244977596. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=239, baseline 0.2144251937, candidate 0.2159285763. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=239, baseline 0.6203172967, candidate 0.6244977596. Score -0.0041804629001742. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25102

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25100](#phase-25100) · [Earlier phase 22102](../../question_series/browse/membrane_overlap.md#phase-22102) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0048122342204348 | 20 | Ordinary brier. N=130, baseline 0.2178909137, candidate 0.2130786795. |
| Ordinary midpoint, log loss | pass | 0.013911326675603 | 20 | Ordinary log. N=130, baseline 0.6271267306, candidate 0.613215404. |
| Sphere midpoint, Brier loss | pass | 0.0054963073962272 | 20 | Sphere brier. N=130, baseline 0.2179262143, candidate 0.2124299069. |
| Sphere midpoint, log loss | pass | 0.016898276456941 | 20 | Sphere log. N=130, baseline 0.6272186734, candidate 0.610320397. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=130, baseline 0.2178909137, candidate 0.2130786795. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=130, baseline 0.6272186734, candidate 0.610320397. Score 0.016898276456941. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25103

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22103](../../question_series/browse/membrane_enrichment.md#phase-22103) · [Earlier phase 22103](../../question_series/browse/membrane_enrichment.md#phase-22103) (four_fail) · Follow [25104](#phase-25104) / [25105](#phase-25105)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0016776878461375 | 52 | Cross-fitted calibration. N=399, baseline 0.2295614148, candidate 0.2278837269. |
| Evaluation Brier loss | pass | 0.0039143559593282 | 76 | Evaluation. N=369, baseline 0.2428062405, candidate 0.2388918846. |
| Evaluation squared angular loss | pass | 0.010160422629404 | 76 | Evaluation angular loss. N=369, baseline 0.5930870131, candidate 0.5829265904. |
| Weakest evaluation block, Brier loss | fail | -0.006893253461126 | 76 | Four block gains 0.003029151, 0.01228358, 0.0055753, -0.006893253. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2295614148, candidate 0.2278837269. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003029151, 0.01228358, 0.0055753, -0.006893253. Score -0.006893253461126. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25104 and 25105. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25104

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25103](#phase-25103) · [Earlier phase 22104](../../question_series/browse/membrane_compression.md#phase-22104) (four_fail) · Follow [25106](#phase-25106)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16793168880455 | 119 | Clue absent 28/119, present 50/124; direction +1. |
| Evaluation rate difference | pass | 0.18523795953263 | 116 | Clue absent 36/121, present 56/116; direction +1. |
| Matched evaluation difference | pass | 0.18194072979837 | 237 | Matched 237/237 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17661726987746 | 116 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 28/119, present 50/124; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17661726987746. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25106. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25105

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25103](#phase-25103) · [Earlier phase 22105](../../question_series/browse/membrane_sphere.md#phase-22105) (mixed) · Follow [25107](#phase-25107)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.125 | 76 | Clue absent 30/80, present 38/76; direction +1. |
| Evaluation rate difference | fail | 0.0045955882352941 | 64 | Clue absent 27/64, present 29/68; direction +1. |
| Matched evaluation difference | fail | 0.01615925058548 | 132 | Matched 132/132 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.011029411764706 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 30/80, present 38/76; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.011029411764706. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25107. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25106

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25104](#phase-25104) · [Earlier phase 22106](../../question_series/browse/membrane_erasure.md#phase-22106) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00071280594981846 | 38 | Ordinary brier. N=237, baseline 0.2361229829, candidate 0.2368357889. |
| Ordinary midpoint, log loss | fail | -0.0020048085146526 | 38 | Ordinary log. N=237, baseline 0.6648481141, candidate 0.6668529226. |
| Sphere midpoint, Brier loss | fail | -0.00093742479828154 | 38 | Sphere brier. N=237, baseline 0.2362007708, candidate 0.2371381956. |
| Sphere midpoint, log loss | fail | -0.0026806754828186 | 38 | Sphere log. N=237, baseline 0.6650223096, candidate 0.6677029851. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=237, baseline 0.2361229829, candidate 0.2368357889. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=237, baseline 0.6650223096, candidate 0.6677029851. Score -0.0026806754828186. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25107

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25105](#phase-25105) · [Earlier phase 22107](../../question_series/browse/membrane_overlap.md#phase-22107) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0031316811992809 | 21 | Ordinary brier. N=132, baseline 0.2452662878, candidate 0.248397969. |
| Ordinary midpoint, log loss | fail | -0.0062124265251473 | 21 | Ordinary log. N=132, baseline 0.6836585077, candidate 0.6898709342. |
| Sphere midpoint, Brier loss | fail | -0.0031821243555507 | 21 | Sphere brier. N=132, baseline 0.2452661124, candidate 0.2484482368. |
| Sphere midpoint, log loss | fail | -0.006313304974051 | 21 | Sphere log. N=132, baseline 0.6836583245, candidate 0.6899716295. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=132, baseline 0.2452662878, candidate 0.248397969. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=132, baseline 0.6836583245, candidate 0.6899716295. Score -0.006313304974051. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25108

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22108](../../question_series/browse/membrane_enrichment.md#phase-22108) · [Earlier phase 22108](../../question_series/browse/membrane_enrichment.md#phase-22108) (four_fail) · Follow [25109](#phase-25109) / [25110](#phase-25110)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00022145020899073 | 30 | Cross-fitted calibration. N=399, baseline 0.1928890426, candidate 0.1931104928. |
| Evaluation Brier loss | fail | -0.0024624504147809 | 44 | Evaluation. N=369, baseline 0.2186939208, candidate 0.2211563713. |
| Evaluation squared angular loss | fail | -0.0037761027878291 | 44 | Evaluation angular loss. N=369, baseline 0.5322174039, candidate 0.5359935067. |
| Weakest evaluation block, Brier loss | fail | -0.0059453461066913 | 44 | Four block gains 0.0009450454, 2.802707e-05, -0.005061597, -0.005945346. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1928890426, candidate 0.1931104928. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a ring topology]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0009450454, 2.802707e-05, -0.005061597, -0.005945346. Score -0.0059453461066913. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25109 and 25110. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25109

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25108](#phase-25108) · [Earlier phase 22109](../../question_series/browse/membrane_compression.md#phase-22109) (mixed) · Follow [25111](#phase-25111)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10931966449208 | 58 | Clue absent 34/185, present 17/58; direction +1. |
| Evaluation rate difference | fail | -0.044792626728111 | 62 | Clue absent 53/175, present 16/62; direction +1. |
| Matched evaluation difference | fail | -0.045253427292793 | 237 | Matched 237/237 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.060921658986175 | 62 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 34/185, present 17/58; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.060921658986175. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25111. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25110

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25108](#phase-25108) · [Earlier phase 22110](../../question_series/browse/membrane_sphere.md#phase-22110) (mixed) · Follow [25112](#phase-25112)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10146103896104 | 44 | Clue absent 37/112, present 19/44; direction +1. |
| Evaluation rate difference | fail | 0.046703296703297 | 28 | Clue absent 36/104, present 11/28; direction +1. |
| Matched evaluation difference | fail | 0.043637454981993 | 132 | Matched 132/132 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.010989010989011 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 37/112, present 19/44; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.010989010989011. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25112. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25111

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25109](#phase-25109) · [Earlier phase 22111](../../question_series/browse/membrane_erasure.md#phase-22111) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013850560514946 | 20 | Ordinary brier. N=237, baseline 0.2140704905, candidate 0.2154555465. |
| Ordinary midpoint, log loss | fail | -0.0059976146728301 | 20 | Ordinary log. N=237, baseline 0.6250059259, candidate 0.6310035406. |
| Sphere midpoint, Brier loss | fail | -0.0018151315397027 | 20 | Sphere brier. N=237, baseline 0.2140975561, candidate 0.2159126876. |
| Sphere midpoint, log loss | fail | -0.007693760309851 | 20 | Sphere log. N=237, baseline 0.6250895599, candidate 0.6327833202. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=237, baseline 0.2140704905, candidate 0.2154555465. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=237, baseline 0.6250895599, candidate 0.6327833202. Score -0.007693760309851. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25112

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25110](#phase-25110) · [Earlier phase 22112](../../question_series/browse/membrane_overlap.md#phase-22112) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00014264021294694 | 21 | Ordinary brier. N=132, baseline 0.2289199582, candidate 0.228777318. |
| Ordinary midpoint, log loss | pass | 0.00033152741159415 | 21 | Ordinary log. N=132, baseline 0.6503374247, candidate 0.6500058973. |
| Sphere midpoint, Brier loss | pass | 0.00014573562139381 | 21 | Sphere brier. N=132, baseline 0.2289195451, candidate 0.2287738095. |
| Sphere midpoint, log loss | pass | 0.00033812526528598 | 21 | Sphere log. N=132, baseline 0.6503365655, candidate 0.6499984402. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=132, baseline 0.2289199582, candidate 0.228777318. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=132, baseline 0.6503365655, candidate 0.6499984402. Score 0.00033812526528598. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25113

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22113](../../question_series/browse/membrane_enrichment.md#phase-22113) · [Earlier phase 22113](../../question_series/browse/membrane_enrichment.md#phase-22113) (four_pass) · Follow [25114](#phase-25114) / [25115](#phase-25115)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00074478198173478 | 17 | Cross-fitted calibration. N=399, baseline 0.2338881043, candidate 0.2346328862. |
| Evaluation Brier loss | fail | -0.0061936969677747 | 27 | Evaluation. N=369, baseline 0.2401686037, candidate 0.2463623007. |
| Evaluation squared angular loss | fail | -0.007732043217353 | 27 | Evaluation angular loss. N=369, baseline 0.5907861563, candidate 0.5985181995. |
| Weakest evaluation block, Brier loss | fail | -0.010748941214658 | 27 | Four block gains -0.006881373, -0.006336138, -0.0005642141, -0.01074894. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2338881043, candidate 0.2346328862. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a ring topology]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.006881373, -0.006336138, -0.0005642141, -0.01074894. Score -0.010748941214658. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25114 and 25115. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25114

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25113](#phase-25113) · [Earlier phase 22114](../../question_series/browse/membrane_compression.md#phase-22114) (four_fail) · Follow [25116](#phase-25116)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15654576856649 | 75 | Clue absent 65/193, present 37/75; direction +1. |
| Evaluation rate difference | fail | -0.091771214066976 | 53 | Clue absent 86/191, present 19/53; direction +1. |
| Matched evaluation difference | fail | -0.10575697358821 | 244 | Matched 244/244 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.11063913859528 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 65/193, present 37/75; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.11063913859528. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25116. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25115

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25113](#phase-25113) · [Earlier phase 22115](../../question_series/browse/membrane_sphere.md#phase-22115) (mixed) · Follow [25117](#phase-25117)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.043447293447293 | 27 | Clue absent 34/104, present 10/27; direction +1. |
| Evaluation rate difference | fail | 0.087223587223587 | 37 | Clue absent 28/88, present 15/37; direction +1. |
| Matched evaluation difference | pass | 0.10418733638548 | 125 | Matched 125/125 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.06019656019656 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 34/104, present 10/27; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.06019656019656. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25117. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 25116

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25114](#phase-25114) · [Earlier phase 22116](../../question_series/browse/membrane_erasure.md#phase-22116) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00013126648732059 | 37 | Ordinary brier. N=244, baseline 0.2515323764, candidate 0.2514011099. |
| Ordinary midpoint, log loss | pass | 0.00012914312647738 | 37 | Ordinary log. N=244, baseline 0.6968722494, candidate 0.6967431062. |
| Sphere midpoint, Brier loss | pass | 5.6672758192877e-05 | 37 | Sphere brier. N=244, baseline 0.2515390418, candidate 0.251482369. |
| Sphere midpoint, log loss | fail | -4.112728314376e-05 | 37 | Sphere log. N=244, baseline 0.6968886679, candidate 0.6969297951. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=244, baseline 0.2515323764, candidate 0.2514011099. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=244, baseline 0.6968886679, candidate 0.6969297951. Score -4.112728314376e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25117

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25115](#phase-25115) · [Earlier phase 22117](../../question_series/browse/membrane_overlap.md#phase-22117) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012672342011372 | 27 | Ordinary brier. N=125, baseline 0.2249507507, candidate 0.2262179849. |
| Ordinary midpoint, log loss | fail | -0.0028126098973735 | 27 | Ordinary log. N=125, baseline 0.642074431, candidate 0.6448870409. |
| Sphere midpoint, Brier loss | fail | -0.0012629421953684 | 27 | Sphere brier. N=125, baseline 0.2249539059, candidate 0.2262168481. |
| Sphere midpoint, log loss | fail | -0.0028032585389872 | 27 | Sphere log. N=125, baseline 0.642081302, candidate 0.6448845606. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=125, baseline 0.2249507507, candidate 0.2262179849. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [receiver-localized potassium]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=125, baseline 0.642081302, candidate 0.6448845606. Score -0.0028032585389872. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25118

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22118](../../question_series/browse/membrane_enrichment.md#phase-22118) · [Earlier phase 22118](../../question_series/browse/membrane_enrichment.md#phase-22118) (four_fail) · Follow [25119](#phase-25119) / [25120](#phase-25120)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0024515257894568 | 22 | Cross-fitted calibration. N=399, baseline 0.1957889379, candidate 0.1933374121. |
| Evaluation Brier loss | pass | 0.0029031238686728 | 39 | Evaluation. N=369, baseline 0.2177395819, candidate 0.214836458. |
| Evaluation squared angular loss | pass | 0.0058536041334367 | 39 | Evaluation angular loss. N=369, baseline 0.5337570177, candidate 0.5279034136. |
| Weakest evaluation block, Brier loss | fail | -0.0034441687753747 | 39 | Four block gains -0.003444169, 0.004725153, -0.003348435, 0.0121558. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1957889379, candidate 0.1933374121. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003444169, 0.004725153, -0.003348435, 0.0121558. Score -0.0034441687753747. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25119 and 25120. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25119

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25118](#phase-25118) · [Earlier phase 22119](../../question_series/browse/membrane_compression.md#phase-22119) (mixed) · Follow [25121](#phase-25121)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19128907622058 | 73 | Clue absent 56/195, present 7/73; direction -1. |
| Evaluation rate difference | pass | 0.15151515151515 | 55 | Clue absent 63/189, present 10/55; direction -1. |
| Matched evaluation difference | pass | 0.14515370151734 | 244 | Matched 244/244 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13333333333333 | 55 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 56/195, present 7/73; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25121. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25120

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25118](#phase-25118) · [Earlier phase 22120](../../question_series/browse/membrane_sphere.md#phase-22120) (mixed) · Follow [25122](#phase-25122)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.03288740245262 | 39 | Clue absent 30/92, present 14/39; direction +1. |
| Evaluation rate difference | fail | -0.08 | 25 | Clue absent 36/100, present 7/25; direction +1. |
| Matched evaluation difference | fail | -0.080479876160991 | 125 | Matched 125/125 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.12 | 25 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 30/92, present 14/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.12. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25122. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25121

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25119](#phase-25119) · [Earlier phase 22121](../../question_series/browse/membrane_erasure.md#phase-22121) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012042157891287 | 36 | Ordinary brier. N=244, baseline 0.209625481, candidate 0.2108296968. |
| Ordinary midpoint, log loss | fail | -0.0032434960956823 | 36 | Ordinary log. N=244, baseline 0.6096824732, candidate 0.6129259693. |
| Sphere midpoint, Brier loss | fail | -0.0011733526545448 | 36 | Sphere brier. N=244, baseline 0.2097125496, candidate 0.2108859022. |
| Sphere midpoint, log loss | fail | -0.0031331432091098 | 36 | Sphere log. N=244, baseline 0.6099494697, candidate 0.6130826129. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=244, baseline 0.209625481, candidate 0.2108296968. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=244, baseline 0.6099494697, candidate 0.6130826129. Score -0.0031331432091098. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25122

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25120](#phase-25120) · [Earlier phase 22122](../../question_series/browse/membrane_overlap.md#phase-22122) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012672342011372 | 27 | Ordinary brier. N=125, baseline 0.2262179849, candidate 0.2249507507. |
| Ordinary midpoint, log loss | pass | 0.0028126098973735 | 27 | Ordinary log. N=125, baseline 0.6448870409, candidate 0.642074431. |
| Sphere midpoint, Brier loss | pass | 0.0012629421953684 | 27 | Sphere brier. N=125, baseline 0.2262168481, candidate 0.2249539059. |
| Sphere midpoint, log loss | pass | 0.0028032585389872 | 27 | Sphere log. N=125, baseline 0.6448845606, candidate 0.642081302. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=125, baseline 0.2262179849, candidate 0.2249507507. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=125, baseline 0.6448845606, candidate 0.642081302. Score 0.0028032585389872. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
