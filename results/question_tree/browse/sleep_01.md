# Reports after awakening · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24373

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · [Earlier phase 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) (incomplete) · Follow [24374](#phase-24374) / [24375](#phase-24375)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 235 cases, minimum required support 4. |
| Evaluation Brier loss | pass | 0.0019659125130103 | 9 | Evaluation. N=133, baseline 0.07550268852, candidate 0.073536776. |
| Evaluation squared angular loss | pass | 0.0025648540771429 | 9 | Evaluation angular loss. N=133, baseline 0.2168808368, candidate 0.2143159827. |
| Weakest evaluation block, Brier loss | fail | -0.0010568312113386 | 9 | Four block gains 0.001967637, 0.005143877, -0.001056831, -0.00102736. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.07550268852, candidate 0.073536776. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001967637, 0.005143877, -0.001056831, -0.00102736. Score -0.0010568312113386. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24374 and 24375. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 24374

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24373](#phase-24373) · [Earlier phase 21374](../../question_series/browse/sleep_compression.md#phase-21374) (incomplete) · Follow [24376](#phase-24376)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22222222222222 | 9 | Clue absent 7/9, present 10/10; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 1/2, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 7/9, present 10/10; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24376. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24375

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24373](#phase-24373) · [Earlier phase 21375](../../question_series/browse/sleep_sphere.md#phase-21375) (incomplete) · Follow [24377](#phase-24377)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.026151076052474 | 107 | Clue absent 98/109, present 99/107; direction +1. |
| Evaluation rate difference | fail | 0.081498829039813 | 61 | Clue absent 62/70, present 59/61; direction +1. |
| Matched evaluation difference | fail | 0.089173955296404 | 131 | Matched 131/131 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.065105386416862 | 61 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 98/109, present 99/107; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.065105386416862. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24377. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24376

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24374](#phase-24374) · [Earlier phase 21376](../../question_series/browse/sleep_erasure.md#phase-21376) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 2 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 2 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24377

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24375](#phase-24375) · [Earlier phase 21377](../../question_series/browse/sleep_overlap.md#phase-21377) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00041695846595101 | 102 | Ordinary brier. N=131, baseline 0.07024677511, candidate 0.07066373358. |
| Ordinary midpoint, log loss | fail | -0.0025510955192903 | 102 | Ordinary log. N=131, baseline 0.2681645494, candidate 0.2707156449. |
| Sphere midpoint, Brier loss | fail | -0.00041746366702367 | 102 | Sphere brier. N=131, baseline 0.07024502354, candidate 0.0706624872. |
| Sphere midpoint, log loss | fail | -0.0025566455458852 | 102 | Sphere log. N=131, baseline 0.2681514251, candidate 0.2707080706. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.07024677511, candidate 0.07066373358. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=131, baseline 0.2681514251, candidate 0.2707080706. Score -0.0025566455458852. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24378

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21378](../../question_series/browse/sleep_enrichment.md#phase-21378) · [Earlier phase 21378](../../question_series/browse/sleep_enrichment.md#phase-21378) (incomplete) · Follow [24379](#phase-24379) / [24380](#phase-24380)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 235 cases, minimum required support 4. |
| Evaluation Brier loss | pass | 0.0011334682798635 | 9 | Evaluation. N=133, baseline 0.05571038034, candidate 0.05457691206. |
| Evaluation squared angular loss | pass | 0.00025936018186742 | 9 | Evaluation angular loss. N=133, baseline 0.1596288407, candidate 0.1593694806. |
| Weakest evaluation block, Brier loss | fail | -9.3161695025067e-05 | 9 | Four block gains 3.752554e-05, 0.002828799, -9.31617e-05, 1.960146e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.05571038034, candidate 0.05457691206. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 3.752554e-05, 0.002828799, -9.31617e-05, 1.960146e-05. Score -9.3161695025067e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24379 and 24380. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 24379

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24378](#phase-24378) · [Earlier phase 21379](../../question_series/browse/sleep_compression.md#phase-21379) (incomplete) · Follow [24381](#phase-24381)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22222222222222 | 9 | Clue absent 2/9, present 0/10; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 1/2, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/9, present 0/10; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24381. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24380

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24378](#phase-24378) · [Earlier phase 21380](../../question_series/browse/sleep_sphere.md#phase-21380) (incomplete) · Follow [24382](#phase-24382)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0010288947955072 | 107 | Clue absent 6/109, present 6/107; direction +1. |
| Evaluation rate difference | fail | -0.03864168618267 | 61 | Clue absent 5/70, present 2/61; direction +1. |
| Matched evaluation difference | fail | -0.056287657920311 | 131 | Matched 131/131 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.055035128805621 | 61 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 6/109, present 6/107; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.055035128805621. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24382. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24381

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24379](#phase-24379) · [Earlier phase 21381](../../question_series/browse/sleep_erasure.md#phase-21381) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 2 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 2 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 2 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24382

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24380](#phase-24380) · [Earlier phase 21382](../../question_series/browse/sleep_overlap.md#phase-21382) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00016769927351801 | 102 | Ordinary brier. N=131, baseline 0.05061709625, candidate 0.05044939698. |
| Ordinary midpoint, log loss | pass | 0.0015304336872907 | 102 | Ordinary log. N=131, baseline 0.2088530173, candidate 0.2073225837. |
| Sphere midpoint, Brier loss | pass | 0.00016701481590715 | 102 | Sphere brier. N=131, baseline 0.05061696613, candidate 0.05044995132. |
| Sphere midpoint, log loss | pass | 0.0015249300686166 | 102 | Sphere log. N=131, baseline 0.2088518459, candidate 0.2073269159. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.05061709625, candidate 0.05044939698. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=131, baseline 0.2088518459, candidate 0.2073269159. Score 0.0015249300686166. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24383

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21383](../../question_series/browse/sleep_enrichment.md#phase-21383) · [Earlier phase 21383](../../question_series/browse/sleep_enrichment.md#phase-21383) (mixed) · Follow [24384](#phase-24384) / [24385](#phase-24385)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 2.6098421876911e-05 | 6 | Cross-fitted calibration. N=235, baseline 0.08262851122, candidate 0.0826024128. |
| Evaluation Brier loss | fail | -0.0018859149163665 | 52 | Evaluation. N=133, baseline 0.07810768418, candidate 0.07999359909. |
| Evaluation squared angular loss | fail | -0.021609259740568 | 52 | Evaluation angular loss. N=133, baseline 0.2285148538, candidate 0.2501241135. |
| Weakest evaluation block, Brier loss | fail | -0.0061708745401052 | 22 | Four block gains 0.0002635482, 0.0001035641, -0.006170875, -0.002101663. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08262851122, candidate 0.0826024128. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0002635482, 0.0001035641, -0.006170875, -0.002101663. Score -0.0061708745401052. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24384 and 24385. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24384

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24383](#phase-24383) · [Earlier phase 21384](../../question_series/browse/sleep_compression.md#phase-21384) (incomplete) · Follow [24386](#phase-24386)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13461538461538 | 10 | Clue absent 45/52, present 10/10; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 59/61, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/61 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 45/52, present 10/10; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24386. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24385

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24383](#phase-24383) · [Earlier phase 21385](../../question_series/browse/sleep_sphere.md#phase-21385) (mixed) · Follow [24387](#phase-24387)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.065137354856981 | 66 | Clue absent 58/66, present 101/107; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 62/70, present 1/2; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/72 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 58/66, present 101/107; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24387. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24386

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24384](#phase-24384) · [Earlier phase 21386](../../question_series/browse/sleep_erasure.md#phase-21386) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011850442423027 | 20 | Ordinary brier. N=61, baseline 0.04121652552, candidate 0.04240156976. |
| Ordinary midpoint, log loss | fail | -0.0049782014258419 | 20 | Ordinary log. N=61, baseline 0.2018281114, candidate 0.2068063128. |
| Sphere midpoint, Brier loss | fail | -0.0011172071852275 | 20 | Sphere brier. N=61, baseline 0.041176355, candidate 0.04229356218. |
| Sphere midpoint, log loss | fail | -0.0047092423346909 | 20 | Sphere log. N=61, baseline 0.2016507264, candidate 0.2063599687. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=61, baseline 0.04121652552, candidate 0.04240156976. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=61, baseline 0.2016507264, candidate 0.2063599687. Score -0.0047092423346909. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24387

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24385](#phase-24385) · [Earlier phase 21387](../../question_series/browse/sleep_overlap.md#phase-21387) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0006463900699592 | 66 | Ordinary brier. N=72, baseline 0.1105333556, candidate 0.1111797457. |
| Ordinary midpoint, log loss | fail | -0.0037016421401941 | 66 | Ordinary log. N=72, baseline 0.3835602011, candidate 0.3872618433. |
| Sphere midpoint, Brier loss | fail | -0.00062194179348059 | 66 | Sphere brier. N=72, baseline 0.1105626504, candidate 0.1111845922. |
| Sphere midpoint, log loss | fail | -0.0035542401889669 | 66 | Sphere log. N=72, baseline 0.3837392, candidate 0.3872934401. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=72, baseline 0.1105333556, candidate 0.1111797457. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=72, baseline 0.3837392, candidate 0.3872934401. Score -0.0035542401889669. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24388

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21388](../../question_series/browse/sleep_enrichment.md#phase-21388) · [Earlier phase 21388](../../question_series/browse/sleep_enrichment.md#phase-21388) (mixed) · Follow [24389](#phase-24389) / [24390](#phase-24390)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00024155980158828 | 17 | Cross-fitted calibration. N=235, baseline 0.05635844692, candidate 0.05660000672. |
| Evaluation Brier loss | fail | -0.00073516297047774 | 26 | Evaluation. N=133, baseline 0.05881397652, candidate 0.05954913949. |
| Evaluation squared angular loss | fail | -0.002370398983541 | 26 | Evaluation angular loss. N=133, baseline 0.1773131291, candidate 0.179683528. |
| Weakest evaluation block, Brier loss | fail | -0.0018782340408154 | 22 | Four block gains 0.0003996996, -0.000329883, -0.001878234, -0.001046282. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05635844692, candidate 0.05660000672. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [central slow fraction rising from early to late]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0003996996, -0.000329883, -0.001878234, -0.001046282. Score -0.0018782340408154. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24389 and 24390. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24389

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24388](#phase-24388) · [Earlier phase 21389](../../question_series/browse/sleep_compression.md#phase-21389) (incomplete) · Follow [24391](#phase-24391)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.032051282051282 | 26 | Clue absent 3/36, present 3/26; direction +1. |
| Evaluation rate difference | fail | -0.055555555555556 | 25 | Clue absent 2/36, present 0/25; direction +1. |
| Matched evaluation difference | fail | -0.057777777777778 | 61 | Matched 61/61 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.083333333333333 | 25 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/36, present 3/26; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.083333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24391. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24390

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24388](#phase-24388) · [Earlier phase 21390](../../question_series/browse/sleep_sphere.md#phase-21390) (four_pass) · Follow [24392](#phase-24392)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.021524064171123 | 85 | Clue absent 5/88, present 3/85; direction -1. |
| Evaluation rate difference | fail | 0.0625 | 24 | Clue absent 3/24, present 3/48; direction -1. |
| Matched evaluation difference | fail | 0.081190476190476 | 70 | Matched 70/72 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.020833333333333 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 5/88, present 3/85; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.020833333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24392. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24391

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24389](#phase-24389) · [Earlier phase 21391](../../question_series/browse/sleep_erasure.md#phase-21391) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00050488413697697 | 26 | Ordinary brier. N=61, baseline 0.03762642332, candidate 0.03813130745. |
| Ordinary midpoint, log loss | fail | -0.0027766410010626 | 26 | Ordinary log. N=61, baseline 0.1846160634, candidate 0.1873927044. |
| Sphere midpoint, Brier loss | fail | -0.00050884070758005 | 26 | Sphere brier. N=61, baseline 0.03759310179, candidate 0.0381019425. |
| Sphere midpoint, log loss | fail | -0.002793709789659 | 26 | Sphere log. N=61, baseline 0.1844523001, candidate 0.1872460099. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=61, baseline 0.03762642332, candidate 0.03813130745. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=61, baseline 0.1844523001, candidate 0.1872460099. Score -0.002793709789659. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24392

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24390](#phase-24390) · [Earlier phase 21392](../../question_series/browse/sleep_overlap.md#phase-21392) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00013188054659269 | 72 | Ordinary brier. N=72, baseline 0.07734854516, candidate 0.07748042571. |
| Ordinary midpoint, log loss | fail | -0.0012072810222711 | 72 | Ordinary log. N=72, baseline 0.2952573413, candidate 0.2964646224. |
| Sphere midpoint, Brier loss | fail | -0.00012240860255532 | 72 | Sphere brier. N=72, baseline 0.07735896735, candidate 0.07748137595. |
| Sphere midpoint, log loss | fail | -0.0011127545458812 | 72 | Sphere log. N=72, baseline 0.295361654, candidate 0.2964744085. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=72, baseline 0.07734854516, candidate 0.07748042571. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=72, baseline 0.295361654, candidate 0.2964744085. Score -0.0011127545458812. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24393

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21393](../../question_series/browse/sleep_enrichment.md#phase-21393) · [Earlier phase 21393](../../question_series/browse/sleep_enrichment.md#phase-21393) (mixed) · Follow [24394](#phase-24394) / [24395](#phase-24395)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00011994509667944 | 19 | Cross-fitted calibration. N=235, baseline 0.08254559712, candidate 0.08266554222. |
| Evaluation Brier loss | fail | -0.00096492463584058 | 33 | Evaluation. N=133, baseline 0.07838513708, candidate 0.07935006171. |
| Evaluation squared angular loss | fail | -0.0043588856935595 | 33 | Evaluation angular loss. N=133, baseline 0.2305835656, candidate 0.2349424513. |
| Weakest evaluation block, Brier loss | fail | -0.0035405516354345 | 22 | Four block gains 0.005198453, -0.001651516, -0.003540552, -0.001345446. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08254559712, candidate 0.08266554222. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005198453, -0.001651516, -0.003540552, -0.001345446. Score -0.0035405516354345. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24394 and 24395. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24394

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24393](#phase-24393) · [Earlier phase 21394](../../question_series/browse/sleep_compression.md#phase-21394) (incomplete) · Follow [24396](#phase-24396)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.037229437229437 | 33 | Clue absent 31/35, present 28/33; direction -1. |
| Evaluation rate difference | fail | -0.125 | 30 | Clue absent 28/32, present 30/30; direction -1. |
| Matched evaluation difference | fail | -0.13664596273292 | 62 | Matched 62/62 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.15625 | 30 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 31/35, present 28/33; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.15625. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24396. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24395

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24393](#phase-24393) · [Earlier phase 21395](../../question_series/browse/sleep_sphere.md#phase-21395) (four_pass) · Follow [24397](#phase-24397)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.072719449225473 | 83 | Clue absent 74/83, present 81/84; direction +1. |
| Evaluation rate difference | fail | 0.060483870967742 | 31 | Clue absent 35/40, present 29/31; direction +1. |
| Matched evaluation difference | fail | 0.042905982905983 | 69 | Matched 69/71 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.028225806451613 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 74/83, present 81/84; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.028225806451613. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24397. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24396

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24394](#phase-24394) · [Earlier phase 21396](../../question_series/browse/sleep_erasure.md#phase-21396) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0040341154928115 | 13 | Ordinary brier. N=62, baseline 0.06731927728, candidate 0.07135339277. |
| Ordinary midpoint, log loss | fail | -0.013312332023651 | 13 | Ordinary log. N=62, baseline 0.273034723, candidate 0.286347055. |
| Sphere midpoint, Brier loss | fail | -0.0036075309024564 | 13 | Sphere brier. N=62, baseline 0.06728991251, candidate 0.07089744342. |
| Sphere midpoint, log loss | fail | -0.011946063225091 | 13 | Sphere log. N=62, baseline 0.272919136, candidate 0.2848651992. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=62, baseline 0.06731927728, candidate 0.07135339277. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=62, baseline 0.272919136, candidate 0.2848651992. Score -0.011946063225091. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24397

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24395](#phase-24395) · [Earlier phase 21397](../../question_series/browse/sleep_overlap.md#phase-21397) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012108438579591 | 59 | Ordinary brier. N=71, baseline 0.08854130211, candidate 0.08975214597. |
| Ordinary midpoint, log loss | fail | -0.0081583230683253 | 59 | Ordinary log. N=71, baseline 0.3198476507, candidate 0.3280059737. |
| Sphere midpoint, Brier loss | fail | -0.0011505784272646 | 59 | Sphere brier. N=71, baseline 0.08858095851, candidate 0.08973153694. |
| Sphere midpoint, log loss | fail | -0.0078234846960799 | 59 | Sphere log. N=71, baseline 0.3201066128, candidate 0.3279300975. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=71, baseline 0.08854130211, candidate 0.08975214597. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=71, baseline 0.3201066128, candidate 0.3279300975. Score -0.0078234846960799. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24398

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21398](../../question_series/browse/sleep_enrichment.md#phase-21398) · [Earlier phase 21398](../../question_series/browse/sleep_enrichment.md#phase-21398) (mixed) · Follow [24399](#phase-24399) / [24400](#phase-24400)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00082194237468521 | 7 | Cross-fitted calibration. N=235, baseline 0.05543092172, candidate 0.05625286409. |
| Evaluation Brier loss | fail | -0.0091303512572623 | 13 | Evaluation. N=133, baseline 0.05955730999, candidate 0.06868766125. |
| Evaluation squared angular loss | fail | -0.028367291514058 | 13 | Evaluation angular loss. N=133, baseline 0.1804976022, candidate 0.2088648938. |
| Weakest evaluation block, Brier loss | fail | -0.010061736849477 | 13 | Four block gains -0.008797041, -0.01006174, -0.007814575, -0.009270814. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05543092172, candidate 0.05625286409. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [central slow fraction rising from early to late]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.008797041, -0.01006174, -0.007814575, -0.009270814. Score -0.010061736849477. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24399 and 24400. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24399

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24398](#phase-24398) · [Earlier phase 21399](../../question_series/browse/sleep_compression.md#phase-21399) (incomplete) · Follow [24401](#phase-24401)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13986013986014 | 13 | Clue absent 5/55, present 3/13; direction +1. |
| Evaluation rate difference | fail | -0.038662486938349 | 29 | Clue absent 2/29, present 1/33; direction +1. |
| Matched evaluation difference | fail | -0.064182194616977 | 62 | Matched 62/62 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.073145245559039 | 29 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 5/55, present 3/13; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.073145245559039. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24401. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24400

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24398](#phase-24398) · [Earlier phase 21400](../../question_series/browse/sleep_sphere.md#phase-21400) (four_pass) · Follow [24402](#phase-24402)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.012866015971606 | 69 | Clue absent 3/69, present 3/98; direction -1. |
| Evaluation rate difference | fail | 0.046774193548387 | 31 | Clue absent 3/31, present 2/40; direction -1. |
| Matched evaluation difference | fail | 0.074017094017094 | 69 | Matched 69/71 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.014516129032258 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 3/69, present 3/98; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.014516129032258. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24402. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24401

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24399](#phase-24399) · [Earlier phase 21401](../../question_series/browse/sleep_erasure.md#phase-21401) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0052262145674494 | 6 | Ordinary brier. N=62, baseline 0.05948982497, candidate 0.06471603954. |
| Ordinary midpoint, log loss | fail | -0.016818622929404 | 6 | Ordinary log. N=62, baseline 0.2557606597, candidate 0.2725792827. |
| Sphere midpoint, Brier loss | fail | -0.0045323994671367 | 6 | Sphere brier. N=62, baseline 0.05876994406, candidate 0.06330234352. |
| Sphere midpoint, log loss | fail | -0.015274382307587 | 6 | Sphere log. N=62, baseline 0.2533465725, candidate 0.2686209548. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=62, baseline 0.05948982497, candidate 0.06471603954. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=62, baseline 0.2533465725, candidate 0.2686209548. Score -0.015274382307587. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24402

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24400](#phase-24400) · [Earlier phase 21402](../../question_series/browse/sleep_overlap.md#phase-21402) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00026756147169116 | 59 | Ordinary brier. N=71, baseline 0.06622010154, candidate 0.06648766301. |
| Ordinary midpoint, log loss | fail | -0.0046161795157736 | 59 | Ordinary log. N=71, baseline 0.2625818928, candidate 0.2671980723. |
| Sphere midpoint, Brier loss | fail | -0.0002703629501789 | 59 | Sphere brier. N=71, baseline 0.06622828332, candidate 0.06649864627. |
| Sphere midpoint, log loss | fail | -0.005095413044609 | 59 | Sphere log. N=71, baseline 0.2626791884, candidate 0.2677746014. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=71, baseline 0.06622010154, candidate 0.06648766301. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=71, baseline 0.2626791884, candidate 0.2677746014. Score -0.005095413044609. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24403

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21403](../../question_series/browse/sleep_enrichment.md#phase-21403) · [Earlier phase 21403](../../question_series/browse/sleep_enrichment.md#phase-21403) (mixed) · Follow [24404](#phase-24404) / [24405](#phase-24405)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0006754157387483 | 5 | Cross-fitted calibration. N=235, baseline 0.08236684841, candidate 0.08304226414. |
| Evaluation Brier loss | fail | -0.0016976967537971 | 9 | Evaluation. N=133, baseline 0.07835853783, candidate 0.08005623458. |
| Evaluation squared angular loss | fail | -0.017002443091305 | 9 | Evaluation angular loss. N=133, baseline 0.2376198048, candidate 0.2546222479. |
| Weakest evaluation block, Brier loss | fail | -0.0029886480537923 | 9 | Four block gains -0.001593822, -0.001138406, -0.002988648, -0.00112059. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08236684841, candidate 0.08304226414. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001593822, -0.001138406, -0.002988648, -0.00112059. Score -0.0029886480537923. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24404 and 24405. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24404

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24403](#phase-24403) · [Earlier phase 21404](../../question_series/browse/sleep_compression.md#phase-21404) (incomplete) · Follow [24406](#phase-24406)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.04040404040404 | 9 | Clue absent 28/33, present 8/9; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 65/70, present 1/2; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/72 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 28/33, present 8/9; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24406. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24405

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24403](#phase-24403) · [Earlier phase 21405](../../question_series/browse/sleep_sphere.md#phase-21405) (mixed) · Follow [24407](#phase-24407)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.071350762527233 | 85 | Clue absent 75/85, present 103/108; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 56/61, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/61 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 75/85, present 103/108; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24407. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24406

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24404](#phase-24404) · [Earlier phase 21406](../../question_series/browse/sleep_erasure.md#phase-21406) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0036142032432368 | 9 | Ordinary brier. N=72, baseline 0.0818501744, candidate 0.08546437764. |
| Ordinary midpoint, log loss | fail | -0.011614823188944 | 9 | Ordinary log. N=72, baseline 0.3109863244, candidate 0.3226011476. |
| Sphere midpoint, Brier loss | fail | -0.0033082310633164 | 9 | Sphere brier. N=72, baseline 0.08184413571, candidate 0.08515236678. |
| Sphere midpoint, log loss | fail | -0.010641678746313 | 9 | Sphere log. N=72, baseline 0.3109634466, candidate 0.3216051253. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=72, baseline 0.0818501744, candidate 0.08546437764. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=72, baseline 0.3109634466, candidate 0.3216051253. Score -0.010641678746313. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24407

Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24405](#phase-24405) · [Earlier phase 21407](../../question_series/browse/sleep_overlap.md#phase-21407) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00089955574066193 | 61 | Ordinary brier. N=61, baseline 0.07561064444, candidate 0.0747110887. |
| Ordinary midpoint, log loss | pass | 0.0057456721964207 | 61 | Ordinary log. N=61, baseline 0.2856648383, candidate 0.2799191661. |
| Sphere midpoint, Brier loss | pass | 0.00086122599027723 | 61 | Sphere brier. N=61, baseline 0.07557393706, candidate 0.07471271107. |
| Sphere midpoint, log loss | pass | 0.0055421101741113 | 61 | Sphere log. N=61, baseline 0.2854618162, candidate 0.279919706. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=61, baseline 0.07561064444, candidate 0.0747110887. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=61, baseline 0.2854618162, candidate 0.279919706. Score 0.0055421101741113. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24408

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21408](../../question_series/browse/sleep_enrichment.md#phase-21408) · [Earlier phase 21408](../../question_series/browse/sleep_enrichment.md#phase-21408) (mixed) · Follow [24409](#phase-24409) / [24410](#phase-24410)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00035345374870224 | 5 | Cross-fitted calibration. N=235, baseline 0.05544849667, candidate 0.05580195041. |
| Evaluation Brier loss | fail | -0.00078446792076449 | 9 | Evaluation. N=133, baseline 0.06328717693, candidate 0.06407164485. |
| Evaluation squared angular loss | fail | -0.015898181498289 | 9 | Evaluation angular loss. N=133, baseline 0.201932309, candidate 0.2178304905. |
| Weakest evaluation block, Brier loss | fail | -0.001785174796986 | 9 | Four block gains 0.00019182, -0.0006264003, -0.001785175, -0.0005567062. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05544849667, candidate 0.05580195041. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00019182, -0.0006264003, -0.001785175, -0.0005567062. Score -0.001785174796986. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24409 and 24410. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24409

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24408](#phase-24408) · [Earlier phase 21409](../../question_series/browse/sleep_compression.md#phase-21409) (incomplete) · Follow [24411](#phase-24411)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.04040404040404 | 9 | Clue absent 5/33, present 1/9; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 2/70, present 1/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/72 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 5/33, present 1/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24411. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24410

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24408](#phase-24408) · [Earlier phase 21410](../../question_series/browse/sleep_sphere.md#phase-21410) (four_pass) · Follow [24412](#phase-24412)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.073093681917211 | 85 | Clue absent 7/85, present 1/108; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 5/61, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/61 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 7/85, present 1/108; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24412. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24411

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24409](#phase-24409) · [Earlier phase 21411](../../question_series/browse/sleep_erasure.md#phase-21411) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0035869701277684 | 9 | Ordinary brier. N=72, baseline 0.05322215342, candidate 0.05680912355. |
| Ordinary midpoint, log loss | fail | -0.010755250473302 | 9 | Ordinary log. N=72, baseline 0.2407872188, candidate 0.2515424692. |
| Sphere midpoint, Brier loss | fail | -0.0031931931759345 | 9 | Sphere brier. N=72, baseline 0.05321306611, candidate 0.05640625928. |
| Sphere midpoint, log loss | fail | -0.0094780379769716 | 9 | Sphere log. N=72, baseline 0.2407527905, candidate 0.2502308284. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=72, baseline 0.05322215342, candidate 0.05680912355. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=72, baseline 0.2407527905, candidate 0.2502308284. Score -0.0094780379769716. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24412

Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24410](#phase-24410) · [Earlier phase 21412](../../question_series/browse/sleep_overlap.md#phase-21412) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00093993317784438 | 61 | Ordinary brier. N=61, baseline 0.07551936748, candidate 0.07645930066. |
| Ordinary midpoint, log loss | fail | -0.0091628391118866 | 61 | Ordinary log. N=61, baseline 0.2856061562, candidate 0.2947689953. |
| Sphere midpoint, Brier loss | fail | -0.00088769163207311 | 61 | Sphere brier. N=61, baseline 0.07557903212, candidate 0.07646672375. |
| Sphere midpoint, log loss | fail | -0.0087513441232641 | 61 | Sphere log. N=61, baseline 0.2860996192, candidate 0.2948509633. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=61, baseline 0.07551936748, candidate 0.07645930066. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=61, baseline 0.2860996192, candidate 0.2948509633. Score -0.0087513441232641. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24413

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21413](../../question_series/browse/sleep_enrichment.md#phase-21413) · [Earlier phase 21413](../../question_series/browse/sleep_enrichment.md#phase-21413) (incomplete) · Follow [24414](#phase-24414) / [24415](#phase-24415)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0025649542684994 | 6 | Cross-fitted calibration. N=235, baseline 0.08214420468, candidate 0.07957925041. |
| Evaluation Brier loss | fail | -0.0047805777339146 | 72 | Evaluation. N=133, baseline 0.07683868235, candidate 0.08161926009. |
| Evaluation squared angular loss | fail | -0.032163696143795 | 72 | Evaluation angular loss. N=133, baseline 0.2331245062, candidate 0.2652882024. |
| Weakest evaluation block, Brier loss | fail | -0.010533999608074 | 22 | Four block gains -0.004531114, -0.001698428, -0.010534, -0.003442147. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08214420468, candidate 0.07957925041. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004531114, -0.001698428, -0.010534, -0.003442147. Score -0.010533999608074. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24414 and 24415. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24414

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24413](#phase-24413) · [Earlier phase 21414](../../question_series/browse/sleep_compression.md#phase-21414) (incomplete) · Follow [24416](#phase-24416)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.021739130434783 | 10 | Clue absent 45/46, present 10/10; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/0 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 45/46, present 10/10; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24416. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24415

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24413](#phase-24413) · [Earlier phase 21415](../../question_series/browse/sleep_sphere.md#phase-21415) (incomplete) · Follow [24417](#phase-24417)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11721183800623 | 72 | Clue absent 69/72, present 90/107; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 119/130; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/133 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 69/72, present 90/107; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24417. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24416

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24414](#phase-24414) · [Earlier phase 21416](../../question_series/browse/sleep_erasure.md#phase-21416) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 0 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 0 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 0 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 0 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 0 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 0 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24417

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24415](#phase-24415) · [Earlier phase 21417](../../question_series/browse/sleep_overlap.md#phase-21417) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00038779829304188 | 27 | Ordinary brier. N=133, baseline 0.07863796098, candidate 0.07902575927. |
| Ordinary midpoint, log loss | fail | -0.0016190866854767 | 27 | Ordinary log. N=133, baseline 0.298556353, candidate 0.3001754396. |
| Sphere midpoint, Brier loss | fail | -0.00035496305336788 | 27 | Sphere brier. N=133, baseline 0.07853439193, candidate 0.07888935498. |
| Sphere midpoint, log loss | fail | -0.0015021329389021 | 27 | Sphere log. N=133, baseline 0.29808947, candidate 0.2995916029. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=133, baseline 0.07863796098, candidate 0.07902575927. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=133, baseline 0.29808947, candidate 0.2995916029. Score -0.0015021329389021. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24418

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21418](../../question_series/browse/sleep_enrichment.md#phase-21418) · [Earlier phase 21418](../../question_series/browse/sleep_enrichment.md#phase-21418) (incomplete) · Follow [24419](#phase-24419) / [24420](#phase-24420)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0028871343089554 | 6 | Cross-fitted calibration. N=235, baseline 0.05596961271, candidate 0.0530824784. |
| Evaluation Brier loss | fail | -0.0046702220983186 | 72 | Evaluation. N=133, baseline 0.05694867957, candidate 0.06161890167. |
| Evaluation squared angular loss | fail | -0.038391973321747 | 72 | Evaluation angular loss. N=133, baseline 0.1768507777, candidate 0.215242751. |
| Weakest evaluation block, Brier loss | fail | -0.0084675680971977 | 22 | Four block gains -0.001772041, -0.002914372, -0.008467568, -0.005836986. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05596961271, candidate 0.0530824784. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001772041, -0.002914372, -0.008467568, -0.005836986. Score -0.0084675680971977. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24419 and 24420. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24419

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24418](#phase-24418) · [Earlier phase 21419](../../question_series/browse/sleep_compression.md#phase-21419) (incomplete) · Follow [24421](#phase-24421)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 10 | Clue absent 0/46, present 0/10; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/0 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/46, present 0/10; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24421. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24420

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24418](#phase-24418) · [Earlier phase 21420](../../question_series/browse/sleep_sphere.md#phase-21420) (incomplete) · Follow [24422](#phase-24422)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13084112149533 | 72 | Clue absent 0/72, present 14/107; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 8/130; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/133 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/72, present 14/107; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24422. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24421

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24419](#phase-24419) · [Earlier phase 21421](../../question_series/browse/sleep_erasure.md#phase-21421) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 0 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 0 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 0 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 0 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 0 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 0 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24422

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24420](#phase-24420) · [Earlier phase 21422](../../question_series/browse/sleep_overlap.md#phase-21422) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0015939735450304 | 27 | Ordinary brier. N=133, baseline 0.05854839731, candidate 0.06014237085. |
| Ordinary midpoint, log loss | fail | -0.0076514485376992 | 27 | Ordinary log. N=133, baseline 0.2394385008, candidate 0.2470899493. |
| Sphere midpoint, Brier loss | fail | -0.0013630962863384 | 27 | Sphere brier. N=133, baseline 0.05839872499, candidate 0.05976182128. |
| Sphere midpoint, log loss | fail | -0.0067512317671195 | 27 | Sphere log. N=133, baseline 0.2385138724, candidate 0.2452651042. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=133, baseline 0.05854839731, candidate 0.06014237085. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=133, baseline 0.2385138724, candidate 0.2452651042. Score -0.0067512317671195. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
