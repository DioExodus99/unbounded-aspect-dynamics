# Reports after awakening · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24573

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21573](../../question_series/browse/sleep_enrichment.md#phase-21573) · [Earlier phase 21573](../../question_series/browse/sleep_enrichment.md#phase-21573) (mixed) · Follow [24574](#phase-24574) / [24575](#phase-24575)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00048620533789538 | 13 | Cross-fitted calibration. N=235, baseline 0.08335282929, candidate 0.08383903463. |
| Evaluation Brier loss | pass | 0.0013871597499144 | 20 | Evaluation. N=133, baseline 0.07645848044, candidate 0.07507132069. |
| Evaluation squared angular loss | pass | 0.001346690037555 | 20 | Evaluation angular loss. N=133, baseline 0.2234864295, candidate 0.2221397395. |
| Weakest evaluation block, Brier loss | fail | -0.0016781025050556 | 20 | Four block gains 0.002210174, 0.004040555, -0.001297237, -0.001678103. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08335282929, candidate 0.08383903463. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002210174, 0.004040555, -0.001297237, -0.001678103. Score -0.0016781025050556. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24574 and 24575. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24574

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24573](#phase-24573) · [Earlier phase 21574](../../question_series/browse/sleep_compression.md#phase-21574) (incomplete) · Follow [24576](#phase-24576)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.030612244897959 | 98 | Clue absent 87/98, present 90/98; direction +1. |
| Evaluation rate difference | fail | 0.086616099828725 | 61 | Clue absent 59/67, present 59/61; direction +1. |
| Matched evaluation difference | fail | 0.096715636609254 | 128 | Matched 128/128 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.070222657205774 | 61 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 87/98, present 90/98; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.070222657205774. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24576. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24575

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24573](#phase-24573) · [Earlier phase 21575](../../question_series/browse/sleep_sphere.md#phase-21575) (mixed) · Follow [24577](#phase-24577)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1 | 19 | Clue absent 18/20, present 19/19; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 4/5, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/5 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 18/20, present 19/19; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24577. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24576

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24574](#phase-24574) · [Earlier phase 21576](../../question_series/browse/sleep_erasure.md#phase-21576) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00052270969559218 | 89 | Ordinary brier. N=128, baseline 0.07191807358, candidate 0.07244078328. |
| Ordinary midpoint, log loss | fail | -0.0029617550681107 | 89 | Ordinary log. N=128, baseline 0.2737175234, candidate 0.2766792785. |
| Sphere midpoint, Brier loss | fail | -0.00052599656756155 | 89 | Sphere brier. N=128, baseline 0.07191400455, candidate 0.07244000112. |
| Sphere midpoint, log loss | fail | -0.0029830974503487 | 89 | Sphere log. N=128, baseline 0.2736918396, candidate 0.276674937. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=128, baseline 0.07191807358, candidate 0.07244078328. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=128, baseline 0.2736918396, candidate 0.276674937. Score -0.0029830974503487. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24577

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24575](#phase-24575) · [Earlier phase 21577](../../question_series/browse/sleep_overlap.md#phase-21577) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00035870181405892 | 5 | Ordinary brier. N=5, baseline 0.1719303607, candidate 0.1722890625. |
| Ordinary midpoint, log loss | fail | -0.001726425589981 | 5 | Ordinary log. N=5, baseline 0.5560060004, candidate 0.5577324259. |
| Sphere midpoint, Brier loss | fail | -0.00025804054438971 | 5 | Sphere brier. N=5, baseline 0.1723797089, candidate 0.1726377494. |
| Sphere midpoint, log loss | fail | -0.0012597605440771 | 5 | Sphere log. N=5, baseline 0.5587562204, candidate 0.560015981. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=5, baseline 0.1719303607, candidate 0.1722890625. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=5, baseline 0.5587562204, candidate 0.560015981. Score -0.0012597605440771. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24578

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21578](../../question_series/browse/sleep_enrichment.md#phase-21578) · [Earlier phase 21578](../../question_series/browse/sleep_enrichment.md#phase-21578) (mixed) · Follow [24579](#phase-24579) / [24580](#phase-24580)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00039207006801802 | 13 | Cross-fitted calibration. N=235, baseline 0.05727427487, candidate 0.05766634494. |
| Evaluation Brier loss | pass | 0.00042252484585753 | 20 | Evaluation. N=133, baseline 0.0565530132, candidate 0.05613048836. |
| Evaluation squared angular loss | fail | -0.0013889511571039 | 20 | Evaluation angular loss. N=133, baseline 0.1651465159, candidate 0.1665354671. |
| Weakest evaluation block, Brier loss | fail | -0.00053792260532669 | 20 | Four block gains 0.0001162141, 0.001315311, -0.0001586687, -0.0005379226. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05727427487, candidate 0.05766634494. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0001162141, 0.001315311, -0.0001586687, -0.0005379226. Score -0.00053792260532669. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24579 and 24580. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 24579

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24578](#phase-24578) · [Earlier phase 21579](../../question_series/browse/sleep_compression.md#phase-21579) (incomplete) · Follow [24581](#phase-24581)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 98 | Clue absent 6/98, present 6/98; direction +1. |
| Evaluation rate difference | fail | -0.04183998042574 | 61 | Clue absent 5/67, present 2/61; direction +1. |
| Matched evaluation difference | fail | -0.061507936507937 | 128 | Matched 128/128 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.058233423048691 | 61 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 6/98, present 6/98; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.058233423048691. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24581. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24580

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24578](#phase-24578) · [Earlier phase 21580](../../question_series/browse/sleep_sphere.md#phase-21580) (four_pass) · Follow [24582](#phase-24582)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1 | 19 | Clue absent 2/20, present 0/19; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 1/5, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/5 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/20, present 0/19; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24582. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24581

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24579](#phase-24579) · [Earlier phase 21581](../../question_series/browse/sleep_erasure.md#phase-21581) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00012215996869387 | 89 | Ordinary brier. N=128, baseline 0.05179412854, candidate 0.05167196857. |
| Ordinary midpoint, log loss | pass | 0.0010195014301481 | 89 | Ordinary log. N=128, baseline 0.2129400842, candidate 0.2119205828. |
| Sphere midpoint, Brier loss | pass | 0.00012170021748358 | 89 | Sphere brier. N=128, baseline 0.05179404209, candidate 0.05167234187. |
| Sphere midpoint, log loss | pass | 0.0010158705890712 | 89 | Sphere log. N=128, baseline 0.2129393684, candidate 0.2119234978. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=128, baseline 0.05179412854, candidate 0.05167196857. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=128, baseline 0.2129393684, candidate 0.2119234978. Score 0.0010158705890712. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24582

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24580](#phase-24580) · [Earlier phase 21582](../../question_series/browse/sleep_overlap.md#phase-21582) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00035870181405892 | 5 | Ordinary brier. N=5, baseline 0.1719303607, candidate 0.1722890625. |
| Ordinary midpoint, log loss | fail | -0.001726425589981 | 5 | Ordinary log. N=5, baseline 0.5560060004, candidate 0.5577324259. |
| Sphere midpoint, Brier loss | fail | -0.0002580405443898 | 5 | Sphere brier. N=5, baseline 0.1723797089, candidate 0.1726377494. |
| Sphere midpoint, log loss | fail | -0.0012597605440777 | 5 | Sphere log. N=5, baseline 0.5587562204, candidate 0.560015981. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=5, baseline 0.1719303607, candidate 0.1722890625. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=5, baseline 0.5587562204, candidate 0.560015981. Score -0.0012597605440777. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24583

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21583](../../question_series/browse/sleep_enrichment.md#phase-21583) · [Earlier phase 21583](../../question_series/browse/sleep_enrichment.md#phase-21583) (four_fail) · Follow [24584](#phase-24584) / [24585](#phase-24585)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00019642660172298 | 36 | Cross-fitted calibration. N=235, baseline 0.08283934309, candidate 0.08264291648. |
| Evaluation Brier loss | fail | -0.0022362044886594 | 52 | Evaluation. N=133, baseline 0.07508926321, candidate 0.0773254677. |
| Evaluation squared angular loss | fail | -0.0079109740410235 | 52 | Evaluation angular loss. N=133, baseline 0.217550752, candidate 0.225461726. |
| Weakest evaluation block, Brier loss | fail | -0.00407038942713 | 22 | Four block gains 0.004580778, -0.004070389, -0.003985092, -0.001768775. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08283934309, candidate 0.08264291648. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [occipital alpha fraction rising from early to late]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.004580778, -0.004070389, -0.003985092, -0.001768775. Score -0.00407038942713. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24584 and 24585. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24584

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24583](#phase-24583) · [Earlier phase 21584](../../question_series/browse/sleep_compression.md#phase-21584) (incomplete) · Follow [24586](#phase-24586)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.065649867374005 | 52 | Clue absent 45/52, present 54/58; direction +1. |
| Evaluation rate difference | fail | 0.010135135135135 | 32 | Clue absent 32/37, present 28/32; direction +1. |
| Matched evaluation difference | fail | -0.01171875 | 67 | Matched 67/69 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.021114864864865 | 32 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 45/52, present 54/58; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [occipital alpha fraction rising from early to late], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.021114864864865. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24586. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24585

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24583](#phase-24583) · [Earlier phase 21585](../../question_series/browse/sleep_sphere.md#phase-21585) (four_fail) · Follow [24587](#phase-24587)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075913535769429 | 58 | Clue absent 64/67, present 51/58; direction -1. |
| Evaluation rate difference | fail | -0.060606060606061 | 31 | Clue absent 31/33, present 31/31; direction -1. |
| Matched evaluation difference | fail | -0.064516129032258 | 64 | Matched 64/64 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.090909090909091 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 64/67, present 51/58; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [occipital alpha fraction rising from early to late], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.090909090909091. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24587. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24586

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24584](#phase-24584) · [Earlier phase 21586](../../question_series/browse/sleep_erasure.md#phase-21586) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -9.4047138322242e-05 | 45 | Ordinary brier. N=69, baseline 0.1140509983, candidate 0.1141450455. |
| Ordinary midpoint, log loss | fail | -0.0002393417328414 | 45 | Ordinary log. N=69, baseline 0.3906234931, candidate 0.3908628349. |
| Sphere midpoint, Brier loss | fail | -7.1427322308359e-05 | 45 | Sphere brier. N=69, baseline 0.1140751949, candidate 0.1141466222. |
| Sphere midpoint, log loss | fail | -0.00011241011066737 | 45 | Sphere log. N=69, baseline 0.3907588094, candidate 0.3908712195. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=69, baseline 0.1140509983, candidate 0.1141450455. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [occipital alpha fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=69, baseline 0.3907588094, candidate 0.3908712195. Score -0.00011241011066737. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24587

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24585](#phase-24585) · [Earlier phase 21587](../../question_series/browse/sleep_overlap.md#phase-21587) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00029275434318017 | 58 | Ordinary brier. N=64, baseline 0.03474312077, candidate 0.03503587511. |
| Ordinary midpoint, log loss | fail | -0.0022841069156482 | 58 | Ordinary log. N=64, baseline 0.1719387525, candidate 0.1742228594. |
| Sphere midpoint, Brier loss | fail | -0.00031384821526932 | 58 | Sphere brier. N=64, baseline 0.03463410327, candidate 0.03494795148. |
| Sphere midpoint, log loss | fail | -0.0023923072708473 | 58 | Sphere log. N=64, baseline 0.1713418294, candidate 0.1737341366. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=64, baseline 0.03474312077, candidate 0.03503587511. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [occipital alpha fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=64, baseline 0.1713418294, candidate 0.1737341366. Score -0.0023923072708473. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24588

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21588](../../question_series/browse/sleep_enrichment.md#phase-21588) · [Earlier phase 21588](../../question_series/browse/sleep_enrichment.md#phase-21588) (four_pass) · Follow [24589](#phase-24589) / [24590](#phase-24590)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -9.6339254813026e-05 | 37 | Cross-fitted calibration. N=235, baseline 0.0569860816, candidate 0.05708242086. |
| Evaluation Brier loss | fail | -0.0034653302167678 | 55 | Evaluation. N=133, baseline 0.05601252578, candidate 0.05947785599. |
| Evaluation squared angular loss | fail | -0.035292778357015 | 55 | Evaluation angular loss. N=133, baseline 0.1639012548, candidate 0.1991940332. |
| Weakest evaluation block, Brier loss | fail | -0.0047760665660927 | 22 | Four block gains -0.0004482165, -0.004001226, -0.004776067, -0.0030818. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.0569860816, candidate 0.05708242086. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0004482165, -0.004001226, -0.004776067, -0.0030818. Score -0.0047760665660927. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24589 and 24590. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24589

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24588](#phase-24588) · [Earlier phase 21589](../../question_series/browse/sleep_compression.md#phase-21589) (incomplete) · Follow [24591](#phase-24591)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.072727272727273 | 55 | Clue absent 6/55, present 2/55; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 5/67, present 1/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/69 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 6/55, present 2/55; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24591. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24590

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24588](#phase-24588) · [Earlier phase 21590](../../question_series/browse/sleep_sphere.md#phase-21590) (mixed) · Follow [24592](#phase-24592)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.095238095238095 | 62 | Clue absent 6/63, present 0/62; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 2/64, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/64 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 6/63, present 0/62; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24592. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24591

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24589](#phase-24589) · [Earlier phase 21591](../../question_series/browse/sleep_erasure.md#phase-21591) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00098211808961859 | 45 | Ordinary brier. N=69, baseline 0.08035557418, candidate 0.07937345609. |
| Ordinary midpoint, log loss | pass | 0.0068369394566826 | 45 | Ordinary log. N=69, baseline 0.3021108025, candidate 0.295273863. |
| Sphere midpoint, Brier loss | pass | 0.00096877090478195 | 45 | Sphere brier. N=69, baseline 0.08034339698, candidate 0.07937462607. |
| Sphere midpoint, log loss | pass | 0.0068375435256317 | 45 | Sphere log. N=69, baseline 0.3021193595, candidate 0.2952818159. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=69, baseline 0.08035557418, candidate 0.07937345609. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=69, baseline 0.3021193595, candidate 0.2952818159. Score 0.0068375435256317. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24592

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24590](#phase-24590) · [Earlier phase 21592](../../question_series/browse/sleep_overlap.md#phase-21592) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0016244714608596 | 59 | Ordinary brier. N=64, baseline 0.03232778413, candidate 0.03070331267. |
| Ordinary midpoint, log loss | pass | 0.013357717440263 | 59 | Ordinary log. N=64, baseline 0.1574724734, candidate 0.144114756. |
| Sphere midpoint, Brier loss | pass | 0.0014536778829592 | 59 | Sphere brier. N=64, baseline 0.03215683667, candidate 0.03070315878. |
| Sphere midpoint, log loss | pass | 0.012136354810988 | 59 | Sphere log. N=64, baseline 0.156249618, candidate 0.1441132632. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=64, baseline 0.03232778413, candidate 0.03070331267. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=64, baseline 0.156249618, candidate 0.1441132632. Score 0.012136354810988. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24593

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21593](../../question_series/browse/sleep_enrichment.md#phase-21593) · [Earlier phase 21593](../../question_series/browse/sleep_enrichment.md#phase-21593) (four_fail) · Follow [24594](#phase-24594) / [24595](#phase-24595)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.000755900550045 | 31 | Cross-fitted calibration. N=235, baseline 0.08328154531, candidate 0.08252564476. |
| Evaluation Brier loss | fail | -0.0010967948305651 | 45 | Evaluation. N=133, baseline 0.07570145787, candidate 0.0767982527. |
| Evaluation squared angular loss | fail | -0.0051995393583858 | 45 | Evaluation angular loss. N=133, baseline 0.2200190304, candidate 0.2252185698. |
| Weakest evaluation block, Brier loss | fail | -0.0073008831610207 | 22 | Four block gains 0.009749757, 0.0002838039, -0.007300883, -0.005461948. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08328154531, candidate 0.08252564476. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.009749757, 0.0002838039, -0.007300883, -0.005461948. Score -0.0073008831610207. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24594 and 24595. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24594

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24593](#phase-24593) · [Earlier phase 21594](../../question_series/browse/sleep_compression.md#phase-21594) (incomplete) · Follow [24596](#phase-24596)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13931623931624 | 45 | Clue absent 37/45, present 50/52; direction +1. |
| Evaluation rate difference | fail | 0.067062818336163 | 31 | Clue absent 33/38, present 29/31; direction +1. |
| Matched evaluation difference | fail | 0.051666666666667 | 67 | Matched 67/69 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.034804753820034 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 37/45, present 50/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.034804753820034. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24596. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24595

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24593](#phase-24593) · [Earlier phase 21595](../../question_series/browse/sleep_sphere.md#phase-21595) (mixed) · Follow [24597](#phase-24597)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.023814541622761 | 65 | Clue absent 68/73, present 59/65; direction -1. |
| Evaluation rate difference | fail | -0.11764705882353 | 30 | Clue absent 30/34, present 30/30; direction -1. |
| Matched evaluation difference | fail | -0.12878787878788 | 64 | Matched 64/64 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14705882352941 | 30 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 68/73, present 59/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14705882352941. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24597. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24596

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24594](#phase-24594) · [Earlier phase 21596](../../question_series/browse/sleep_erasure.md#phase-21596) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021364440807356 | 22 | Ordinary brier. N=69, baseline 0.09023026041, candidate 0.09236670449. |
| Ordinary midpoint, log loss | fail | -0.0090612920924751 | 22 | Ordinary log. N=69, baseline 0.3229157292, candidate 0.3319770213. |
| Sphere midpoint, Brier loss | fail | -0.0018778434561701 | 22 | Sphere brier. N=69, baseline 0.09017006164, candidate 0.0920479051. |
| Sphere midpoint, log loss | fail | -0.0082577416741269 | 22 | Sphere log. N=69, baseline 0.3225854056, candidate 0.3308431473. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=69, baseline 0.09023026041, candidate 0.09236670449. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early central alpha fraction above the calibration median]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=69, baseline 0.3225854056, candidate 0.3308431473. Score -0.0082577416741269. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24597

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24595](#phase-24595) · [Earlier phase 21597](../../question_series/browse/sleep_overlap.md#phase-21597) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00074948749525758 | 64 | Ordinary brier. N=64, baseline 0.05980844801, candidate 0.05905896051. |
| Ordinary midpoint, log loss | pass | 0.0047935414462021 | 64 | Ordinary log. N=64, baseline 0.2418762819, candidate 0.2370827405. |
| Sphere midpoint, Brier loss | pass | 0.00073876432219972 | 64 | Sphere brier. N=64, baseline 0.05979748631, candidate 0.05905872199. |
| Sphere midpoint, log loss | pass | 0.0047303158207576 | 64 | Sphere log. N=64, baseline 0.2418115133, candidate 0.2370811975. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=64, baseline 0.05980844801, candidate 0.05905896051. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=64, baseline 0.2418115133, candidate 0.2370811975. Score 0.0047303158207576. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24598

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21598](../../question_series/browse/sleep_enrichment.md#phase-21598) · [Earlier phase 21598](../../question_series/browse/sleep_enrichment.md#phase-21598) (four_pass) · Follow [24599](#phase-24599) / [24600](#phase-24600)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 3.5920219530056e-07 | 31 | Cross-fitted calibration. N=235, baseline 0.05686985858, candidate 0.05686949938. |
| Evaluation Brier loss | fail | -0.0033509361864181 | 46 | Evaluation. N=133, baseline 0.05648645642, candidate 0.0598373926. |
| Evaluation squared angular loss | fail | -0.03460416222449 | 46 | Evaluation angular loss. N=133, baseline 0.1651896506, candidate 0.1997938128. |
| Weakest evaluation block, Brier loss | fail | -0.00518901949146 | 22 | Four block gains -0.0004352297, -0.003165474, -0.005189019, -0.003797646. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05686985858, candidate 0.05686949938. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0004352297, -0.003165474, -0.005189019, -0.003797646. Score -0.00518901949146. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24599 and 24600. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24599

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24598](#phase-24598) · [Earlier phase 21599](../../question_series/browse/sleep_compression.md#phase-21599) (incomplete) · Follow [24601](#phase-24601)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.076300085251492 | 46 | Clue absent 5/51, present 1/46; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 4/67, present 1/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/69 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 5/51, present 1/46; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24601. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24600

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24598](#phase-24598) · [Earlier phase 21600](../../question_series/browse/sleep_sphere.md#phase-21600) (mixed) · Follow [24602](#phase-24602)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.090393104898045 | 67 | Clue absent 7/67, present 1/71; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 3/64, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/64 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 7/67, present 1/71; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24602. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24601

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24599](#phase-24599) · [Earlier phase 21601](../../question_series/browse/sleep_erasure.md#phase-21601) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010434731519458 | 46 | Ordinary brier. N=69, baseline 0.06832297318, candidate 0.06727950003. |
| Ordinary midpoint, log loss | pass | 0.0082639883805553 | 46 | Ordinary log. N=69, baseline 0.2687507995, candidate 0.2604868111. |
| Sphere midpoint, Brier loss | pass | 0.0010306867661756 | 46 | Sphere brier. N=69, baseline 0.06830956796, candidate 0.06727888119. |
| Sphere midpoint, log loss | pass | 0.0083559581324962 | 46 | Sphere log. N=69, baseline 0.2688380202, candidate 0.2604820621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=69, baseline 0.06832297318, candidate 0.06727950003. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=69, baseline 0.2688380202, candidate 0.2604820621. Score 0.0083559581324962. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24602

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24600](#phase-24600) · [Earlier phase 21602](../../question_series/browse/sleep_overlap.md#phase-21602) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014355193132507 | 64 | Ordinary brier. N=64, baseline 0.04618687028, candidate 0.04475135096. |
| Ordinary midpoint, log loss | pass | 0.010603869203445 | 64 | Ordinary log. N=64, baseline 0.2005751982, candidate 0.189971329. |
| Sphere midpoint, Brier loss | pass | 0.0013129664548027 | 64 | Sphere brier. N=64, baseline 0.04606263039, candidate 0.04474966393. |
| Sphere midpoint, log loss | pass | 0.0098198751106727 | 64 | Sphere log. N=64, baseline 0.199775709, candidate 0.1899558339. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=64, baseline 0.04618687028, candidate 0.04475135096. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=64, baseline 0.199775709, candidate 0.1899558339. Score 0.0098198751106727. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24603

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21603](../../question_series/browse/sleep_enrichment.md#phase-21603) · [Earlier phase 21603](../../question_series/browse/sleep_enrichment.md#phase-21603) (four_fail) · Follow [24604](#phase-24604) / [24605](#phase-24605)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00023547794099217 | 27 | Cross-fitted calibration. N=235, baseline 0.08298024855, candidate 0.08321572649. |
| Evaluation Brier loss | fail | -0.0035509918487084 | 40 | Evaluation. N=133, baseline 0.07596637506, candidate 0.07951736691. |
| Evaluation squared angular loss | fail | -0.03151585972145 | 40 | Evaluation angular loss. N=133, baseline 0.2176047994, candidate 0.2491206592. |
| Weakest evaluation block, Brier loss | fail | -0.0079951924841471 | 22 | Four block gains -0.001396533, -0.002221309, -0.007995192, -0.001898898. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08298024855, candidate 0.08321572649. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001396533, -0.002221309, -0.007995192, -0.001898898. Score -0.0079951924841471. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24604 and 24605. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24604

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24603](#phase-24603) · [Earlier phase 21604](../../question_series/browse/sleep_compression.md#phase-21604) (incomplete) · Follow [24606](#phase-24606)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.067599067599068 | 66 | Clue absent 68/78, present 62/66; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 54/59, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/59 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 68/78, present 62/66; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24606. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24605

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24603](#phase-24603) · [Earlier phase 21605](../../question_series/browse/sleep_sphere.md#phase-21605) (mixed) · Follow [24607](#phase-24607)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.08578431372549 | 40 | Clue absent 35/40, present 49/51; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 67/72, present 1/2; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/74 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 35/40, present 49/51; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24607. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24606

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24604](#phase-24604) · [Earlier phase 21606](../../question_series/browse/sleep_erasure.md#phase-21606) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013706278265986 | 59 | Ordinary brier. N=59, baseline 0.0785694383, candidate 0.07719881047. |
| Ordinary midpoint, log loss | pass | 0.0073479667052221 | 59 | Ordinary log. N=59, baseline 0.2955452432, candidate 0.2881972765. |
| Sphere midpoint, Brier loss | pass | 0.0013432840705066 | 59 | Sphere brier. N=59, baseline 0.07853750282, candidate 0.07719421875. |
| Sphere midpoint, log loss | pass | 0.0072226262688766 | 59 | Sphere log. N=59, baseline 0.2953897628, candidate 0.2881671365. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=59, baseline 0.0785694383, candidate 0.07719881047. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=59, baseline 0.2953897628, candidate 0.2881671365. Score 0.0072226262688766. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24607

Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24605](#phase-24605) · [Earlier phase 21607](../../question_series/browse/sleep_overlap.md#phase-21607) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012973860712268 | 40 | Ordinary brier. N=74, baseline 0.07618497053, candidate 0.07488758446. |
| Ordinary midpoint, log loss | pass | 0.0078114301232517 | 40 | Ordinary log. N=74, baseline 0.2916780003, candidate 0.2838665702. |
| Sphere midpoint, Brier loss | pass | 0.00122227538742 | 40 | Sphere brier. N=74, baseline 0.0761038111, candidate 0.07488153571. |
| Sphere midpoint, log loss | pass | 0.0074956228435184 | 40 | Sphere log. N=74, baseline 0.2913280156, candidate 0.2838323927. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=74, baseline 0.07618497053, candidate 0.07488758446. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=74, baseline 0.2913280156, candidate 0.2838323927. Score 0.0074956228435184. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24608

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21608](../../question_series/browse/sleep_enrichment.md#phase-21608) · [Earlier phase 21608](../../question_series/browse/sleep_enrichment.md#phase-21608) (mixed) · Follow [24609](#phase-24609) / [24610](#phase-24610)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00045902087372156 | 27 | Cross-fitted calibration. N=235, baseline 0.05684367928, candidate 0.0563846584. |
| Evaluation Brier loss | fail | -0.0054393063326628 | 40 | Evaluation. N=133, baseline 0.05685725403, candidate 0.06229656036. |
| Evaluation squared angular loss | fail | -0.042486381299952 | 40 | Evaluation angular loss. N=133, baseline 0.1672698538, candidate 0.2097562351. |
| Weakest evaluation block, Brier loss | fail | -0.0079575430256318 | 22 | Four block gains 0.0004587753, -0.005848718, -0.007957543, -0.006326183. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05684367928, candidate 0.0563846584. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0004587753, -0.005848718, -0.007957543, -0.006326183. Score -0.0079575430256318. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24609 and 24610. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24609

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24608](#phase-24608) · [Earlier phase 21609](../../question_series/browse/sleep_compression.md#phase-21609) (incomplete) · Follow [24611](#phase-24611)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.074592074592075 | 66 | Clue absent 7/78, present 1/66; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 5/59, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/59 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 7/78, present 1/66; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24611. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24610

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24608](#phase-24608) · [Earlier phase 21610](../../question_series/browse/sleep_sphere.md#phase-21610) (four_pass) · Follow [24612](#phase-24612)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10539215686275 | 40 | Clue absent 5/40, present 1/51; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 2/72, present 1/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/74 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 5/40, present 1/51; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24612. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24611

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24609](#phase-24609) · [Earlier phase 21611](../../question_series/browse/sleep_erasure.md#phase-21611) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00033978334204565 | 59 | Ordinary brier. N=59, baseline 0.07762739251, candidate 0.07796717586. |
| Ordinary midpoint, log loss | fail | -0.002603894532424 | 59 | Ordinary log. N=59, baseline 0.2906440836, candidate 0.2932479782. |
| Sphere midpoint, Brier loss | fail | -0.00032773931955052 | 59 | Sphere brier. N=59, baseline 0.07764432194, candidate 0.07797206126. |
| Sphere midpoint, log loss | fail | -0.002524726016052 | 59 | Sphere log. N=59, baseline 0.2907642339, candidate 0.2932889599. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=59, baseline 0.07762739251, candidate 0.07796717586. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=59, baseline 0.2907642339, candidate 0.2932889599. Score -0.002524726016052. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24612

Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24610](#phase-24610) · [Earlier phase 21612](../../question_series/browse/sleep_overlap.md#phase-21612) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0014397937470033 | 16 | Ordinary brier. N=74, baseline 0.04392997803, candidate 0.04536977178. |
| Ordinary midpoint, log loss | fail | -0.0037135577965242 | 16 | Ordinary log. N=74, baseline 0.2050221182, candidate 0.208735676. |
| Sphere midpoint, Brier loss | fail | -0.00095015311475474 | 16 | Sphere brier. N=74, baseline 0.04366267096, candidate 0.04461282407. |
| Sphere midpoint, log loss | fail | -0.0015829427811082 | 16 | Sphere log. N=74, baseline 0.2038371465, candidate 0.2054200893. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=74, baseline 0.04392997803, candidate 0.04536977178. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=74, baseline 0.2038371465, candidate 0.2054200893. Score -0.0015829427811082. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24613

Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21613](../../question_series/browse/sleep_enrichment.md#phase-21613) · [Earlier phase 21613](../../question_series/browse/sleep_enrichment.md#phase-21613) (mixed) · Follow [24614](#phase-24614) / [24615](#phase-24615)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0018233661551677 | 39 | Cross-fitted calibration. N=235, baseline 0.08282353786, candidate 0.08100017171. |
| Evaluation Brier loss | fail | -0.0035492783508201 | 56 | Evaluation. N=133, baseline 0.07664418085, candidate 0.0801934592. |
| Evaluation squared angular loss | fail | -0.036307027341071 | 56 | Evaluation angular loss. N=133, baseline 0.22074047, candidate 0.2570474974. |
| Weakest evaluation block, Brier loss | fail | -0.011242562036344 | 22 | Four block gains -0.002357414, 0.0007111312, -0.01124256, -0.002959196. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08282353786, candidate 0.08100017171. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.002357414, 0.0007111312, -0.01124256, -0.002959196. Score -0.011242562036344. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24614 and 24615. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24614

Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24613](#phase-24613) · [Earlier phase 21614](../../question_series/browse/sleep_compression.md#phase-21614) (incomplete) · Follow [24616](#phase-24616)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.098360655737705 | 61 | Clue absent 58/61, present 52/61; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 60/63; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/63 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 58/61, present 52/61; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24616. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24615

Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24613](#phase-24613) · [Earlier phase 21615](../../question_series/browse/sleep_sphere.md#phase-21615) (mixed) · Follow [24617](#phase-24617)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12531328320802 | 56 | Clue absent 56/57, present 48/56; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 59/67; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/70 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 56/57, present 48/56; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24617. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24616

Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24614](#phase-24614) · [Earlier phase 21616](../../question_series/browse/sleep_erasure.md#phase-21616) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0018840099004928 | 59 | Ordinary brier. N=63, baseline 0.05172060942, candidate 0.04983659952. |
| Ordinary midpoint, log loss | pass | 0.0089588946459422 | 59 | Ordinary log. N=63, baseline 0.2279225921, candidate 0.2189636974. |
| Sphere midpoint, Brier loss | pass | 0.0017541229086229 | 59 | Sphere brier. N=63, baseline 0.05154170561, candidate 0.0497875827. |
| Sphere midpoint, log loss | pass | 0.0083867065778803 | 59 | Sphere log. N=63, baseline 0.2271150313, candidate 0.2187283247. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=63, baseline 0.05172060942, candidate 0.04983659952. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=63, baseline 0.2271150313, candidate 0.2187283247. Score 0.0083867065778803. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24617

Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24615](#phase-24615) · [Earlier phase 21617](../../question_series/browse/sleep_overlap.md#phase-21617) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011034144987912 | 21 | Ordinary brier. N=70, baseline 0.1007770602, candidate 0.1018804747. |
| Ordinary midpoint, log loss | fail | -0.0051943480896193 | 21 | Ordinary log. N=70, baseline 0.3525122852, candidate 0.3577066332. |
| Sphere midpoint, Brier loss | fail | -0.00087027470604505 | 21 | Sphere brier. N=70, baseline 0.100776278, candidate 0.1016465527. |
| Sphere midpoint, log loss | fail | -0.0043062502233785 | 21 | Sphere log. N=70, baseline 0.3524191565, candidate 0.3567254067. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=70, baseline 0.1007770602, candidate 0.1018804747. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=70, baseline 0.3524191565, candidate 0.3567254067. Score -0.0043062502233785. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24618

Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21618](../../question_series/browse/sleep_enrichment.md#phase-21618) · [Earlier phase 21618](../../question_series/browse/sleep_enrichment.md#phase-21618) (mixed) · Follow [24619](#phase-24619) / [24620](#phase-24620)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0021014997111304 | 39 | Cross-fitted calibration. N=235, baseline 0.05730341834, candidate 0.05520191863. |
| Evaluation Brier loss | fail | -0.0041282300506676 | 56 | Evaluation. N=133, baseline 0.05671897006, candidate 0.06084720011. |
| Evaluation squared angular loss | fail | -0.043765644602866 | 56 | Evaluation angular loss. N=133, baseline 0.1652035157, candidate 0.2089691603. |
| Weakest evaluation block, Brier loss | fail | -0.0080622163047054 | 22 | Four block gains -0.001325688, -0.002633134, -0.008062216, -0.004341939. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05730341834, candidate 0.05520191863. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001325688, -0.002633134, -0.008062216, -0.004341939. Score -0.0080622163047054. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24619 and 24620. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24619

Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24618](#phase-24618) · [Earlier phase 21619](../../question_series/browse/sleep_compression.md#phase-21619) (incomplete) · Follow [24621](#phase-24621)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13114754098361 | 61 | Clue absent 0/61, present 8/61; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 3/63; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/63 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/61, present 8/61; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24621. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24620

Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24618](#phase-24618) · [Earlier phase 21620](../../question_series/browse/sleep_sphere.md#phase-21620) (four_pass) · Follow [24622](#phase-24622)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10714285714286 | 56 | Clue absent 0/57, present 6/56; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 5/67; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/70 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/57, present 6/56; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24622. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24621

Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24619](#phase-24619) · [Earlier phase 21621](../../question_series/browse/sleep_erasure.md#phase-21621) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011767214654166 | 23 | Ordinary brier. N=63, baseline 0.04842974678, candidate 0.04960646824. |
| Ordinary midpoint, log loss | fail | -0.0053301506653851 | 23 | Ordinary log. N=63, baseline 0.2118233112, candidate 0.2171534619. |
| Sphere midpoint, Brier loss | fail | -0.00092893079212693 | 23 | Sphere brier. N=63, baseline 0.04815215788, candidate 0.04908108867. |
| Sphere midpoint, log loss | fail | -0.004370320328411 | 23 | Sphere log. N=63, baseline 0.2103057202, candidate 0.2146760406. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=63, baseline 0.04842974678, candidate 0.04960646824. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=63, baseline 0.2103057202, candidate 0.2146760406. Score -0.004370320328411. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24622

Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24620](#phase-24620) · [Earlier phase 21622](../../question_series/browse/sleep_overlap.md#phase-21622) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0005020894816052 | 21 | Ordinary brier. N=70, baseline 0.06625794888, candidate 0.06676003836. |
| Ordinary midpoint, log loss | fail | -0.0031234857115561 | 21 | Ordinary log. N=70, baseline 0.2562567641, candidate 0.2593802499. |
| Sphere midpoint, Brier loss | fail | -0.00040738328830479 | 21 | Sphere brier. N=70, baseline 0.0662028847, candidate 0.06661026799. |
| Sphere midpoint, log loss | fail | -0.002699854851021 | 21 | Sphere log. N=70, baseline 0.2557587593, candidate 0.2584586141. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=70, baseline 0.06625794888, candidate 0.06676003836. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=70, baseline 0.2557587593, candidate 0.2584586141. Score -0.002699854851021. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
