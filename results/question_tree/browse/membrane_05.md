# Membrane network and sham pulses · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25173

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22173](../../question_series/browse/membrane_enrichment.md#phase-22173) · [Earlier phase 22173](../../question_series/browse/membrane_enrichment.md#phase-22173) (four_fail) · Follow [25174](#phase-25174) / [25175](#phase-25175)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00014031218971827 | 45 | Cross-fitted calibration. N=399, baseline 0.2345008144, candidate 0.2346411266. |
| Evaluation Brier loss | fail | -0.0015277495056435 | 64 | Evaluation. N=369, baseline 0.2403026058, candidate 0.2418303553. |
| Evaluation squared angular loss | fail | -0.0017031736044847 | 64 | Evaluation angular loss. N=369, baseline 0.5911136025, candidate 0.5928167761. |
| Weakest evaluation block, Brier loss | fail | -0.0079968461892427 | 64 | Four block gains -4.500842e-05, -0.002549324, 0.00524134, -0.007996846. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2345008144, candidate 0.2346411266. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an 18 ms pulse interval]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -4.500842e-05, -0.002549324, 0.00524134, -0.007996846. Score -0.0079968461892427. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25174 and 25175. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25174

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25173](#phase-25173) · [Earlier phase 22174](../../question_series/browse/membrane_compression.md#phase-22174) (four_fail) · Follow [25176](#phase-25176)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.053171641791045 | 64 | Clue absent 49/134, present 20/64; direction -1. |
| Evaluation rate difference | fail | 0.072745901639344 | 64 | Clue absent 47/122, present 20/64; direction -1. |
| Matched evaluation difference | fail | 0.076803273781014 | 186 | Matched 186/186 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.057120901639344 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 49/134, present 20/64; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.057120901639344. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25176. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25175

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25173](#phase-25173) · [Earlier phase 22175](../../question_series/browse/membrane_sphere.md#phase-22175) (mixed) · Follow [25177](#phase-25177)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11222910216718 | 68 | Clue absent 56/133, present 21/68; direction -1. |
| Evaluation rate difference | fail | -0.035772357723577 | 60 | Clue absent 53/123, present 28/60; direction -1. |
| Matched evaluation difference | fail | -0.036856725146199 | 183 | Matched 183/183 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.052439024390244 | 60 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 56/133, present 21/68; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.052439024390244. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25177. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25176

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25174](#phase-25174) · [Earlier phase 22176](../../question_series/browse/membrane_erasure.md#phase-22176) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00088403368972972 | 58 | Ordinary brier. N=186, baseline 0.2298893947, candidate 0.2307734284. |
| Ordinary midpoint, log loss | fail | -0.0019510498000873 | 58 | Ordinary log. N=186, baseline 0.6522814464, candidate 0.6542324962. |
| Sphere midpoint, Brier loss | fail | -0.00088534729214385 | 58 | Sphere brier. N=186, baseline 0.22988876, candidate 0.2307741073. |
| Sphere midpoint, log loss | fail | -0.0019540597017416 | 58 | Sphere log. N=186, baseline 0.6522799503, candidate 0.65423401. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=186, baseline 0.2298893947, candidate 0.2307734284. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [receiver-localized potassium]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=186, baseline 0.6522799503, candidate 0.65423401. Score -0.0019540597017416. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25177

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25175](#phase-25175) · [Earlier phase 22177](../../question_series/browse/membrane_overlap.md#phase-22177) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00079530104488468 | 22 | Ordinary brier. N=183, baseline 0.2516078701, candidate 0.250812569. |
| Ordinary midpoint, log loss | pass | 0.0014984148061143 | 22 | Ordinary log. N=183, baseline 0.6969122449, candidate 0.6954138301. |
| Sphere midpoint, Brier loss | pass | 0.0007336115374677 | 22 | Sphere brier. N=183, baseline 0.2516449274, candidate 0.2509113159. |
| Sphere midpoint, log loss | pass | 0.0013567921171909 | 22 | Sphere log. N=183, baseline 0.6969936198, candidate 0.6956368277. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=183, baseline 0.2516078701, candidate 0.250812569. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=183, baseline 0.6969936198, candidate 0.6956368277. Score 0.0013567921171909. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25178

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22178](../../question_series/browse/membrane_enrichment.md#phase-22178) · [Earlier phase 22178](../../question_series/browse/membrane_enrichment.md#phase-22178) (four_fail) · Follow [25179](#phase-25179) / [25180](#phase-25180)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0017141471317854 | 36 | Cross-fitted calibration. N=399, baseline 0.1971561737, candidate 0.1954420266. |
| Evaluation Brier loss | pass | 0.0038054839914669 | 54 | Evaluation. N=369, baseline 0.2140479811, candidate 0.2102424971. |
| Evaluation squared angular loss | pass | 0.0059404785864953 | 54 | Evaluation angular loss. N=369, baseline 0.5268964497, candidate 0.5209559711. |
| Weakest evaluation block, Brier loss | fail | -0.0022122382358953 | 54 | Four block gains -0.002212238, 0.00661382, 0.005620593, 0.00396403. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1971561737, candidate 0.1954420266. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.002212238, 0.00661382, 0.005620593, 0.00396403. Score -0.0022122382358953. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25179 and 25180. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25179

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25178](#phase-25178) · [Earlier phase 22179](../../question_series/browse/membrane_compression.md#phase-22179) (mixed) · Follow [25181](#phase-25181)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1679802955665 | 58 | Clue absent 38/140, present 6/58; direction -1. |
| Evaluation rate difference | pass | 0.1852773826458 | 38 | Clue absent 43/148, present 4/38; direction -1. |
| Matched evaluation difference | pass | 0.1721697317083 | 186 | Matched 186/186 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15896159317212 | 38 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 38/140, present 6/58; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15896159317212. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25181. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25180

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25178](#phase-25178) · [Earlier phase 22180](../../question_series/browse/membrane_sphere.md#phase-22180) (mixed) · Follow [25182](#phase-25182)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.04875283446712 | 54 | Clue absent 48/147, present 15/54; direction -1. |
| Evaluation rate difference | fail | 0.087639311043566 | 42 | Clue absent 56/141, present 13/42; direction -1. |
| Matched evaluation difference | fail | 0.095538072981682 | 183 | Matched 183/183 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.063829787234043 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 48/147, present 15/54; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.063829787234043. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25182. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25181

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25179](#phase-25179) · [Earlier phase 22181](../../question_series/browse/membrane_erasure.md#phase-22181) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0025078281502159 | 9 | Ordinary brier. N=186, baseline 0.1854499383, candidate 0.1879577665. |
| Ordinary midpoint, log loss | fail | -0.0068893529342189 | 9 | Ordinary log. N=186, baseline 0.5550623696, candidate 0.5619517226. |
| Sphere midpoint, Brier loss | fail | -0.0024519474816156 | 9 | Sphere brier. N=186, baseline 0.1853803461, candidate 0.1878322936. |
| Sphere midpoint, log loss | fail | -0.0068023057959207 | 9 | Sphere log. N=186, baseline 0.5547831806, candidate 0.5615854864. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=186, baseline 0.1854499383, candidate 0.1879577665. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=186, baseline 0.5547831806, candidate 0.5615854864. Score -0.0068023057959207. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25182

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25180](#phase-25180) · [Earlier phase 22182](../../question_series/browse/membrane_overlap.md#phase-22182) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0018490825588928 | 54 | Ordinary brier. N=183, baseline 0.2380209281, candidate 0.2398700107. |
| Ordinary midpoint, log loss | fail | -0.0044456395888383 | 54 | Ordinary log. N=183, baseline 0.6696053305, candidate 0.6740509701. |
| Sphere midpoint, Brier loss | fail | -0.0018886014838501 | 54 | Sphere brier. N=183, baseline 0.2380237486, candidate 0.23991235. |
| Sphere midpoint, log loss | fail | -0.0045422977642732 | 54 | Sphere log. N=183, baseline 0.6696118653, candidate 0.674154163. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=183, baseline 0.2380209281, candidate 0.2398700107. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=183, baseline 0.6696118653, candidate 0.674154163. Score -0.0045422977642732. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25183

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22183](../../question_series/browse/membrane_enrichment.md#phase-22183) · [Earlier phase 22183](../../question_series/browse/membrane_enrichment.md#phase-22183) (mixed) · Follow [25184](#phase-25184) / [25185](#phase-25185)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0016356251434681 | 67 | Cross-fitted calibration. N=399, baseline 0.2352589378, candidate 0.2336233127. |
| Evaluation Brier loss | pass | 0.0024461228006392 | 96 | Evaluation. N=369, baseline 0.2422600277, candidate 0.2398139049. |
| Evaluation squared angular loss | pass | 0.0074352836832248 | 96 | Evaluation angular loss. N=369, baseline 0.594518157, candidate 0.5870828733. |
| Weakest evaluation block, Brier loss | fail | -0.012521982775441 | 80 | Four block gains 0.00448116, 0.01243416, 0.003774616, -0.01252198. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2352589378, candidate 0.2336233127. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00448116, 0.01243416, 0.003774616, -0.01252198. Score -0.012521982775441. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25184 and 25185. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25184

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25183](#phase-25183) · [Earlier phase 22184](../../question_series/browse/membrane_compression.md#phase-22184) (mixed) · Follow [25186](#phase-25186)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19345238095238 | 96 | Clue absent 28/98, present 46/96; direction +1. |
| Evaluation rate difference | fail | 0.09729609929078 | 94 | Clue absent 31/94, present 41/96; direction +1. |
| Matched evaluation difference | fail | 0.097709295744989 | 190 | Matched 190/190 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.08665780141844 | 94 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 28/98, present 46/96; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.08665780141844. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25186. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25185

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25183](#phase-25183) · [Earlier phase 22185](../../question_series/browse/membrane_sphere.md#phase-22185) (mixed) · Follow [25187](#phase-25187)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10681645087586 | 101 | Clue absent 30/101, present 42/104; direction +1. |
| Evaluation rate difference | pass | 0.14835164835165 | 88 | Clue absent 32/91, present 44/88; direction +1. |
| Matched evaluation difference | pass | 0.1499373433584 | 179 | Matched 179/179 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13698801198801 | 88 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/101, present 42/104; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13698801198801. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25187. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25186

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25184](#phase-25184) · [Earlier phase 22186](../../question_series/browse/membrane_erasure.md#phase-22186) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0016925722869785 | 21 | Ordinary brier. N=190, baseline 0.2329998225, candidate 0.2346923948. |
| Ordinary midpoint, log loss | fail | -0.0034782273966751 | 21 | Ordinary log. N=190, baseline 0.6585501136, candidate 0.662028341. |
| Sphere midpoint, Brier loss | fail | -0.001699752440212 | 21 | Sphere brier. N=190, baseline 0.2329947373, candidate 0.2346944898. |
| Sphere midpoint, log loss | fail | -0.0034958229231983 | 21 | Sphere log. N=190, baseline 0.6585389366, candidate 0.6620347596. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=190, baseline 0.2329998225, candidate 0.2346923948. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=190, baseline 0.6585389366, candidate 0.6620347596. Score -0.0034958229231983. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25187

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25185](#phase-25185) · [Earlier phase 22187](../../question_series/browse/membrane_overlap.md#phase-22187) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.6101082897654e-05 | 29 | Ordinary brier. N=179, baseline 0.2464347107, candidate 0.2463886096. |
| Ordinary midpoint, log loss | pass | 9.5240533836471e-05 | 29 | Ordinary log. N=179, baseline 0.6862107761, candidate 0.6861155355. |
| Sphere midpoint, Brier loss | pass | 4.5094160538356e-05 | 29 | Sphere brier. N=179, baseline 0.2464638185, candidate 0.2464187243. |
| Sphere midpoint, log loss | pass | 9.2931529598994e-05 | 29 | Sphere log. N=179, baseline 0.6862737944, candidate 0.6861808628. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=179, baseline 0.2464347107, candidate 0.2463886096. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [receiver-localized potassium]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=179, baseline 0.6862737944, candidate 0.6861808628. Score 9.2931529598994e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25188

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22188](../../question_series/browse/membrane_enrichment.md#phase-22188) · [Earlier phase 22188](../../question_series/browse/membrane_enrichment.md#phase-22188) (mixed) · Follow [25189](#phase-25189) / [25190](#phase-25190)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 7.6740386716345e-05 | 33 | Cross-fitted calibration. N=399, baseline 0.1992327138, candidate 0.1991559734. |
| Evaluation Brier loss | pass | 0.0035328813267885 | 53 | Evaluation. N=369, baseline 0.2184484739, candidate 0.2149155925. |
| Evaluation squared angular loss | pass | 0.0053501819056885 | 53 | Evaluation angular loss. N=369, baseline 0.5361574993, candidate 0.5308073174. |
| Weakest evaluation block, Brier loss | fail | -0.0035695884890644 | 53 | Four block gains -0.003569588, 0.003849491, 0.005012297, 0.007931374. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1992327138, candidate 0.1991559734. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003569588, 0.003849491, 0.005012297, 0.007931374. Score -0.0035695884890644. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25189 and 25190. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25189

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25188](#phase-25188) · [Earlier phase 22189](../../question_series/browse/membrane_compression.md#phase-22189) (mixed) · Follow [25191](#phase-25191)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11160176635889 | 53 | Clue absent 45/141, present 11/53; direction -1. |
| Evaluation rate difference | fail | 0.087169751621579 | 43 | Clue absent 47/147, present 10/43; direction -1. |
| Matched evaluation difference | fail | 0.080555162853046 | 190 | Matched 190/190 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.06391393766809 | 43 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 45/141, present 11/53; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.06391393766809. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25191. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25190

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25188](#phase-25188) · [Earlier phase 22190](../../question_series/browse/membrane_sphere.md#phase-22190) (mixed) · Follow [25192](#phase-25192)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11133039238449 | 59 | Clue absent 41/146, present 10/59; direction -1. |
| Evaluation rate difference | pass | 0.1770079939094 | 37 | Clue absent 52/142, present 7/37; direction -1. |
| Matched evaluation difference | pass | 0.16789374684112 | 179 | Matched 179/179 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14998096688238 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 41/146, present 10/59; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14998096688238. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25192. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25191

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25189](#phase-25189) · [Earlier phase 22191](../../question_series/browse/membrane_erasure.md#phase-22191) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0016058773326716 | 10 | Ordinary brier. N=190, baseline 0.2089153948, candidate 0.2105212722. |
| Ordinary midpoint, log loss | fail | -0.0036706081667682 | 10 | Ordinary log. N=190, baseline 0.6081863523, candidate 0.6118569604. |
| Sphere midpoint, Brier loss | fail | -0.0015570348481206 | 10 | Sphere brier. N=190, baseline 0.2089097213, candidate 0.2104667561. |
| Sphere midpoint, log loss | fail | -0.003558337067378 | 10 | Sphere log. N=190, baseline 0.6081705141, candidate 0.6117288512. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=190, baseline 0.2089153948, candidate 0.2105212722. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=190, baseline 0.6081705141, candidate 0.6117288512. Score -0.003558337067378. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25192

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25190](#phase-25190) · [Earlier phase 22192](../../question_series/browse/membrane_overlap.md#phase-22192) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0029592870675711 | 29 | Ordinary brier. N=179, baseline 0.2238809186, candidate 0.2209216315. |
| Ordinary midpoint, log loss | pass | 0.0090790741176379 | 29 | Ordinary log. N=179, baseline 0.6407301029, candidate 0.6316510288. |
| Sphere midpoint, Brier loss | pass | 0.0032489644872079 | 29 | Sphere brier. N=179, baseline 0.2238943176, candidate 0.2206453531. |
| Sphere midpoint, log loss | pass | 0.010170641196862 | 29 | Sphere log. N=179, baseline 0.6407594414, candidate 0.6305888002. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=179, baseline 0.2238809186, candidate 0.2209216315. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=179, baseline 0.6407594414, candidate 0.6305888002. Score 0.010170641196862. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25193

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22193](../../question_series/browse/membrane_enrichment.md#phase-22193) · [Earlier phase 22193](../../question_series/browse/membrane_enrichment.md#phase-22193) (four_fail) · Follow [25194](#phase-25194) / [25195](#phase-25195)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00078715067905114 | 40 | Cross-fitted calibration. N=399, baseline 0.2329010329, candidate 0.2321138822. |
| Evaluation Brier loss | fail | -0.00074589245238268 | 65 | Evaluation. N=369, baseline 0.2420688924, candidate 0.2428147849. |
| Evaluation squared angular loss | fail | -0.00054458623058484 | 65 | Evaluation angular loss. N=369, baseline 0.5936327753, candidate 0.5941773615. |
| Weakest evaluation block, Brier loss | fail | -0.0060257595033965 | 65 | Four block gains -0.0006159353, -0.002472013, 0.006900366, -0.00602576. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2329010329, candidate 0.2321138822. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an 18 ms pulse interval]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0006159353, -0.002472013, 0.006900366, -0.00602576. Score -0.0060257595033965. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25194 and 25195. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25194

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25193](#phase-25193) · [Earlier phase 22194](../../question_series/browse/membrane_compression.md#phase-22194) (four_fail) · Follow [25196](#phase-25196)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.095169946332737 | 65 | Clue absent 48/129, present 18/65; direction -1. |
| Evaluation rate difference | fail | 0.0047494063242095 | 63 | Clue absent 51/127, present 25/63; direction -1. |
| Matched evaluation difference | fail | 0.004104419545596 | 190 | Matched 190/190 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.011123609548806 | 63 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 48/129, present 18/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.011123609548806. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25196. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25195

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25193](#phase-25193) · [Earlier phase 22195](../../question_series/browse/membrane_sphere.md#phase-22195) (mixed) · Follow [25197](#phase-25197)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.069759896171317 | 67 | Clue absent 57/138, present 23/67; direction -1. |
| Evaluation rate difference | fail | 0.038205056960267 | 61 | Clue absent 49/118, present 23/61; direction -1. |
| Matched evaluation difference | fail | 0.043225699619142 | 179 | Matched 179/179 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.021811614337316 | 61 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 57/138, present 23/67; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.021811614337316. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25197. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25196

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25194](#phase-25194) · [Earlier phase 22196](../../question_series/browse/membrane_erasure.md#phase-22196) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0021010321701538 | 65 | Ordinary brier. N=190, baseline 0.2437815931, candidate 0.2416805609. |
| Ordinary midpoint, log loss | pass | 0.0044632404891759 | 65 | Ordinary log. N=190, baseline 0.681343227, candidate 0.6768799865. |
| Sphere midpoint, Brier loss | pass | 0.0020617455161516 | 65 | Sphere brier. N=190, baseline 0.2438097926, candidate 0.2417480471. |
| Sphere midpoint, log loss | pass | 0.0043745792683103 | 65 | Sphere log. N=190, baseline 0.6814083399, candidate 0.6770337606. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=190, baseline 0.2437815931, candidate 0.2416805609. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=190, baseline 0.6814083399, candidate 0.6770337606. Score 0.0043745792683103. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25197

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25195](#phase-25195) · [Earlier phase 22197](../../question_series/browse/membrane_overlap.md#phase-22197) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00021168121566417 | 59 | Ordinary brier. N=179, baseline 0.2402527669, candidate 0.2404644481. |
| Ordinary midpoint, log loss | fail | -0.0004424981943737 | 59 | Ordinary log. N=179, baseline 0.6735123443, candidate 0.6739548425. |
| Sphere midpoint, Brier loss | fail | -0.00021058576367547 | 59 | Sphere brier. N=179, baseline 0.2402541081, candidate 0.2404646938. |
| Sphere midpoint, log loss | fail | -0.00044016004998315 | 59 | Sphere log. N=179, baseline 0.6735151951, candidate 0.6739553552. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=179, baseline 0.2402527669, candidate 0.2404644481. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [receiver-localized potassium]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=179, baseline 0.6735151951, candidate 0.6739553552. Score -0.00044016004998315. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25198

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22198](../../question_series/browse/membrane_enrichment.md#phase-22198) · [Earlier phase 22198](../../question_series/browse/membrane_enrichment.md#phase-22198) (mixed) · Follow [25199](#phase-25199) / [25200](#phase-25200)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0014454881166884 | 33 | Cross-fitted calibration. N=399, baseline 0.1972935782, candidate 0.19584809. |
| Evaluation Brier loss | pass | 0.0021015397083074 | 53 | Evaluation. N=369, baseline 0.218080082, candidate 0.2159785423. |
| Evaluation squared angular loss | pass | 0.002835771229506 | 53 | Evaluation angular loss. N=369, baseline 0.5350498715, candidate 0.5322141003. |
| Weakest evaluation block, Brier loss | fail | -0.004952337549204 | 53 | Four block gains -0.004952338, 0.004303908, 0.003192764, 0.00457016. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1972935782, candidate 0.19584809. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004952338, 0.004303908, 0.003192764, 0.00457016. Score -0.004952337549204. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25199 and 25200. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25199

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25198](#phase-25198) · [Earlier phase 22199](../../question_series/browse/membrane_compression.md#phase-22199) (mixed) · Follow [25201](#phase-25201)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.06195637628797 | 53 | Clue absent 38/141, present 11/53; direction -1. |
| Evaluation rate difference | pass | 0.17449770605917 | 43 | Clue absent 53/147, present 8/43; direction -1. |
| Matched evaluation difference | pass | 0.17197376267144 | 190 | Matched 190/190 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15124189210568 | 43 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 38/141, present 11/53; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15124189210568. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25201. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25200

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25198](#phase-25198) · [Earlier phase 22200](../../question_series/browse/membrane_sphere.md#phase-22200) (mixed) · Follow [25202](#phase-25202)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15927559786394 | 59 | Clue absent 48/146, present 10/59; direction -1. |
| Evaluation rate difference | fail | 0.080700418728588 | 37 | Clue absent 46/142, present 9/37; direction -1. |
| Matched evaluation difference | fail | 0.079995904995905 | 179 | Matched 179/179 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.053673391701561 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 48/146, present 10/59; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.053673391701561. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25202. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25201

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25199](#phase-25199) · [Earlier phase 22201](../../question_series/browse/membrane_erasure.md#phase-22201) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0020225132662929 | 53 | Ordinary brier. N=190, baseline 0.2205930358, candidate 0.222615549. |
| Ordinary midpoint, log loss | fail | -0.0055053619966179 | 53 | Ordinary log. N=190, baseline 0.6339654392, candidate 0.6394708012. |
| Sphere midpoint, Brier loss | fail | -0.0020576772401708 | 53 | Sphere brier. N=190, baseline 0.2205933202, candidate 0.2226509975. |
| Sphere midpoint, log loss | fail | -0.0056042112240067 | 53 | Sphere log. N=190, baseline 0.633964755, candidate 0.6395689662. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=190, baseline 0.2205930358, candidate 0.222615549. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=190, baseline 0.633964755, candidate 0.6395689662. Score -0.0056042112240067. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25202

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25200](#phase-25200) · [Earlier phase 22202](../../question_series/browse/membrane_overlap.md#phase-22202) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00034661930677726 | 19 | Ordinary brier. N=179, baseline 0.2120523899, candidate 0.2117057706. |
| Ordinary midpoint, log loss | pass | 0.0008021599785949 | 19 | Ordinary log. N=179, baseline 0.6149419222, candidate 0.6141397622. |
| Sphere midpoint, Brier loss | pass | 0.00032893748962462 | 19 | Sphere brier. N=179, baseline 0.2120731882, candidate 0.2117442507. |
| Sphere midpoint, log loss | pass | 0.00074797778785451 | 19 | Sphere log. N=179, baseline 0.6149977739, candidate 0.6142497961. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=179, baseline 0.2120523899, candidate 0.2117057706. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=179, baseline 0.6149977739, candidate 0.6142497961. Score 0.00074797778785451. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25203

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22203](../../question_series/browse/membrane_enrichment.md#phase-22203) · [Earlier phase 22203](../../question_series/browse/membrane_enrichment.md#phase-22203) (mixed) · Follow [25204](#phase-25204) / [25205](#phase-25205)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0018849542248198 | 66 | Cross-fitted calibration. N=399, baseline 0.2310804024, candidate 0.2291954482. |
| Evaluation Brier loss | pass | 0.0033396401199662 | 91 | Evaluation. N=369, baseline 0.2430021267, candidate 0.2396624866. |
| Evaluation squared angular loss | pass | 0.0089458956406389 | 91 | Evaluation angular loss. N=369, baseline 0.594147023, candidate 0.5852011274. |
| Weakest evaluation block, Brier loss | fail | -0.0077304120207172 | 80 | Four block gains 0.00368362, 0.01176761, 0.004073547, -0.007730412. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2310804024, candidate 0.2291954482. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00368362, 0.01176761, 0.004073547, -0.007730412. Score -0.0077304120207172. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25204 and 25205. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25204

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25203](#phase-25203) · [Earlier phase 22204](../../question_series/browse/membrane_compression.md#phase-22204) (four_fail) · Follow [25206](#phase-25206)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16030361391186 | 91 | Clue absent 22/91, present 39/97; direction +1. |
| Evaluation rate difference | pass | 0.16737884314747 | 95 | Clue absent 32/101, present 46/95; direction +1. |
| Matched evaluation difference | pass | 0.16402403612787 | 196 | Matched 196/196 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.156852527358 | 95 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 22/91, present 39/97; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.156852527358. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25206. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25205

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25203](#phase-25203) · [Earlier phase 22205](../../question_series/browse/membrane_sphere.md#phase-22205) (mixed) · Follow [25207](#phase-25207)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14239482200647 | 103 | Clue absent 36/108, present 49/103; direction +1. |
| Evaluation rate difference | fail | 0.069154628143392 | 84 | Clue absent 31/84, present 39/89; direction +1. |
| Matched evaluation difference | fail | 0.076088385787382 | 173 | Matched 173/173 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.05724986623863 | 84 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 36/108, present 49/103; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.05724986623863. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25207. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25206

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25204](#phase-25204) · [Earlier phase 22206](../../question_series/browse/membrane_erasure.md#phase-22206) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00084611748954733 | 29 | Ordinary brier. N=196, baseline 0.2400905159, candidate 0.2409366334. |
| Ordinary midpoint, log loss | fail | -0.0020255294026137 | 29 | Ordinary log. N=196, baseline 0.6733065921, candidate 0.6753321215. |
| Sphere midpoint, Brier loss | fail | -0.00091845356810291 | 29 | Sphere brier. N=196, baseline 0.2401712097, candidate 0.2410896633. |
| Sphere midpoint, log loss | fail | -0.0022380723010489 | 29 | Sphere log. N=196, baseline 0.6734894355, candidate 0.6757275078. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=196, baseline 0.2400905159, candidate 0.2409366334. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=196, baseline 0.6734894355, candidate 0.6757275078. Score -0.0022380723010489. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25207

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25205](#phase-25205) · [Earlier phase 22207](../../question_series/browse/membrane_overlap.md#phase-22207) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0038901131028235 | 26 | Ordinary brier. N=173, baseline 0.2397099314, candidate 0.2436000445. |
| Ordinary midpoint, log loss | fail | -0.0077999196764708 | 26 | Ordinary log. N=173, baseline 0.6723612034, candidate 0.680161123. |
| Sphere midpoint, Brier loss | fail | -0.0039109546325255 | 26 | Sphere brier. N=173, baseline 0.2397097481, candidate 0.2436207027. |
| Sphere midpoint, log loss | fail | -0.0078403042732045 | 26 | Sphere log. N=173, baseline 0.6723608363, candidate 0.6802011406. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=173, baseline 0.2397099314, candidate 0.2436000445. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=173, baseline 0.6723608363, candidate 0.6802011406. Score -0.0078403042732045. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25208

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22208](../../question_series/browse/membrane_enrichment.md#phase-22208) · [Earlier phase 22208](../../question_series/browse/membrane_enrichment.md#phase-22208) (four_fail) · Follow [25209](#phase-25209) / [25210](#phase-25210)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00039919850543579 | 42 | Cross-fitted calibration. N=399, baseline 0.194562265, candidate 0.1941630665. |
| Evaluation Brier loss | fail | -0.0028572818626272 | 60 | Evaluation. N=369, baseline 0.2205193309, candidate 0.2233766128. |
| Evaluation squared angular loss | fail | -0.0048183011631795 | 60 | Evaluation angular loss. N=369, baseline 0.5365273286, candidate 0.5413456297. |
| Weakest evaluation block, Brier loss | fail | -0.011864392245745 | 60 | Four block gains 0.001819054, -0.004387842, 0.00430259, -0.01186439. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.194562265, candidate 0.1941630665. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an 18 ms pulse interval]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001819054, -0.004387842, 0.00430259, -0.01186439. Score -0.011864392245745. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25209 and 25210. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25209

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25208](#phase-25208) · [Earlier phase 22209](../../question_series/browse/membrane_compression.md#phase-22209) (four_fail) · Follow [25211](#phase-25211)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14114583333333 | 60 | Clue absent 33/128, present 7/60; direction -1. |
| Evaluation rate difference | fail | -0.018841911764706 | 68 | Clue absent 39/128, present 22/68; direction -1. |
| Matched evaluation difference | fail | -0.017099911073052 | 196 | Matched 196/196 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.033547794117647 | 68 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 33/128, present 7/60; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.033547794117647. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25211. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25210

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25208](#phase-25208) · [Earlier phase 22210](../../question_series/browse/membrane_sphere.md#phase-22210) (mixed) · Follow [25212](#phase-25212)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.018185451638689 | 72 | Clue absent 45/139, present 22/72; direction -1. |
| Evaluation rate difference | fail | 0.074023199023199 | 56 | Clue absent 40/117, present 15/56; direction -1. |
| Matched evaluation difference | fail | 0.063950748203134 | 173 | Matched 173/173 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.056166056166056 | 56 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 45/139, present 22/72; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.056166056166056. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25212. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25211

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25209](#phase-25209) · [Earlier phase 22211](../../question_series/browse/membrane_erasure.md#phase-22211) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021895966042269 | 14 | Ordinary brier. N=196, baseline 0.2256021608, candidate 0.2277917574. |
| Ordinary midpoint, log loss | fail | -0.00727454821076 | 14 | Ordinary log. N=196, baseline 0.6524499444, candidate 0.6597244926. |
| Sphere midpoint, Brier loss | fail | -0.00238814679452 | 14 | Sphere brier. N=196, baseline 0.225908946, candidate 0.2282970928. |
| Sphere midpoint, log loss | fail | -0.0081682578910358 | 14 | Sphere log. N=196, baseline 0.6535233699, candidate 0.6616916278. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=196, baseline 0.2256021608, candidate 0.2277917574. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=196, baseline 0.6535233699, candidate 0.6616916278. Score -0.0081682578910358. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25212

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25210](#phase-25210) · [Earlier phase 22212](../../question_series/browse/membrane_overlap.md#phase-22212) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00022756307087354 | 57 | Ordinary brier. N=173, baseline 0.216591145, candidate 0.2163635819. |
| Ordinary midpoint, log loss | pass | 0.00050849822379995 | 57 | Ordinary log. N=173, baseline 0.6247016005, candidate 0.6241931022. |
| Sphere midpoint, Brier loss | pass | 0.00022629381393457 | 57 | Sphere brier. N=173, baseline 0.2165909361, candidate 0.2163646422. |
| Sphere midpoint, log loss | pass | 0.00050568669717921 | 57 | Sphere log. N=173, baseline 0.6247011109, candidate 0.6241954242. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=173, baseline 0.216591145, candidate 0.2163635819. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=173, baseline 0.6247011109, candidate 0.6241954242. Score 0.00050568669717921. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25213

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22213](../../question_series/browse/membrane_enrichment.md#phase-22213) · [Earlier phase 22213](../../question_series/browse/membrane_enrichment.md#phase-22213) (four_pass) · Follow [25214](#phase-25214) / [25215](#phase-25215)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0016735290752176 | 63 | Cross-fitted calibration. N=399, baseline 0.235260185, candidate 0.233586656. |
| Evaluation Brier loss | fail | -0.00055536561014807 | 92 | Evaluation. N=369, baseline 0.2413235561, candidate 0.2418789217. |
| Evaluation squared angular loss | pass | 0.003074313311869 | 92 | Evaluation angular loss. N=369, baseline 0.5929727525, candidate 0.5898984392. |
| Weakest evaluation block, Brier loss | fail | -0.0059485576594271 | 80 | Four block gains 0.007958982, -0.005948558, -0.005031869, 0.002722451. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.235260185, candidate 0.233586656. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.007958982, -0.005948558, -0.005031869, 0.002722451. Score -0.0059485576594271. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25214 and 25215. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25214

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25213](#phase-25213) · [Earlier phase 22214](../../question_series/browse/membrane_compression.md#phase-22214) (four_fail) · Follow [25216](#phase-25216)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.089941972920696 | 94 | Clue absent 45/110, present 30/94; direction -1. |
| Evaluation rate difference | pass | 0.11025385764062 | 82 | Clue absent 40/82, present 37/98; direction -1. |
| Matched evaluation difference | pass | 0.1013908245126 | 180 | Matched 180/180 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.098058735689398 | 82 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 45/110, present 30/94; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.098058735689398. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25216. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 25215

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25213](#phase-25213) · [Earlier phase 22215](../../question_series/browse/membrane_sphere.md#phase-22215) (mixed) · Follow [25217](#phase-25217)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17486281131279 | 92 | Clue absent 46/103, present 25/92; direction -1. |
| Evaluation rate difference | fail | 0.054494382022472 | 89 | Clue absent 36/89, present 35/100; direction -1. |
| Matched evaluation difference | fail | 0.056661316211878 | 189 | Matched 189/189 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.043258426966292 | 89 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 46/103, present 25/92; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.043258426966292. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25217. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25216

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25214](#phase-25214) · [Earlier phase 22216](../../question_series/browse/membrane_erasure.md#phase-22216) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0064748274960011 | 55 | Ordinary brier. N=180, baseline 0.2467957243, candidate 0.2532705518. |
| Ordinary midpoint, log loss | fail | -0.013836653576726 | 55 | Ordinary log. N=180, baseline 0.6869222532, candidate 0.7007589068. |
| Sphere midpoint, Brier loss | fail | -0.0064655499362373 | 55 | Sphere brier. N=180, baseline 0.2468117282, candidate 0.2532772781. |
| Sphere midpoint, log loss | fail | -0.0138208162192 | 55 | Sphere log. N=180, baseline 0.6869566801, candidate 0.7007774963. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.2467957243, candidate 0.2532705518. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=180, baseline 0.6869566801, candidate 0.7007774963. Score -0.0138208162192. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25217

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25215](#phase-25215) · [Earlier phase 22217](../../question_series/browse/membrane_overlap.md#phase-22217) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00037499688495524 | 21 | Ordinary brier. N=189, baseline 0.2342933832, candidate 0.2339183863. |
| Ordinary midpoint, log loss | pass | 0.00070147270082566 | 21 | Ordinary log. N=189, baseline 0.6614400352, candidate 0.6607385625. |
| Sphere midpoint, Brier loss | pass | 0.00035056354226709 | 21 | Sphere brier. N=189, baseline 0.2343211044, candidate 0.2339705408. |
| Sphere midpoint, log loss | pass | 0.00064552928308281 | 21 | Sphere log. N=189, baseline 0.6615039243, candidate 0.660858395. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=189, baseline 0.2342933832, candidate 0.2339183863. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=189, baseline 0.6615039243, candidate 0.660858395. Score 0.00064552928308281. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25218

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22218](../../question_series/browse/membrane_enrichment.md#phase-22218) · [Earlier phase 22218](../../question_series/browse/membrane_enrichment.md#phase-22218) (four_fail) · Follow [25219](#phase-25219) / [25220](#phase-25220)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0020052704511772 | 32 | Cross-fitted calibration. N=399, baseline 0.1996424982, candidate 0.1976372278. |
| Evaluation Brier loss | pass | 0.0011755074033832 | 55 | Evaluation. N=369, baseline 0.2183369991, candidate 0.2171614917. |
| Evaluation squared angular loss | pass | 0.0014378597279612 | 55 | Evaluation angular loss. N=369, baseline 0.5356662185, candidate 0.5342283588. |
| Weakest evaluation block, Brier loss | fail | -0.0036911945589208 | 55 | Four block gains -0.003691195, 0.0008776716, -0.001467175, 0.008262589. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1996424982, candidate 0.1976372278. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003691195, 0.0008776716, -0.001467175, 0.008262589. Score -0.0036911945589208. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25219 and 25220. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25219

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25218](#phase-25218) · [Earlier phase 22219](../../question_series/browse/membrane_compression.md#phase-22219) (mixed) · Follow [25221](#phase-25221)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19768151311775 | 55 | Clue absent 43/149, present 5/55; direction -1. |
| Evaluation rate difference | fail | 0.087032812774171 | 41 | Clue absent 46/139, present 10/41; direction -1. |
| Matched evaluation difference | fail | 0.090310045473336 | 180 | Matched 180/180 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.062642568871732 | 41 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 43/149, present 5/55; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.062642568871732. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25221. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25220

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25218](#phase-25218) · [Earlier phase 22220](../../question_series/browse/membrane_sphere.md#phase-22220) (mixed) · Follow [25222](#phase-25222)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.030892448512586 | 57 | Clue absent 43/138, present 16/57; direction -1. |
| Evaluation rate difference | pass | 0.17384615384615 | 39 | Clue absent 53/150, present 7/39; direction -1. |
| Matched evaluation difference | pass | 0.17780151946819 | 189 | Matched 189/189 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14820512820513 | 39 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 43/138, present 16/57; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14820512820513. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25222. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25221

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25219](#phase-25219) · [Earlier phase 22221](../../question_series/browse/membrane_erasure.md#phase-22221) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0037878833479777 | 13 | Ordinary brier. N=180, baseline 0.2178550531, candidate 0.2216429364. |
| Ordinary midpoint, log loss | fail | -0.0096853518177472 | 13 | Ordinary log. N=180, baseline 0.6297608705, candidate 0.6394462223. |
| Sphere midpoint, Brier loss | fail | -0.0036602229308253 | 13 | Sphere brier. N=180, baseline 0.2181197763, candidate 0.2217799993. |
| Sphere midpoint, log loss | fail | -0.0094224190747501 | 13 | Sphere log. N=180, baseline 0.6306761367, candidate 0.6400985558. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.2178550531, candidate 0.2216429364. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=180, baseline 0.6306761367, candidate 0.6400985558. Score -0.0094224190747501. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25222

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25220](#phase-25220) · [Earlier phase 22222](../../question_series/browse/membrane_overlap.md#phase-22222) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0015860621534216 | 57 | Ordinary brier. N=189, baseline 0.2160492748, candidate 0.217635337. |
| Ordinary midpoint, log loss | fail | -0.0038631823866335 | 57 | Ordinary log. N=189, baseline 0.6234400644, candidate 0.6273032468. |
| Sphere midpoint, Brier loss | fail | -0.0016189913436579 | 57 | Sphere brier. N=189, baseline 0.2160478453, candidate 0.2176668367. |
| Sphere midpoint, log loss | fail | -0.0039484613215499 | 57 | Sphere log. N=189, baseline 0.6234365757, candidate 0.627385037. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=189, baseline 0.2160492748, candidate 0.217635337. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=189, baseline 0.6234365757, candidate 0.627385037. Score -0.0039484613215499. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
