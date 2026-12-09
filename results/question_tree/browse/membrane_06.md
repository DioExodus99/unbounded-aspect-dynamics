# Membrane network and sham pulses · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25223

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22223](../../question_series/browse/membrane_enrichment.md#phase-22223) · [Earlier phase 22223](../../question_series/browse/membrane_enrichment.md#phase-22223) (four_pass) · Follow [25224](#phase-25224) / [25225](#phase-25225)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00098202582458351 | 55 | Cross-fitted calibration. N=399, baseline 0.2364597136, candidate 0.2354776878. |
| Evaluation Brier loss | fail | -0.00012893939182074 | 79 | Evaluation. N=369, baseline 0.2399489264, candidate 0.2400778658. |
| Evaluation squared angular loss | pass | 0.0031675106256688 | 79 | Evaluation angular loss. N=369, baseline 0.5909430038, candidate 0.5877754932. |
| Weakest evaluation block, Brier loss | fail | -0.0057337225826577 | 79 | Four block gains 0.005041692, -0.005733723, -0.003775508, 0.005524617. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2364597136, candidate 0.2354776878. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005041692, -0.005733723, -0.003775508, 0.005524617. Score -0.0057337225826577. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25224 and 25225. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25224

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25223](#phase-25223) · [Earlier phase 22224](../../question_series/browse/membrane_compression.md#phase-22224) (four_fail) · Follow [25226](#phase-25226)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11345084585354 | 79 | Clue absent 46/107, present 25/79; direction -1. |
| Evaluation rate difference | pass | 0.14003123373243 | 85 | Clue absent 45/85, present 44/113; direction -1. |
| Matched evaluation difference | pass | 0.14163147166869 | 198 | Matched 198/198 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12826652785008 | 85 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 46/107, present 25/79; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12826652785008. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25226. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25225

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25223](#phase-25223) · [Earlier phase 22225](../../question_series/browse/membrane_sphere.md#phase-22225) (mixed) · Follow [25227](#phase-25227)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14415447011109 | 106 | Clue absent 45/106, present 30/107; direction -1. |
| Evaluation rate difference | fail | 0.031053351573187 | 85 | Clue absent 31/86, present 28/85; direction -1. |
| Matched evaluation difference | fail | 0.026888794839239 | 171 | Matched 171/171 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.019288645690834 | 85 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 45/106, present 30/107; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.019288645690834. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25227. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25226

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25224](#phase-25224) · [Earlier phase 22226](../../question_series/browse/membrane_erasure.md#phase-22226) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012963872711108 | 26 | Ordinary brier. N=198, baseline 0.2499958267, candidate 0.251292214. |
| Ordinary midpoint, log loss | fail | -0.0028872872662656 | 26 | Ordinary log. N=198, baseline 0.6933530408, candidate 0.6962403281. |
| Sphere midpoint, Brier loss | fail | -0.0013969364624054 | 26 | Sphere brier. N=198, baseline 0.2500225744, candidate 0.2514195109. |
| Sphere midpoint, log loss | fail | -0.0031370799429423 | 26 | Sphere log. N=198, baseline 0.6934103189, candidate 0.6965473989. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=198, baseline 0.2499958267, candidate 0.251292214. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=198, baseline 0.6934103189, candidate 0.6965473989. Score -0.0031370799429423. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25227

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25225](#phase-25225) · [Earlier phase 22227](../../question_series/browse/membrane_overlap.md#phase-22227) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00084878394865545 | 24 | Ordinary brier. N=171, baseline 0.2262223168, candidate 0.2270711008. |
| Ordinary midpoint, log loss | fail | -0.0018500283366746 | 24 | Ordinary log. N=171, baseline 0.6448112242, candidate 0.6466612525. |
| Sphere midpoint, Brier loss | fail | -0.00085388920755708 | 24 | Sphere brier. N=171, baseline 0.2262198183, candidate 0.2270737075. |
| Sphere midpoint, log loss | fail | -0.0018643268952161 | 24 | Sphere log. N=171, baseline 0.6448072503, candidate 0.6466715772. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=171, baseline 0.2262223168, candidate 0.2270711008. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [receiver-localized potassium]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=171, baseline 0.6448072503, candidate 0.6466715772. Score -0.0018643268952161. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25228

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22228](../../question_series/browse/membrane_enrichment.md#phase-22228) · [Earlier phase 22228](../../question_series/browse/membrane_enrichment.md#phase-22228) (mixed) · Follow [25229](#phase-25229) / [25230](#phase-25230)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.001345731135553 | 33 | Cross-fitted calibration. N=399, baseline 0.1972871876, candidate 0.1959414565. |
| Evaluation Brier loss | pass | 0.0052563238494294 | 55 | Evaluation. N=369, baseline 0.2198568853, candidate 0.2146005615. |
| Evaluation squared angular loss | pass | 0.0078176185713171 | 55 | Evaluation angular loss. N=369, baseline 0.5365710669, candidate 0.5287534484. |
| Weakest evaluation block, Brier loss | fail | -0.00017569838177153 | 55 | Four block gains -0.0001756984, 0.003815492, 0.006556055, 0.01047346. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1972871876, candidate 0.1959414565. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001756984, 0.003815492, 0.006556055, 0.01047346. Score -0.00017569838177153. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25229 and 25230. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25229

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25228](#phase-25228) · [Earlier phase 22229](../../question_series/browse/membrane_compression.md#phase-22229) (four_fail) · Follow [25231](#phase-25231)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.156262749898 | 57 | Clue absent 36/129, present 7/57; direction -1. |
| Evaluation rate difference | pass | 0.21093372036768 | 39 | Clue absent 58/159, present 6/39; direction -1. |
| Matched evaluation difference | pass | 0.20517472112368 | 198 | Matched 198/198 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18529269472666 | 39 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 36/129, present 7/57; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18529269472666. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25231. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25230

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25228](#phase-25228) · [Earlier phase 22230](../../question_series/browse/membrane_sphere.md#phase-22230) (mixed) · Follow [25232](#phase-25232)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.061910241657077 | 55 | Clue absent 50/158, present 14/55; direction -1. |
| Evaluation rate difference | fail | 0.047091932457786 | 41 | Clue absent 41/130, present 11/41; direction -1. |
| Matched evaluation difference | fail | 0.049465634373524 | 171 | Matched 171/171 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022701688555347 | 41 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 50/158, present 14/55; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022701688555347. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25232. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25231

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25229](#phase-25229) · [Earlier phase 22231](../../question_series/browse/membrane_erasure.md#phase-22231) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00033394207944723 | 19 | Ordinary brier. N=198, baseline 0.2212417813, candidate 0.2209078392. |
| Ordinary midpoint, log loss | pass | 0.00089147453811389 | 19 | Ordinary log. N=198, baseline 0.6347387338, candidate 0.6338472593. |
| Sphere midpoint, Brier loss | pass | 0.00033393609776855 | 19 | Sphere brier. N=198, baseline 0.2212764527, candidate 0.2209425166. |
| Sphere midpoint, log loss | pass | 0.00090196890102945 | 19 | Sphere log. N=198, baseline 0.6348066051, candidate 0.6339046362. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=198, baseline 0.2212417813, candidate 0.2209078392. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=198, baseline 0.6348066051, candidate 0.6339046362. Score 0.00090196890102945. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25232

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25230](#phase-25230) · [Earlier phase 22232](../../question_series/browse/membrane_overlap.md#phase-22232) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012681840989486 | 55 | Ordinary brier. N=171, baseline 0.2112765094, candidate 0.2125446935. |
| Ordinary midpoint, log loss | fail | -0.0030313128130716 | 55 | Ordinary log. N=171, baseline 0.6134678485, candidate 0.6164991613. |
| Sphere midpoint, Brier loss | fail | -0.0012746674011223 | 55 | Sphere brier. N=171, baseline 0.2112753838, candidate 0.2125500512. |
| Sphere midpoint, log loss | fail | -0.0030500278237504 | 55 | Sphere log. N=171, baseline 0.6134650202, candidate 0.616515048. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=171, baseline 0.2112765094, candidate 0.2125446935. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=171, baseline 0.6134650202, candidate 0.616515048. Score -0.0030500278237504. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25233

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22233](../../question_series/browse/membrane_enrichment.md#phase-22233) · [Earlier phase 22233](../../question_series/browse/membrane_enrichment.md#phase-22233) (four_pass) · Follow [25234](#phase-25234) / [25235](#phase-25235)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0023110854982469 | 62 | Cross-fitted calibration. N=399, baseline 0.2328957536, candidate 0.2305846681. |
| Evaluation Brier loss | pass | 0.00016446074117715 | 91 | Evaluation. N=369, baseline 0.241804633, candidate 0.2416401723. |
| Evaluation squared angular loss | pass | 0.0043377885783311 | 91 | Evaluation angular loss. N=369, baseline 0.5930615419, candidate 0.5887237533. |
| Weakest evaluation block, Brier loss | fail | -0.0060657602444313 | 80 | Four block gains 0.007521349, -0.00606576, -0.004983563, 0.006084583. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2328957536, candidate 0.2305846681. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.007521349, -0.00606576, -0.004983563, 0.006084583. Score -0.0060657602444313. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25234 and 25235. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25234

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25233](#phase-25233) · [Earlier phase 22234](../../question_series/browse/membrane_compression.md#phase-22234) (four_fail) · Follow [25236](#phase-25236)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12917731221257 | 95 | Clue absent 48/103, present 32/95; direction -1. |
| Evaluation rate difference | fail | 0.024904436464728 | 89 | Clue absent 38/89, present 39/97; direction -1. |
| Matched evaluation difference | fail | 0.021246907854051 | 186 | Matched 186/186 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.013668481408549 | 89 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 48/103, present 32/95; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.013668481408549. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25236. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25235

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25233](#phase-25233) · [Earlier phase 22235](../../question_series/browse/membrane_sphere.md#phase-22235) (mixed) · Follow [25237](#phase-25237)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13816183816184 | 91 | Clue absent 43/110, present 23/91; direction -1. |
| Evaluation rate difference | pass | 0.13668196087901 | 82 | Clue absent 38/82, present 33/101; direction -1. |
| Matched evaluation difference | pass | 0.13000433973891 | 183 | Matched 183/183 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1244868389278 | 82 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 43/110, present 23/91; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1244868389278. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25237. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25236

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25234](#phase-25234) · [Earlier phase 22236](../../question_series/browse/membrane_erasure.md#phase-22236) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0057271264116012 | 31 | Ordinary brier. N=186, baseline 0.242965918, candidate 0.2486930444. |
| Ordinary midpoint, log loss | fail | -0.012848672611812 | 31 | Ordinary log. N=186, baseline 0.6790549191, candidate 0.6919035917. |
| Sphere midpoint, Brier loss | fail | -0.0062471236823358 | 31 | Sphere brier. N=186, baseline 0.2429745234, candidate 0.2492216471. |
| Sphere midpoint, log loss | fail | -0.014129990825581 | 31 | Sphere log. N=186, baseline 0.6790734585, candidate 0.6932034493. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=186, baseline 0.242965918, candidate 0.2486930444. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=186, baseline 0.6790734585, candidate 0.6932034493. Score -0.014129990825581. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25237

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25235](#phase-25235) · [Earlier phase 22237](../../question_series/browse/membrane_overlap.md#phase-22237) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00068212978110077 | 19 | Ordinary brier. N=183, baseline 0.2382257826, candidate 0.2389079124. |
| Ordinary midpoint, log loss | fail | -0.0018145521913301 | 19 | Ordinary log. N=183, baseline 0.6696064716, candidate 0.6714210238. |
| Sphere midpoint, Brier loss | fail | -0.00075078190319658 | 19 | Sphere brier. N=183, baseline 0.2382796739, candidate 0.2390304558. |
| Sphere midpoint, log loss | fail | -0.0019820828942355 | 19 | Sphere log. N=183, baseline 0.669729947, candidate 0.6717120299. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=183, baseline 0.2382257826, candidate 0.2389079124. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=183, baseline 0.669729947, candidate 0.6717120299. Score -0.0019820828942355. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25238

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22238](../../question_series/browse/membrane_enrichment.md#phase-22238) · [Earlier phase 22238](../../question_series/browse/membrane_enrichment.md#phase-22238) (four_pass) · Follow [25239](#phase-25239) / [25240](#phase-25240)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00093574901907098 | 29 | Cross-fitted calibration. N=399, baseline 0.1980800719, candidate 0.1990158209. |
| Evaluation Brier loss | fail | -0.0033145032459838 | 44 | Evaluation. N=369, baseline 0.2173877234, candidate 0.2207022266. |
| Evaluation squared angular loss | fail | -0.0039738731006088 | 44 | Evaluation angular loss. N=369, baseline 0.5336653771, candidate 0.5376392502. |
| Weakest evaluation block, Brier loss | fail | -0.0053326508339357 | 44 | Four block gains -0.0004797209, -0.002381307, -0.00496697, -0.005332651. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1980800719, candidate 0.1990158209. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a ring topology]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0004797209, -0.002381307, -0.00496697, -0.005332651. Score -0.0053326508339357. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25239 and 25240. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25239

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25238](#phase-25238) · [Earlier phase 22239](../../question_series/browse/membrane_compression.md#phase-22239) (four_fail) · Follow [25241](#phase-25241)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13226600985222 | 58 | Clue absent 37/140, present 23/58; direction +1. |
| Evaluation rate difference | fail | -0.088193456614509 | 38 | Clue absent 52/148, present 10/38; direction +1. |
| Matched evaluation difference | fail | -0.083742907051178 | 186 | Matched 186/186 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.11450924608819 | 38 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 37/140, present 23/58; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.11450924608819. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25241. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25240

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25238](#phase-25238) · [Earlier phase 22240](../../question_series/browse/membrane_sphere.md#phase-22240) (mixed) · Follow [25242](#phase-25242)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.078894035900405 | 44 | Clue absent 34/157, present 13/44; direction +1. |
| Evaluation rate difference | fail | 0.044480328831474 | 52 | Clue absent 37/131, present 17/52; direction +1. |
| Matched evaluation difference | fail | 0.046207282420097 | 183 | Matched 183/183 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.025249559600705 | 52 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 34/157, present 13/44; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.025249559600705. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25242. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25241

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25239](#phase-25239) · [Earlier phase 22241](../../question_series/browse/membrane_erasure.md#phase-22241) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.001152112114758 | 28 | Ordinary brier. N=186, baseline 0.2260443278, candidate 0.2271964399. |
| Ordinary midpoint, log loss | fail | -0.0030251605411755 | 28 | Ordinary log. N=186, baseline 0.6454670303, candidate 0.6484921908. |
| Sphere midpoint, Brier loss | fail | -0.001245921841813 | 28 | Sphere brier. N=186, baseline 0.2260383623, candidate 0.2272842842. |
| Sphere midpoint, log loss | fail | -0.0032744783623088 | 28 | Sphere log. N=186, baseline 0.6454591711, candidate 0.6487336495. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=186, baseline 0.2260443278, candidate 0.2271964399. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=186, baseline 0.6454591711, candidate 0.6487336495. Score -0.0032744783623088. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25242

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25240](#phase-25240) · [Earlier phase 22242](../../question_series/browse/membrane_overlap.md#phase-22242) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0001107640705913 | 44 | Ordinary brier. N=183, baseline 0.2108272327, candidate 0.2107164686. |
| Ordinary midpoint, log loss | pass | 0.00043835879569587 | 44 | Ordinary log. N=183, baseline 0.6141405959, candidate 0.6137022371. |
| Sphere midpoint, Brier loss | pass | 0.00012749692843753 | 44 | Sphere brier. N=183, baseline 0.210852875, candidate 0.2107253781. |
| Sphere midpoint, log loss | pass | 0.00048044953427195 | 44 | Sphere log. N=183, baseline 0.6142073761, candidate 0.6137269265. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=183, baseline 0.2108272327, candidate 0.2107164686. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=183, baseline 0.6142073761, candidate 0.6137269265. Score 0.00048044953427195. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25243

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22243](../../question_series/browse/membrane_enrichment.md#phase-22243) · [Earlier phase 22243](../../question_series/browse/membrane_enrichment.md#phase-22243) (mixed) · Follow [25244](#phase-25244) / [25245](#phase-25245)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0035158774981671 | 52 | Cross-fitted calibration. N=399, baseline 0.2331109129, candidate 0.2295950354. |
| Evaluation Brier loss | pass | 0.00020294127716008 | 75 | Evaluation. N=369, baseline 0.2414199724, candidate 0.2412170311. |
| Evaluation squared angular loss | pass | 0.0041042326499673 | 75 | Evaluation angular loss. N=369, baseline 0.5931134484, candidate 0.5890092157. |
| Weakest evaluation block, Brier loss | fail | -0.0061644977417703 | 75 | Four block gains 0.007020181, -0.006164498, -0.003125047, 0.005035268. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2331109129, candidate 0.2295950354. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.007020181, -0.006164498, -0.003125047, 0.005035268. Score -0.0061644977417703. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25244 and 25245. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25244

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25243](#phase-25243) · [Earlier phase 22244](../../question_series/browse/membrane_compression.md#phase-22244) (mixed) · Follow [25246](#phase-25246)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15529411764706 | 75 | Clue absent 37/85, present 21/75; direction -1. |
| Evaluation rate difference | fail | 0.075294117647059 | 75 | Clue absent 33/75, present 31/85; direction -1. |
| Matched evaluation difference | fail | 0.069618768328446 | 160 | Matched 160/160 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.061960784313725 | 75 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 37/85, present 21/75; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.061960784313725. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25246. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25245

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25243](#phase-25243) · [Earlier phase 22245](../../question_series/browse/membrane_sphere.md#phase-22245) (mixed) · Follow [25247](#phase-25247)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11556869369369 | 111 | Clue absent 54/128, present 34/111; direction -1. |
| Evaluation rate difference | fail | 0.085084808259587 | 96 | Clue absent 43/96, present 41/113; direction -1. |
| Matched evaluation difference | fail | 0.090007532578629 | 209 | Matched 209/209 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.07466814159292 | 96 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 54/128, present 34/111; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.07466814159292. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25247. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25246

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25244](#phase-25244) · [Earlier phase 22246](../../question_series/browse/membrane_erasure.md#phase-22246) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00068680602468851 | 35 | Ordinary brier. N=160, baseline 0.2402680594, candidate 0.2409548654. |
| Ordinary midpoint, log loss | fail | -0.0012624539507147 | 35 | Ordinary log. N=160, baseline 0.673698413, candidate 0.674960867. |
| Sphere midpoint, Brier loss | fail | -0.0007794792664817 | 35 | Sphere brier. N=160, baseline 0.2403079084, candidate 0.2410873877. |
| Sphere midpoint, log loss | fail | -0.0015324201470003 | 35 | Sphere log. N=160, baseline 0.6737874234, candidate 0.6753198435. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=160, baseline 0.2402680594, candidate 0.2409548654. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=160, baseline 0.6737874234, candidate 0.6753198435. Score -0.0015324201470003. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25247

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25245](#phase-25245) · [Earlier phase 22247](../../question_series/browse/membrane_overlap.md#phase-22247) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.220715504871e-05 | 36 | Ordinary brier. N=209, baseline 0.2401606197, candidate 0.2401484126. |
| Ordinary midpoint, log loss | pass | 2.7828317729628e-05 | 36 | Ordinary log. N=209, baseline 0.6733481759, candidate 0.6733203476. |
| Sphere midpoint, Brier loss | pass | 1.2999757122406e-05 | 36 | Sphere brier. N=209, baseline 0.2401771005, candidate 0.2401641007. |
| Sphere midpoint, log loss | pass | 2.9599054080842e-05 | 36 | Sphere log. N=209, baseline 0.6733839081, candidate 0.673354309. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=209, baseline 0.2401606197, candidate 0.2401484126. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [receiver-localized potassium]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=209, baseline 0.6733839081, candidate 0.673354309. Score 2.9599054080842e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25248

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22248](../../question_series/browse/membrane_enrichment.md#phase-22248) · [Earlier phase 22248](../../question_series/browse/membrane_enrichment.md#phase-22248) (mixed) · Follow [25249](#phase-25249) / [25250](#phase-25250)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00093486246538657 | 28 | Cross-fitted calibration. N=399, baseline 0.1982549981, candidate 0.1973201356. |
| Evaluation Brier loss | pass | 0.0030297142073807 | 40 | Evaluation. N=369, baseline 0.217893371, candidate 0.2148636568. |
| Evaluation squared angular loss | pass | 0.0047632741662054 | 40 | Evaluation angular loss. N=369, baseline 0.5348635831, candidate 0.530100309. |
| Weakest evaluation block, Brier loss | fail | -0.0033041783219528 | 40 | Four block gains -0.003304178, 0.002442938, 0.005124717, 0.007257883. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1982549981, candidate 0.1973201356. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003304178, 0.002442938, 0.005124717, 0.007257883. Score -0.0033041783219528. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25249 and 25250. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25249

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25248](#phase-25248) · [Earlier phase 22249](../../question_series/browse/membrane_compression.md#phase-22249) (mixed) · Follow [25251](#phase-25251)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14166666666667 | 40 | Clue absent 35/120, present 6/40; direction -1. |
| Evaluation rate difference | pass | 0.1 | 40 | Clue absent 42/120, present 10/40; direction -1. |
| Matched evaluation difference | pass | 0.1026865803006 | 160 | Matched 160/160 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.075 | 40 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 35/120, present 6/40; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.075. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25251. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25250

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25248](#phase-25248) · [Earlier phase 22250](../../question_series/browse/membrane_sphere.md#phase-22250) (mixed) · Follow [25252](#phase-25252)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.097055888223553 | 72 | Clue absent 51/167, present 15/72; direction -1. |
| Evaluation rate difference | pass | 0.16227810650888 | 40 | Clue absent 57/169, present 7/40; direction -1. |
| Matched evaluation difference | pass | 0.17024276820762 | 209 | Matched 209/209 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13727810650888 | 40 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 51/167, present 15/72; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13727810650888. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25252. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25251

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25249](#phase-25249) · [Earlier phase 22251](../../question_series/browse/membrane_erasure.md#phase-22251) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00097073310079754 | 19 | Ordinary brier. N=160, baseline 0.222092026, candidate 0.2230627591. |
| Ordinary midpoint, log loss | fail | -0.0028481489888729 | 19 | Ordinary log. N=160, baseline 0.6373463987, candidate 0.6401945477. |
| Sphere midpoint, Brier loss | fail | -0.0010039760247451 | 19 | Sphere brier. N=160, baseline 0.2221597141, candidate 0.2231636901. |
| Sphere midpoint, log loss | fail | -0.0029240152661095 | 19 | Sphere log. N=160, baseline 0.6375417622, candidate 0.6404657775. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=160, baseline 0.222092026, candidate 0.2230627591. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=160, baseline 0.6375417622, candidate 0.6404657775. Score -0.0029240152661095. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25252

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25250](#phase-25250) · [Earlier phase 22252](../../question_series/browse/membrane_overlap.md#phase-22252) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0026654599472741 | 72 | Ordinary brier. N=209, baseline 0.2109751342, candidate 0.2136405941. |
| Ordinary midpoint, log loss | fail | -0.0067948275456453 | 72 | Ordinary log. N=209, baseline 0.6122682196, candidate 0.6190630472. |
| Sphere midpoint, Brier loss | fail | -0.0026961391161418 | 72 | Sphere brier. N=209, baseline 0.2109638519, candidate 0.213659991. |
| Sphere midpoint, log loss | fail | -0.0068782073136779 | 72 | Sphere log. N=209, baseline 0.6122353452, candidate 0.6191135526. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=209, baseline 0.2109751342, candidate 0.2136405941. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=209, baseline 0.6122353452, candidate 0.6191135526. Score -0.0068782073136779. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25253

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22253](../../question_series/browse/membrane_enrichment.md#phase-22253) · [Earlier phase 22253](../../question_series/browse/membrane_enrichment.md#phase-22253) (mixed) · Follow [25254](#phase-25254) / [25255](#phase-25255)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.002920743022714 | 54 | Cross-fitted calibration. N=399, baseline 0.2337094501, candidate 0.2307887071. |
| Evaluation Brier loss | pass | 7.6666303227002e-06 | 81 | Evaluation. N=369, baseline 0.2425897774, candidate 0.2425821108. |
| Evaluation squared angular loss | pass | 0.0036871429282028 | 81 | Evaluation angular loss. N=369, baseline 0.5950835789, candidate 0.591396436. |
| Weakest evaluation block, Brier loss | fail | -0.0059495184217516 | 80 | Four block gains 0.00828491, -0.005949518, -0.003249674, 0.003013096. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2337094501, candidate 0.2307887071. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00828491, -0.005949518, -0.003249674, 0.003013096. Score -0.0059495184217516. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25254 and 25255. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25254

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25253](#phase-25253) · [Earlier phase 22254](../../question_series/browse/membrane_compression.md#phase-22254) (mixed) · Follow [25256](#phase-25256)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16361273554256 | 81 | Clue absent 39/95, present 20/81; direction -1. |
| Evaluation rate difference | fail | 0.081791626095424 | 65 | Clue absent 30/65, present 30/79; direction -1. |
| Matched evaluation difference | fail | 0.062177328843996 | 144 | Matched 144/144 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.066407010710808 | 65 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 39/95, present 20/81; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.066407010710808. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25256. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25255

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25253](#phase-25253) · [Earlier phase 22255](../../question_series/browse/membrane_sphere.md#phase-22255) (mixed) · Follow [25257](#phase-25257)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10734463276836 | 105 | Clue absent 52/118, present 35/105; direction -1. |
| Evaluation rate difference | fail | 0.081021087680355 | 106 | Clue absent 46/106, present 42/119; direction -1. |
| Matched evaluation difference | fail | 0.087374023035788 | 225 | Matched 225/225 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.071587125416204 | 106 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 52/118, present 35/105; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.071587125416204. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25257. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25256

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25254](#phase-25254) · [Earlier phase 22256](../../question_series/browse/membrane_erasure.md#phase-22256) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0006282345993727 | 18 | Ordinary brier. N=144, baseline 0.2489938317, candidate 0.2496220663. |
| Ordinary midpoint, log loss | fail | -0.001702113701306 | 18 | Ordinary log. N=144, baseline 0.6924874482, candidate 0.6941895619. |
| Sphere midpoint, Brier loss | fail | -0.00070578305789848 | 18 | Sphere brier. N=144, baseline 0.249113681, candidate 0.249819464. |
| Sphere midpoint, log loss | fail | -0.0018960862395275 | 18 | Sphere log. N=144, baseline 0.6927684475, candidate 0.6946645337. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=144, baseline 0.2489938317, candidate 0.2496220663. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=144, baseline 0.6927684475, candidate 0.6946645337. Score -0.0018960862395275. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25257

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25255](#phase-25255) · [Earlier phase 22257](../../question_series/browse/membrane_overlap.md#phase-22257) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0007584289263978 | 51 | Ordinary brier. N=225, baseline 0.2367123147, candidate 0.2359538857. |
| Ordinary midpoint, log loss | pass | 0.0016654994955189 | 51 | Ordinary log. N=225, baseline 0.6662344607, candidate 0.6645689612. |
| Sphere midpoint, Brier loss | pass | 0.00071673475586376 | 51 | Sphere brier. N=225, baseline 0.2367118336, candidate 0.2359950989. |
| Sphere midpoint, log loss | pass | 0.0015643434941746 | 51 | Sphere log. N=225, baseline 0.6662332215, candidate 0.6646688781. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=225, baseline 0.2367123147, candidate 0.2359538857. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=225, baseline 0.6662332215, candidate 0.6646688781. Score 0.0015643434941746. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25258

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22258](../../question_series/browse/membrane_enrichment.md#phase-22258) · [Earlier phase 22258](../../question_series/browse/membrane_enrichment.md#phase-22258) (four_fail) · Follow [25259](#phase-25259) / [25260](#phase-25260)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00051687075337883 | 30 | Cross-fitted calibration. N=399, baseline 0.198378467, candidate 0.1978615962. |
| Evaluation Brier loss | fail | -0.0031558660725285 | 43 | Evaluation. N=369, baseline 0.2170578335, candidate 0.2202136996. |
| Evaluation squared angular loss | fail | -0.0040079336020122 | 43 | Evaluation angular loss. N=369, baseline 0.5339688891, candidate 0.5379768227. |
| Weakest evaluation block, Brier loss | fail | -0.0059609755128107 | 43 | Four block gains -0.0001452328, -0.001295301, -0.005310381, -0.005960976. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.198378467, candidate 0.1978615962. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a ring topology]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001452328, -0.001295301, -0.005310381, -0.005960976. Score -0.0059609755128107. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25259 and 25260. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25259

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25258](#phase-25258) · [Earlier phase 22259](../../question_series/browse/membrane_compression.md#phase-22259) (four_fail) · Follow [25261](#phase-25261)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11505507955936 | 43 | Clue absent 28/133, present 14/43; direction +1. |
| Evaluation rate difference | fail | -0.028795150290477 | 37 | Clue absent 32/107, present 10/37; direction +1. |
| Matched evaluation difference | fail | -0.0074655074655075 | 144 | Matched 144/144 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.055822177317504 | 37 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 28/133, present 14/43; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.055822177317504. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25261. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25260

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25258](#phase-25258) · [Earlier phase 22260](../../question_series/browse/membrane_sphere.md#phase-22260) (mixed) · Follow [25262](#phase-25262)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11068623398098 | 59 | Clue absent 43/164, present 22/59; direction +1. |
| Evaluation rate difference | fail | -0.010640631856077 | 53 | Clue absent 57/172, present 17/53; direction +1. |
| Matched evaluation difference | fail | -0.01237815336987 | 225 | Matched 225/225 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.029508556384379 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 43/164, present 22/59; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.029508556384379. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25262. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25261

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25259](#phase-25259) · [Earlier phase 22261](../../question_series/browse/membrane_erasure.md#phase-22261) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0017035603916688 | 18 | Ordinary brier. N=144, baseline 0.210416931, candidate 0.2121204914. |
| Ordinary midpoint, log loss | fail | -0.0049983568709645 | 18 | Ordinary log. N=144, baseline 0.613867829, candidate 0.6188661859. |
| Sphere midpoint, Brier loss | fail | -0.0017876212538964 | 18 | Sphere brier. N=144, baseline 0.2104251432, candidate 0.2122127645. |
| Sphere midpoint, log loss | fail | -0.0052837053130306 | 18 | Sphere log. N=144, baseline 0.6138943389, candidate 0.6191780442. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=144, baseline 0.210416931, candidate 0.2121204914. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=144, baseline 0.6138943389, candidate 0.6191780442. Score -0.0052837053130306. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25262

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25260](#phase-25260) · [Earlier phase 22262](../../question_series/browse/membrane_overlap.md#phase-22262) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011757210334927 | 25 | Ordinary brier. N=225, baseline 0.2229176651, candidate 0.2240933862. |
| Ordinary midpoint, log loss | fail | -0.0026716317409271 | 25 | Ordinary log. N=225, baseline 0.6386658747, candidate 0.6413375064. |
| Sphere midpoint, Brier loss | fail | -0.0011536833489802 | 25 | Sphere brier. N=225, baseline 0.2229232041, candidate 0.2240768875. |
| Sphere midpoint, log loss | fail | -0.0026288874067965 | 25 | Sphere log. N=225, baseline 0.6386805961, candidate 0.6413094835. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=225, baseline 0.2229176651, candidate 0.2240933862. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=225, baseline 0.6386805961, candidate 0.6413094835. Score -0.0026288874067965. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25263

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22263](../../question_series/browse/membrane_enrichment.md#phase-22263) · [Earlier phase 22263](../../question_series/browse/membrane_enrichment.md#phase-22263) (mixed) · Follow [25264](#phase-25264) / [25265](#phase-25265)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0029651417598539 | 52 | Cross-fitted calibration. N=399, baseline 0.2324094374, candidate 0.2294442956. |
| Evaluation Brier loss | pass | 0.00086746531296999 | 76 | Evaluation. N=369, baseline 0.2423292258, candidate 0.2414617605. |
| Evaluation squared angular loss | pass | 0.0049429120767674 | 76 | Evaluation angular loss. N=369, baseline 0.5937927568, candidate 0.5888498447. |
| Weakest evaluation block, Brier loss | fail | -0.0066733780408492 | 76 | Four block gains 0.00731687, -0.006673378, -0.004026426, 0.008903432. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2324094374, candidate 0.2294442956. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00731687, -0.006673378, -0.004026426, 0.008903432. Score -0.0066733780408492. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25264 and 25265. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25264

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25263](#phase-25263) · [Earlier phase 22264](../../question_series/browse/membrane_compression.md#phase-22264) (mixed) · Follow [25266](#phase-25266)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1640350877193 | 76 | Clue absent 42/90, present 23/76; direction -1. |
| Evaluation rate difference | pass | 0.12472766884532 | 54 | Clue absent 25/54, present 23/68; direction -1. |
| Matched evaluation difference | pass | 0.12540257648953 | 122 | Matched 122/122 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1062091503268 | 54 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 42/90, present 23/76; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1062091503268. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25266. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25265

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25263](#phase-25263) · [Earlier phase 22265](../../question_series/browse/membrane_sphere.md#phase-22265) (mixed) · Follow [25267](#phase-25267)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10746489283075 | 110 | Clue absent 49/123, present 32/110; direction -1. |
| Evaluation rate difference | fail | 0.058974358974359 | 117 | Clue absent 51/117, present 49/130; direction -1. |
| Matched evaluation difference | fail | 0.056138306138306 | 247 | Matched 247/247 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.05042735042735 | 117 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 49/123, present 32/110; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.05042735042735. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25267. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25266

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25264](#phase-25264) · [Earlier phase 22266](../../question_series/browse/membrane_erasure.md#phase-22266) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00028643585270829 | 23 | Ordinary brier. N=122, baseline 0.2353605536, candidate 0.2356469894. |
| Ordinary midpoint, log loss | fail | -0.000646247266609 | 23 | Ordinary log. N=122, baseline 0.6633629407, candidate 0.664009188. |
| Sphere midpoint, Brier loss | fail | -0.00036841260954365 | 23 | Sphere brier. N=122, baseline 0.2353593408, candidate 0.2357277534. |
| Sphere midpoint, log loss | fail | -0.00084522910076812 | 23 | Sphere log. N=122, baseline 0.663359302, candidate 0.6642045311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=122, baseline 0.2353605536, candidate 0.2356469894. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=122, baseline 0.663359302, candidate 0.6642045311. Score -0.00084522910076812. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25267

Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25265](#phase-25265) · [Earlier phase 22267](../../question_series/browse/membrane_overlap.md#phase-22267) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0042503717566845 | 52 | Ordinary brier. N=247, baseline 0.243584035, candidate 0.2393336632. |
| Ordinary midpoint, log loss | pass | 0.009323727285084 | 52 | Ordinary log. N=247, baseline 0.6807036782, candidate 0.6713799509. |
| Sphere midpoint, Brier loss | pass | 0.0042142969909504 | 52 | Sphere brier. N=247, baseline 0.2436133015, candidate 0.2393990045. |
| Sphere midpoint, log loss | pass | 0.0092361110788425 | 52 | Sphere log. N=247, baseline 0.6807692327, candidate 0.6715331216. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=247, baseline 0.243584035, candidate 0.2393336632. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=247, baseline 0.6807692327, candidate 0.6715331216. Score 0.0092361110788425. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25268

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22268](../../question_series/browse/membrane_enrichment.md#phase-22268) · [Earlier phase 22268](../../question_series/browse/membrane_enrichment.md#phase-22268) (mixed) · Follow [25269](#phase-25269) / [25270](#phase-25270)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.001069269542702 | 52 | Cross-fitted calibration. N=399, baseline 0.1980790505, candidate 0.197009781. |
| Evaluation Brier loss | fail | -0.0031906026518689 | 76 | Evaluation. N=369, baseline 0.2177998425, candidate 0.2209904452. |
| Evaluation squared angular loss | fail | -0.0030840125059518 | 76 | Evaluation angular loss. N=369, baseline 0.5347893471, candidate 0.5378733596. |
| Weakest evaluation block, Brier loss | fail | -0.0072472211430164 | 76 | Four block gains 0.0008579711, -0.001462246, -0.007247221, -0.004941465. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1980790505, candidate 0.197009781. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0008579711, -0.001462246, -0.007247221, -0.004941465. Score -0.0072472211430164. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25269 and 25270. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25269

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25268](#phase-25268) · [Earlier phase 22269](../../question_series/browse/membrane_compression.md#phase-22269) (incomplete) · Follow [25271](#phase-25271)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.038888888888889 | 76 | Clue absent 26/90, present 19/76; direction -1. |
| Evaluation rate difference | fail | 0.094226579520697 | 54 | Clue absent 17/54, present 15/68; direction -1. |
| Matched evaluation difference | fail | 0.091143317230274 | 122 | Matched 122/122 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.075708061002179 | 54 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 26/90, present 19/76; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.075708061002179. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25271. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25270

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25268](#phase-25268) · [Earlier phase 22270](../../question_series/browse/membrane_sphere.md#phase-22270) (mixed) · Follow [25272](#phase-25272)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12520325203252 | 110 | Clue absent 40/123, present 22/110; direction -1. |
| Evaluation rate difference | fail | -0.012820512820513 | 117 | Clue absent 39/117, present 45/130; direction -1. |
| Matched evaluation difference | fail | -0.015086765086765 | 247 | Matched 247/247 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.021367521367521 | 117 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 40/123, present 22/110; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.021367521367521. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25272. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25271

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25269](#phase-25269) · [Earlier phase 22271](../../question_series/browse/membrane_erasure.md#phase-22271) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00037899656107776 | 53 | Ordinary brier. N=122, baseline 0.1927830062, candidate 0.1931620027. |
| Ordinary midpoint, log loss | fail | -0.00093770591685327 | 53 | Ordinary log. N=122, baseline 0.5736405017, candidate 0.5745782076. |
| Sphere midpoint, Brier loss | fail | -0.00037614135067712 | 53 | Sphere brier. N=122, baseline 0.1927817324, candidate 0.1931578738. |
| Sphere midpoint, log loss | fail | -0.00093025857272078 | 53 | Sphere log. N=122, baseline 0.5736370618, candidate 0.5745673204. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=122, baseline 0.1927830062, candidate 0.1931620027. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=122, baseline 0.5736370618, candidate 0.5745673204. Score -0.00093025857272078. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25272

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25270](#phase-25270) · [Earlier phase 22272](../../question_series/browse/membrane_overlap.md#phase-22272) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00055249107172972 | 39 | Ordinary brier. N=247, baseline 0.2315299196, candidate 0.2320824107. |
| Ordinary midpoint, log loss | fail | -0.0022347368534275 | 39 | Ordinary log. N=247, baseline 0.6590385973, candidate 0.6612733342. |
| Sphere midpoint, Brier loss | fail | -0.00084256588604692 | 39 | Sphere brier. N=247, baseline 0.2316354007, candidate 0.2324779666. |
| Sphere midpoint, log loss | fail | -0.0032357963109654 | 39 | Sphere log. N=247, baseline 0.6593265404, candidate 0.6625623367. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · exactly one of [a ring topology] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=247, baseline 0.2315299196, candidate 0.2320824107. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=247, baseline 0.6593265404, candidate 0.6625623367. Score -0.0032357963109654. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
