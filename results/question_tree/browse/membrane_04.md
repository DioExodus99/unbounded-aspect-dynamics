# Membrane network and sham pulses · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25123

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22123](../../question_series/browse/membrane_enrichment.md#phase-22123) · [Earlier phase 22123](../../question_series/browse/membrane_enrichment.md#phase-22123) (four_pass) · Follow [25124](#phase-25124) / [25125](#phase-25125)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.001666273576468 | 53 | Cross-fitted calibration. N=399, baseline 0.2315133533, candidate 0.2298470797. |
| Evaluation Brier loss | pass | 0.00082304399641592 | 76 | Evaluation. N=369, baseline 0.2386202993, candidate 0.2377972553. |
| Evaluation squared angular loss | pass | 0.0042551379833951 | 76 | Evaluation angular loss. N=369, baseline 0.5864788402, candidate 0.5822237022. |
| Weakest evaluation block, Brier loss | fail | -0.0038431295824547 | 76 | Four block gains 0.005596949, -0.00384313, -0.003025591, 0.005890414. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2315133533, candidate 0.2298470797. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005596949, -0.00384313, -0.003025591, 0.005890414. Score -0.0038431295824547. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25124 and 25125. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25124

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25123](#phase-25123) · [Earlier phase 22124](../../question_series/browse/membrane_compression.md#phase-22124) (incomplete) · Follow [25126](#phase-25126)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10651289009498 | 110 | Clue absent 63/134, present 40/110; direction -1. |
| Evaluation rate difference | fail | 0.090566037735849 | 106 | Clue absent 52/106, present 52/130; direction -1. |
| Matched evaluation difference | fail | 0.094788416195666 | 236 | Matched 236/236 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.081132075471698 | 106 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 63/134, present 40/110; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.081132075471698. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25126. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25125

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25123](#phase-25123) · [Earlier phase 22125](../../question_series/browse/membrane_sphere.md#phase-22125) (mixed) · Follow [25127](#phase-25127)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1570619586942 | 76 | Clue absent 28/79, present 15/76; direction -1. |
| Evaluation rate difference | fail | 0.075113122171946 | 65 | Clue absent 24/65, present 20/68; direction -1. |
| Matched evaluation difference | fail | 0.076712178929297 | 133 | Matched 133/133 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.05972850678733 | 65 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 28/79, present 15/76; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.05972850678733. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25127. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25126

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25124](#phase-25124) · [Earlier phase 22126](../../question_series/browse/membrane_erasure.md#phase-22126) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0017857279173304 | 37 | Ordinary brier. N=236, baseline 0.2453494648, candidate 0.2471351927. |
| Ordinary midpoint, log loss | fail | -0.0037197367360038 | 37 | Ordinary log. N=236, baseline 0.6837849075, candidate 0.6875046442. |
| Sphere midpoint, Brier loss | fail | -0.0018425232831337 | 37 | Sphere brier. N=236, baseline 0.245353253, candidate 0.2471957763. |
| Sphere midpoint, log loss | fail | -0.0038483543240047 | 37 | Sphere log. N=236, baseline 0.6837926662, candidate 0.6876410205. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=236, baseline 0.2453494648, candidate 0.2471351927. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=236, baseline 0.6837926662, candidate 0.6876410205. Score -0.0038483543240047. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25127

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25125](#phase-25125) · [Earlier phase 22127](../../question_series/browse/membrane_overlap.md#phase-22127) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021320879866436 | 25 | Ordinary brier. N=133, baseline 0.2227695517, candidate 0.2249016397. |
| Ordinary midpoint, log loss | fail | -0.0059898000757025 | 25 | Ordinary log. N=133, baseline 0.6384169309, candidate 0.644406731. |
| Sphere midpoint, Brier loss | fail | -0.0024403826361457 | 25 | Sphere brier. N=133, baseline 0.2228621396, candidate 0.2253025223. |
| Sphere midpoint, log loss | fail | -0.0070809352727614 | 25 | Sphere log. N=133, baseline 0.6386570013, candidate 0.6457379365. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=133, baseline 0.2227695517, candidate 0.2249016397. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=133, baseline 0.6386570013, candidate 0.6457379365. Score -0.0070809352727614. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25128

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22128](../../question_series/browse/membrane_enrichment.md#phase-22128) · [Earlier phase 22128](../../question_series/browse/membrane_enrichment.md#phase-22128) (four_fail) · Follow [25129](#phase-25129) / [25130](#phase-25130)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0018935695324993 | 24 | Cross-fitted calibration. N=399, baseline 0.1994542, candidate 0.1975606305. |
| Evaluation Brier loss | pass | 0.0044816843040859 | 43 | Evaluation. N=369, baseline 0.2174786115, candidate 0.2129969272. |
| Evaluation squared angular loss | pass | 0.0079941735691975 | 43 | Evaluation angular loss. N=369, baseline 0.5341970667, candidate 0.5262028931. |
| Weakest evaluation block, Brier loss | pass | 0.00090907966841319 | 43 | Four block gains 0.002258896, 0.00195568, 0.0009090797, 0.01281321. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1994542, candidate 0.1975606305. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002258896, 0.00195568, 0.0009090797, 0.01281321. Score 0.00090907966841319. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25129 and 25130. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25129

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25128](#phase-25128) · [Earlier phase 22129](../../question_series/browse/membrane_compression.md#phase-22129) (incomplete) · Follow [25131](#phase-25131)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18385093167702 | 69 | Clue absent 55/175, present 9/69; direction -1. |
| Evaluation rate difference | pass | 0.18908320084791 | 51 | Clue absent 64/185, present 8/51; direction -1. |
| Matched evaluation difference | pass | 0.1837632565464 | 236 | Matched 236/236 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16947535771065 | 51 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 55/175, present 9/69; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16947535771065. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25131. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25130

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25128](#phase-25128) · [Earlier phase 22130](../../question_series/browse/membrane_sphere.md#phase-22130) (mixed) · Follow [25132](#phase-25132)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0022840531561462 | 43 | Clue absent 31/112, present 12/43; direction +1. |
| Evaluation rate difference | fail | -0.026193633952255 | 29 | Clue absent 35/104, present 9/29; direction +1. |
| Matched evaluation difference | fail | -0.0328173374613 | 133 | Matched 133/133 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.060676392572944 | 29 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 31/112, present 12/43; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.060676392572944. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25132. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25131

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25129](#phase-25129) · [Earlier phase 22131](../../question_series/browse/membrane_erasure.md#phase-22131) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00085470426211398 | 32 | Ordinary brier. N=236, baseline 0.2088592538, candidate 0.2097139581. |
| Ordinary midpoint, log loss | fail | -0.0021820264796739 | 32 | Ordinary log. N=236, baseline 0.6066282025, candidate 0.608810229. |
| Sphere midpoint, Brier loss | fail | -0.00083826039924145 | 32 | Sphere brier. N=236, baseline 0.2088206901, candidate 0.2096589505. |
| Sphere midpoint, log loss | fail | -0.0021081334722901 | 32 | Sphere log. N=236, baseline 0.6064841613, candidate 0.6085922948. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=236, baseline 0.2088592538, candidate 0.2097139581. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=236, baseline 0.6064841613, candidate 0.6085922948. Score -0.0021081334722901. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25132

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25130](#phase-25130) · [Earlier phase 22132](../../question_series/browse/membrane_overlap.md#phase-22132) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012823006377421 | 43 | Ordinary brier. N=133, baseline 0.2240518523, candidate 0.2227695517. |
| Ordinary midpoint, log loss | pass | 0.0027591351056984 | 43 | Ordinary log. N=133, baseline 0.641176066, candidate 0.6384169309. |
| Sphere midpoint, Brier loss | pass | 0.0011897595429548 | 43 | Sphere brier. N=133, baseline 0.2240518992, candidate 0.2228621396. |
| Sphere midpoint, log loss | pass | 0.0025191806937798 | 43 | Sphere log. N=133, baseline 0.6411761819, candidate 0.6386570013. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=133, baseline 0.2240518523, candidate 0.2227695517. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=133, baseline 0.6411761819, candidate 0.6386570013. Score 0.0025191806937798. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25133

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22133](../../question_series/browse/membrane_enrichment.md#phase-22133) · [Earlier phase 22133](../../question_series/browse/membrane_enrichment.md#phase-22133) (four_pass) · Follow [25134](#phase-25134) / [25135](#phase-25135)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.001945080834371 | 44 | Cross-fitted calibration. N=399, baseline 0.2303361466, candidate 0.2283910658. |
| Evaluation Brier loss | pass | 8.162164075759e-05 | 64 | Evaluation. N=369, baseline 0.239958083, candidate 0.2398764614. |
| Evaluation squared angular loss | pass | 0.0050443125870605 | 64 | Evaluation angular loss. N=369, baseline 0.5884531412, candidate 0.5834088287. |
| Weakest evaluation block, Brier loss | fail | -0.0065591346030959 | 64 | Four block gains 0.006662457, -0.006559135, -0.004825293, 0.006939425. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2303361466, candidate 0.2283910658. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.006662457, -0.006559135, -0.004825293, 0.006939425. Score -0.0065591346030959. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25134 and 25135. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25134

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25133](#phase-25133) · [Earlier phase 22134](../../question_series/browse/membrane_compression.md#phase-22134) (four_fail) · Follow [25136](#phase-25136)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10618760014791 | 122 | Clue absent 61/133, present 43/122; direction -1. |
| Evaluation rate difference | fail | 0.042689687945509 | 107 | Clue absent 49/107, present 49/118; direction -1. |
| Matched evaluation difference | fail | 0.046380090497738 | 225 | Matched 225/225 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.033343893552986 | 107 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 61/133, present 43/122; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.033343893552986. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25136. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25135

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25133](#phase-25133) · [Earlier phase 22135](../../question_series/browse/membrane_sphere.md#phase-22135) (mixed) · Follow [25137](#phase-25137)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1875 | 64 | Clue absent 30/80, present 12/64; direction -1. |
| Evaluation rate difference | pass | 0.134375 | 64 | Clue absent 27/64, present 23/80; direction -1. |
| Matched evaluation difference | pass | 0.12137593524252 | 144 | Matched 144/144 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11875 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/80, present 12/64; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11875. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25137. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25136

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25134](#phase-25134) · [Earlier phase 22136](../../question_series/browse/membrane_erasure.md#phase-22136) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0027860796016871 | 40 | Ordinary brier. N=225, baseline 0.2462925555, candidate 0.2490786351. |
| Ordinary midpoint, log loss | fail | -0.0060413562694051 | 40 | Ordinary log. N=225, baseline 0.6857621367, candidate 0.691803493. |
| Sphere midpoint, Brier loss | fail | -0.0029311388473993 | 40 | Sphere brier. N=225, baseline 0.2463013771, candidate 0.2492325159. |
| Sphere midpoint, log loss | fail | -0.0063780678853224 | 40 | Sphere log. N=225, baseline 0.6857806712, candidate 0.692158739. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=225, baseline 0.2462925555, candidate 0.2490786351. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=225, baseline 0.6857806712, candidate 0.692158739. Score -0.0063780678853224. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25137

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25135](#phase-25135) · [Earlier phase 22137](../../question_series/browse/membrane_overlap.md#phase-22137) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010355235600669 | 22 | Ordinary brier. N=144, baseline 0.2266832629, candidate 0.2256477393. |
| Ordinary midpoint, log loss | pass | 0.002633399446224 | 22 | Ordinary log. N=144, baseline 0.646105072, candidate 0.6434716725. |
| Sphere midpoint, Brier loss | pass | 0.0010105584586577 | 22 | Sphere brier. N=144, baseline 0.2268254206, candidate 0.2258148622. |
| Sphere midpoint, log loss | pass | 0.0025219774823234 | 22 | Sphere log. N=144, baseline 0.6464684915, candidate 0.643946514. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=144, baseline 0.2266832629, candidate 0.2256477393. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=144, baseline 0.6464684915, candidate 0.643946514. Score 0.0025219774823234. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25138

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22138](../../question_series/browse/membrane_enrichment.md#phase-22138) · [Earlier phase 22138](../../question_series/browse/membrane_enrichment.md#phase-22138) (four_fail) · Follow [25139](#phase-25139) / [25140](#phase-25140)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00092216378445528 | 44 | Cross-fitted calibration. N=399, baseline 0.1976308166, candidate 0.1967086529. |
| Evaluation Brier loss | fail | -4.5313993147694e-05 | 64 | Evaluation. N=369, baseline 0.216847179, candidate 0.216892493. |
| Evaluation squared angular loss | pass | 0.003667927674267 | 64 | Evaluation angular loss. N=369, baseline 0.5333450562, candidate 0.5296771285. |
| Weakest evaluation block, Brier loss | fail | -0.0041443814543932 | 64 | Four block gains 0.003747681, -0.004144381, -0.003976592, 0.00527511. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1976308166, candidate 0.1967086529. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003747681, -0.004144381, -0.003976592, 0.00527511. Score -0.0041443814543932. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25139 and 25140. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25139

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25138](#phase-25138) · [Earlier phase 22139](../../question_series/browse/membrane_compression.md#phase-22139) (four_fail) · Follow [25141](#phase-25141)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.032971773696536 | 122 | Clue absent 36/133, present 29/122; direction -1. |
| Evaluation rate difference | fail | -0.042531284650721 | 107 | Clue absent 29/107, present 37/118; direction -1. |
| Matched evaluation difference | fail | -0.038430115635998 | 225 | Matched 225/225 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.051877079043244 | 107 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 36/133, present 29/122; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.051877079043244. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25141. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25140

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25138](#phase-25138) · [Earlier phase 22140](../../question_series/browse/membrane_sphere.md#phase-22140) (mixed) · Follow [25142](#phase-25142)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1875 | 64 | Clue absent 30/80, present 12/64; direction -1. |
| Evaluation rate difference | pass | 0.134375 | 64 | Clue absent 27/64, present 23/80; direction -1. |
| Matched evaluation difference | pass | 0.12137593524252 | 144 | Matched 144/144 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11875 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/80, present 12/64; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11875. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25142. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25141

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25139](#phase-25139) · [Earlier phase 22141](../../question_series/browse/membrane_erasure.md#phase-22141) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0023703479131667 | 70 | Ordinary brier. N=225, baseline 0.2091249246, candidate 0.2114952725. |
| Ordinary midpoint, log loss | fail | -0.0061698509370702 | 70 | Ordinary log. N=225, baseline 0.60983903, candidate 0.6160088809. |
| Sphere midpoint, Brier loss | fail | -0.0023604653171267 | 70 | Sphere brier. N=225, baseline 0.2091281912, candidate 0.2114886566. |
| Sphere midpoint, log loss | fail | -0.0061579347264411 | 70 | Sphere log. N=225, baseline 0.609847762, candidate 0.6160056967. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=225, baseline 0.2091249246, candidate 0.2114952725. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=225, baseline 0.609847762, candidate 0.6160056967. Score -0.0061579347264411. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25142

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25140](#phase-25140) · [Earlier phase 22142](../../question_series/browse/membrane_overlap.md#phase-22142) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010355235600669 | 22 | Ordinary brier. N=144, baseline 0.2266832629, candidate 0.2256477393. |
| Ordinary midpoint, log loss | pass | 0.002633399446224 | 22 | Ordinary log. N=144, baseline 0.646105072, candidate 0.6434716725. |
| Sphere midpoint, Brier loss | pass | 0.0010105584586577 | 22 | Sphere brier. N=144, baseline 0.2268254206, candidate 0.2258148622. |
| Sphere midpoint, log loss | pass | 0.0025219774823234 | 22 | Sphere log. N=144, baseline 0.6464684915, candidate 0.643946514. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=144, baseline 0.2266832629, candidate 0.2256477393. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=144, baseline 0.6464684915, candidate 0.643946514. Score 0.0025219774823234. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25143

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22143](../../question_series/browse/membrane_enrichment.md#phase-22143) · [Earlier phase 22143](../../question_series/browse/membrane_enrichment.md#phase-22143) (mixed) · Follow [25144](#phase-25144) / [25145](#phase-25145)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.002884788254444 | 64 | Cross-fitted calibration. N=399, baseline 0.232743652, candidate 0.2298588637. |
| Evaluation Brier loss | fail | -9.7465934568386e-05 | 92 | Evaluation. N=369, baseline 0.2415178587, candidate 0.2416153247. |
| Evaluation squared angular loss | pass | 0.0039813359259485 | 92 | Evaluation angular loss. N=369, baseline 0.5933104105, candidate 0.5893290745. |
| Weakest evaluation block, Brier loss | fail | -0.0084631972681557 | 80 | Four block gains 0.005517626, -0.008463197, -0.000973487, 0.005850761. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.232743652, candidate 0.2298588637. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005517626, -0.008463197, -0.000973487, 0.005850761. Score -0.0084631972681557. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25144 and 25145. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25144

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25143](#phase-25143) · [Earlier phase 22144](../../question_series/browse/membrane_compression.md#phase-22144) (mixed) · Follow [25146](#phase-25146)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18540372670807 | 92 | Clue absent 48/105, present 25/92; direction -1. |
| Evaluation rate difference | fail | 0.086781609195402 | 87 | Clue absent 38/87, present 35/100; direction -1. |
| Matched evaluation difference | fail | 0.074647705235941 | 187 | Matched 187/187 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.075287356321839 | 87 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 48/105, present 25/92; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.075287356321839. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25146. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25145

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25143](#phase-25143) · [Earlier phase 22145](../../question_series/browse/membrane_sphere.md#phase-22145) (mixed) · Follow [25147](#phase-25147)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.078999211977935 | 94 | Clue absent 43/108, present 30/94; direction -1. |
| Evaluation rate difference | fail | 0.074829931972789 | 84 | Clue absent 38/84, present 37/98; direction -1. |
| Matched evaluation difference | fail | 0.089314194577352 | 182 | Matched 182/182 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.062925170068027 | 84 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 43/108, present 30/94; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.062925170068027. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25147. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25146

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25144](#phase-25144) · [Earlier phase 22146](../../question_series/browse/membrane_erasure.md#phase-22146) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00038646226497419 | 41 | Ordinary brier. N=187, baseline 0.2367404981, candidate 0.2363540358. |
| Ordinary midpoint, log loss | pass | 0.0016328412189011 | 41 | Ordinary log. N=187, baseline 0.66635728, candidate 0.6647244388. |
| Sphere midpoint, Brier loss | pass | 0.00039282854807357 | 41 | Sphere brier. N=187, baseline 0.236776075, candidate 0.2363832464. |
| Sphere midpoint, log loss | pass | 0.0016164728645987 | 41 | Sphere log. N=187, baseline 0.6664371425, candidate 0.6648206697. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=187, baseline 0.2367404981, candidate 0.2363540358. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=187, baseline 0.6664371425, candidate 0.6648206697. Score 0.0016164728645987. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25147

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25145](#phase-25145) · [Earlier phase 22147](../../question_series/browse/membrane_overlap.md#phase-22147) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00081190527572036 | 63 | Ordinary brier. N=182, baseline 0.2439570208, candidate 0.244768926. |
| Ordinary midpoint, log loss | fail | -0.0017111389640873 | 63 | Ordinary log. N=182, baseline 0.6812110321, candidate 0.682922171. |
| Sphere midpoint, Brier loss | fail | -0.00080083734036437 | 63 | Sphere brier. N=182, baseline 0.2439685445, candidate 0.2447693819. |
| Sphere midpoint, log loss | fail | -0.0016870958412136 | 63 | Sphere log. N=182, baseline 0.6812360651, candidate 0.682923161. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=182, baseline 0.2439570208, candidate 0.244768926. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [receiver-localized potassium]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=182, baseline 0.6812360651, candidate 0.682923161. Score -0.0016870958412136. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25148

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22148](../../question_series/browse/membrane_enrichment.md#phase-22148) · [Earlier phase 22148](../../question_series/browse/membrane_enrichment.md#phase-22148) (mixed) · Follow [25149](#phase-25149) / [25150](#phase-25150)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0014442222611243 | 33 | Cross-fitted calibration. N=399, baseline 0.1980475211, candidate 0.1966032988. |
| Evaluation Brier loss | pass | 0.0030211303884521 | 49 | Evaluation. N=369, baseline 0.2175733274, candidate 0.214552197. |
| Evaluation squared angular loss | pass | 0.0049394034097792 | 49 | Evaluation angular loss. N=369, baseline 0.5345251684, candidate 0.529585765. |
| Weakest evaluation block, Brier loss | fail | -0.0039086258173235 | 49 | Four block gains -0.003908626, 0.002804715, 0.005091661, 0.007347761. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1980475211, candidate 0.1966032988. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003908626, 0.002804715, 0.005091661, 0.007347761. Score -0.0039086258173235. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25149 and 25150. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25149

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25148](#phase-25148) · [Earlier phase 22149](../../question_series/browse/membrane_compression.md#phase-22149) (incomplete) · Follow [25151](#phase-25151)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14078874793161 | 49 | Clue absent 45/148, present 8/49; direction -1. |
| Evaluation rate difference | pass | 0.1016717325228 | 47 | Clue absent 47/140, present 11/47; direction -1. |
| Matched evaluation difference | pass | 0.10532375425992 | 187 | Matched 187/187 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.080395136778115 | 47 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 45/148, present 8/49; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.080395136778115. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25151. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25150

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25148](#phase-25148) · [Earlier phase 22150](../../question_series/browse/membrane_sphere.md#phase-22150) (mixed) · Follow [25152](#phase-25152)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.088614822427772 | 63 | Clue absent 41/139, present 13/63; direction -1. |
| Evaluation rate difference | pass | 0.16717510677242 | 33 | Clue absent 52/149, present 6/33; direction -1. |
| Matched evaluation difference | pass | 0.1680042351869 | 182 | Matched 182/182 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13687207646939 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 41/139, present 13/63; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13687207646939. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25152. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25151

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25149](#phase-25149) · [Earlier phase 22151](../../question_series/browse/membrane_erasure.md#phase-22151) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011320694070344 | 24 | Ordinary brier. N=187, baseline 0.213784483, candidate 0.2149165524. |
| Ordinary midpoint, log loss | fail | -0.0031770918228244 | 24 | Ordinary log. N=187, baseline 0.6187271667, candidate 0.6219042586. |
| Sphere midpoint, Brier loss | fail | -0.0011731292178103 | 24 | Sphere brier. N=187, baseline 0.2138116984, candidate 0.2149848276. |
| Sphere midpoint, log loss | fail | -0.0032817714001462 | 24 | Sphere log. N=187, baseline 0.6188011499, candidate 0.6220829213. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=187, baseline 0.213784483, candidate 0.2149165524. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=187, baseline 0.6188011499, candidate 0.6220829213. Score -0.0032817714001462. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25152

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25150](#phase-25150) · [Earlier phase 22152](../../question_series/browse/membrane_overlap.md#phase-22152) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0035228840557861 | 63 | Ordinary brier. N=182, baseline 0.2172075746, candidate 0.2207304586. |
| Ordinary midpoint, log loss | fail | -0.009270873986263 | 63 | Ordinary log. N=182, baseline 0.6258575895, candidate 0.6351284634. |
| Sphere midpoint, Brier loss | fail | -0.003590131057749 | 63 | Sphere brier. N=182, baseline 0.2172066135, candidate 0.2207967446. |
| Sphere midpoint, log loss | fail | -0.0094566283678473 | 63 | Sphere log. N=182, baseline 0.6258517626, candidate 0.635308391. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=182, baseline 0.2172075746, candidate 0.2207304586. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=182, baseline 0.6258517626, candidate 0.635308391. Score -0.0094566283678473. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25153

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22153](../../question_series/browse/membrane_enrichment.md#phase-22153) · [Earlier phase 22153](../../question_series/browse/membrane_enrichment.md#phase-22153) (mixed) · Follow [25154](#phase-25154) / [25155](#phase-25155)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0036986011972339 | 61 | Cross-fitted calibration. N=399, baseline 0.2327650978, candidate 0.2290664966. |
| Evaluation Brier loss | pass | 0.00018756617683738 | 87 | Evaluation. N=369, baseline 0.2427809892, candidate 0.242593423. |
| Evaluation squared angular loss | pass | 0.003824383434523 | 87 | Evaluation angular loss. N=369, baseline 0.5952700648, candidate 0.5914456814. |
| Weakest evaluation block, Brier loss | fail | -0.0066834160025387 | 80 | Four block gains 0.008494877, -0.006683416, -0.0009500289, 0.002254892. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2327650978, candidate 0.2290664966. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.008494877, -0.006683416, -0.0009500289, 0.002254892. Score -0.0066834160025387. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25154 and 25155. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25154

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25153](#phase-25153) · [Earlier phase 22154](../../question_series/browse/membrane_compression.md#phase-22154) (mixed) · Follow [25156](#phase-25156)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17199017199017 | 99 | Clue absent 46/111, present 24/99; direction -1. |
| Evaluation rate difference | fail | 0.091198725607328 | 81 | Clue absent 37/81, present 34/93; direction -1. |
| Matched evaluation difference | fail | 0.083300683470463 | 174 | Matched 174/174 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.078853046594982 | 81 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 46/111, present 24/99; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.078853046594982. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25156. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25155

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25153](#phase-25153) · [Earlier phase 22155](../../question_series/browse/membrane_sphere.md#phase-22155) (mixed) · Follow [25157](#phase-25157)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.084854631507776 | 87 | Clue absent 45/102, present 31/87; direction -1. |
| Evaluation rate difference | fail | 0.071428571428571 | 90 | Clue absent 39/90, present 38/105; direction -1. |
| Matched evaluation difference | fail | 0.072368421052632 | 195 | Matched 195/195 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.06031746031746 | 90 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 45/102, present 31/87; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.06031746031746. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25157. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25156

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25154](#phase-25154) · [Earlier phase 22156](../../question_series/browse/membrane_erasure.md#phase-22156) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0059813741405839 | 49 | Ordinary brier. N=174, baseline 0.2457054144, candidate 0.2397240402. |
| Ordinary midpoint, log loss | pass | 0.014048481497818 | 49 | Ordinary log. N=174, baseline 0.6855770529, candidate 0.6715285714. |
| Sphere midpoint, Brier loss | pass | 0.0061411356945231 | 49 | Sphere brier. N=174, baseline 0.2458231877, candidate 0.239682052. |
| Sphere midpoint, log loss | pass | 0.014459585410669 | 49 | Sphere log. N=174, baseline 0.6858534934, candidate 0.671393908. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=174, baseline 0.2457054144, candidate 0.2397240402. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=174, baseline 0.6858534934, candidate 0.671393908. Score 0.014459585410669. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25157

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25155](#phase-25155) · [Earlier phase 22157](../../question_series/browse/membrane_overlap.md#phase-22157) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00021334515786287 | 87 | Ordinary brier. N=195, baseline 0.2379194828, candidate 0.2377061377. |
| Ordinary midpoint, log loss | pass | 0.00045479734779663 | 87 | Ordinary log. N=195, baseline 0.668731735, candidate 0.6682769376. |
| Sphere midpoint, Brier loss | pass | 0.00021468222942539 | 87 | Sphere brier. N=195, baseline 0.2379176075, candidate 0.2377029253. |
| Sphere midpoint, log loss | pass | 0.00045756490631621 | 87 | Sphere log. N=195, baseline 0.6687277106, candidate 0.6682701457. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=195, baseline 0.2379194828, candidate 0.2377061377. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=195, baseline 0.6687277106, candidate 0.6682701457. Score 0.00045756490631621. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25158

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22158](../../question_series/browse/membrane_enrichment.md#phase-22158) · [Earlier phase 22158](../../question_series/browse/membrane_enrichment.md#phase-22158) (four_fail) · Follow [25159](#phase-25159) / [25160](#phase-25160)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00040091590034066 | 61 | Cross-fitted calibration. N=399, baseline 0.1963706617, candidate 0.1959697458. |
| Evaluation Brier loss | fail | -0.0015989489634347 | 87 | Evaluation. N=369, baseline 0.2159990191, candidate 0.2175979681. |
| Evaluation squared angular loss | fail | -0.00074087046609561 | 87 | Evaluation angular loss. N=369, baseline 0.5317452355, candidate 0.532486106. |
| Weakest evaluation block, Brier loss | fail | -0.0036400305194706 | 80 | Four block gains 0.00291683, -0.003013484, -0.003640031, -0.001904268. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1963706617, candidate 0.1959697458. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00291683, -0.003013484, -0.003640031, -0.001904268. Score -0.0036400305194706. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25159 and 25160. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25159

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25158](#phase-25158) · [Earlier phase 22159](../../question_series/browse/membrane_compression.md#phase-22159) (incomplete) · Follow [25161](#phase-25161)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10865410865411 | 99 | Clue absent 30/111, present 16/99; direction -1. |
| Evaluation rate difference | fail | -0.0079649542015133 | 81 | Clue absent 22/81, present 26/93; direction -1. |
| Matched evaluation difference | fail | -0.0081298158547734 | 174 | Matched 174/174 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.020310633213859 | 81 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 30/111, present 16/99; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.020310633213859. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25161. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25160

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25158](#phase-25158) · [Earlier phase 22160](../../question_series/browse/membrane_sphere.md#phase-22160) (mixed) · Follow [25162](#phase-25162)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.065584854631508 | 87 | Clue absent 36/102, present 25/87; direction -1. |
| Evaluation rate difference | fail | 0.053968253968254 | 90 | Clue absent 34/90, present 34/105; direction -1. |
| Matched evaluation difference | fail | 0.055701754385965 | 195 | Matched 195/195 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.042857142857143 | 90 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 36/102, present 25/87; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.042857142857143. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25162. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25161

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25159](#phase-25159) · [Earlier phase 22161](../../question_series/browse/membrane_erasure.md#phase-22161) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012037284482403 | 24 | Ordinary brier. N=174, baseline 0.2040776862, candidate 0.2052814146. |
| Ordinary midpoint, log loss | fail | -0.0033763170785408 | 24 | Ordinary log. N=174, baseline 0.601514605, candidate 0.6048909221. |
| Sphere midpoint, Brier loss | fail | -0.0011795412966573 | 24 | Sphere brier. N=174, baseline 0.204159783, candidate 0.2053393243. |
| Sphere midpoint, log loss | fail | -0.0033543723144349 | 24 | Sphere log. N=174, baseline 0.6017731242, candidate 0.6051274965. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=174, baseline 0.2040776862, candidate 0.2052814146. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=174, baseline 0.6017731242, candidate 0.6051274965. Score -0.0033543723144349. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25162

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25160](#phase-25160) · [Earlier phase 22162](../../question_series/browse/membrane_overlap.md#phase-22162) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010849078156239 | 50 | Ordinary brier. N=195, baseline 0.2272400812, candidate 0.2283249891. |
| Ordinary midpoint, log loss | fail | -0.0024711365680287 | 50 | Ordinary log. N=195, baseline 0.6469434106, candidate 0.6494145472. |
| Sphere midpoint, Brier loss | fail | -0.0010811931694635 | 50 | Sphere brier. N=195, baseline 0.2272455271, candidate 0.2283267203. |
| Sphere midpoint, log loss | fail | -0.0024632953028972 | 50 | Sphere log. N=195, baseline 0.6469558528, candidate 0.6494191481. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=195, baseline 0.2272400812, candidate 0.2283249891. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=195, baseline 0.6469558528, candidate 0.6494191481. Score -0.0024632953028972. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25163

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22163](../../question_series/browse/membrane_enrichment.md#phase-22163) · [Earlier phase 22163](../../question_series/browse/membrane_enrichment.md#phase-22163) (mixed) · Follow [25164](#phase-25164) / [25165](#phase-25165)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0029721849772978 | 56 | Cross-fitted calibration. N=399, baseline 0.2325398249, candidate 0.2295676399. |
| Evaluation Brier loss | pass | 0.0041280081843462 | 87 | Evaluation. N=369, baseline 0.2429943026, candidate 0.2388662944. |
| Evaluation squared angular loss | pass | 0.0092626079187763 | 87 | Evaluation angular loss. N=369, baseline 0.5943222457, candidate 0.5850596378. |
| Weakest evaluation block, Brier loss | fail | -0.0078651241676124 | 80 | Four block gains 0.001094733, 0.01421686, 0.0068436, -0.007865124. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2325398249, candidate 0.2295676399. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001094733, 0.01421686, 0.0068436, -0.007865124. Score -0.0078651241676124. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25164 and 25165. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25164

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25163](#phase-25163) · [Earlier phase 22164](../../question_series/browse/membrane_compression.md#phase-22164) (mixed) · Follow [25166](#phase-25166)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1653833277536 | 87 | Clue absent 27/87, present 49/103; direction +1. |
| Evaluation rate difference | pass | 0.11585944919278 | 65 | Clue absent 28/81, present 30/65; direction +1. |
| Matched evaluation difference | pass | 0.1059350132626 | 146 | Matched 146/146 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10047483380817 | 65 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 27/87, present 49/103; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10047483380817. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25166. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25165

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25163](#phase-25163) · [Earlier phase 22165](../../question_series/browse/membrane_sphere.md#phase-22165) (mixed) · Follow [25167](#phase-25167)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12527614138439 | 97 | Clue absent 31/112, present 39/97; direction +1. |
| Evaluation rate difference | pass | 0.12564641241112 | 104 | Clue absent 35/104, present 55/119; direction +1. |
| Matched evaluation difference | pass | 0.12760989010989 | 223 | Matched 223/223 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11603102779573 | 104 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 31/112, present 39/97; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11603102779573. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25167. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25166

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25164](#phase-25164) · [Earlier phase 22166](../../question_series/browse/membrane_erasure.md#phase-22166) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0053645299194731 | 39 | Ordinary brier. N=146, baseline 0.236435716, candidate 0.2310711861. |
| Ordinary midpoint, log loss | pass | 0.011891068893022 | 39 | Ordinary log. N=146, baseline 0.6655990263, candidate 0.6537079574. |
| Sphere midpoint, Brier loss | pass | 0.0055741991995319 | 39 | Sphere brier. N=146, baseline 0.2364323214, candidate 0.2308581222. |
| Sphere midpoint, log loss | pass | 0.012385833609129 | 39 | Sphere log. N=146, baseline 0.665591068, candidate 0.6532052344. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=146, baseline 0.236435716, candidate 0.2310711861. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=146, baseline 0.665591068, candidate 0.6532052344. Score 0.012385833609129. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25167

Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25165](#phase-25165) · [Earlier phase 22167](../../question_series/browse/membrane_overlap.md#phase-22167) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.1714324488488e-05 | 44 | Ordinary brier. N=223, baseline 0.2417713851, candidate 0.2417596707. |
| Ordinary midpoint, log loss | fail | -7.5076418164954e-05 | 44 | Ordinary log. N=223, baseline 0.6767509133, candidate 0.6768259898. |
| Sphere midpoint, Brier loss | fail | -4.6971541325158e-05 | 44 | Sphere brier. N=223, baseline 0.2418131848, candidate 0.2418601564. |
| Sphere midpoint, log loss | fail | -0.00022815780678143 | 44 | Sphere log. N=223, baseline 0.6768427097, candidate 0.6770708675. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=223, baseline 0.2417713851, candidate 0.2417596707. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=223, baseline 0.6768427097, candidate 0.6770708675. Score -0.00022815780678143. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25168

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22168](../../question_series/browse/membrane_enrichment.md#phase-22168) · [Earlier phase 22168](../../question_series/browse/membrane_enrichment.md#phase-22168) (mixed) · Follow [25169](#phase-25169) / [25170](#phase-25170)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0012825795208658 | 61 | Cross-fitted calibration. N=399, baseline 0.1976544086, candidate 0.1963718291. |
| Evaluation Brier loss | fail | -0.0033521687714062 | 89 | Evaluation. N=369, baseline 0.2175966579, candidate 0.2209488266. |
| Evaluation squared angular loss | fail | -0.0030936760570411 | 89 | Evaluation angular loss. N=369, baseline 0.5345475783, candidate 0.5376412544. |
| Weakest evaluation block, Brier loss | fail | -0.006486539193017 | 80 | Four block gains 0.0007245751, -0.002095969, -0.006486539, -0.005435118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1976544086, candidate 0.1963718291. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0007245751, -0.002095969, -0.006486539, -0.005435118. Score -0.006486539193017. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25169 and 25170. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25169

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25168](#phase-25168) · [Earlier phase 22169](../../question_series/browse/membrane_compression.md#phase-22169) (incomplete) · Follow [25171](#phase-25171)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.039937701635332 | 89 | Clue absent 29/101, present 22/89; direction -1. |
| Evaluation rate difference | fail | 0.070659361420744 | 67 | Clue absent 20/67, present 18/79; direction -1. |
| Matched evaluation difference | fail | 0.070738884289199 | 146 | Matched 146/146 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.055733988286416 | 67 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 29/101, present 22/89; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.055733988286416. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25171. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25170

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25168](#phase-25168) · [Earlier phase 22170](../../question_series/browse/membrane_sphere.md#phase-22170) (mixed) · Follow [25172](#phase-25172)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13448085419735 | 97 | Clue absent 37/112, present 19/97; direction -1. |
| Evaluation rate difference | fail | -0.0067873303167421 | 104 | Clue absent 36/104, present 42/119; direction -1. |
| Matched evaluation difference | fail | -0.0071107298274481 | 223 | Matched 223/223 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.016402714932127 | 104 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 37/112, present 19/97; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.016402714932127. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25172. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25171

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25169](#phase-25169) · [Earlier phase 22171](../../question_series/browse/membrane_erasure.md#phase-22171) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025729077557654 | 87 | Ordinary brier. N=146, baseline 0.1920117873, candidate 0.1894388795. |
| Ordinary midpoint, log loss | pass | 0.0065233118659083 | 87 | Ordinary log. N=146, baseline 0.5720200319, candidate 0.56549672. |
| Sphere midpoint, Brier loss | pass | 0.0025743122339819 | 87 | Sphere brier. N=146, baseline 0.1920106276, candidate 0.1894363154. |
| Sphere midpoint, log loss | pass | 0.0065301709847645 | 87 | Sphere log. N=146, baseline 0.5720169089, candidate 0.565486738. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=146, baseline 0.1920117873, candidate 0.1894388795. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=146, baseline 0.5720169089, candidate 0.565486738. Score 0.0065301709847645. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25172

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25170](#phase-25170) · [Earlier phase 22172](../../question_series/browse/membrane_overlap.md#phase-22172) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.001103301471775 | 33 | Ordinary brier. N=223, baseline 0.2359428309, candidate 0.2370461324. |
| Ordinary midpoint, log loss | fail | -0.0040024971111402 | 33 | Ordinary log. N=223, baseline 0.6686722324, candidate 0.6726747295. |
| Sphere midpoint, Brier loss | fail | -0.001532270160566 | 33 | Sphere brier. N=223, baseline 0.2360799315, candidate 0.2376122017. |
| Sphere midpoint, log loss | fail | -0.0055054599663167 | 33 | Sphere log. N=223, baseline 0.669046855, candidate 0.6745523149. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · at least one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=223, baseline 0.2359428309, candidate 0.2370461324. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=223, baseline 0.669046855, candidate 0.6745523149. Score -0.0055054599663167. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
