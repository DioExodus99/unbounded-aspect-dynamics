# Reports after awakening · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24523

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21523](../../question_series/browse/sleep_enrichment.md#phase-21523) · [Earlier phase 21523](../../question_series/browse/sleep_enrichment.md#phase-21523) (mixed) · Follow [24524](#phase-24524) / [24525](#phase-24525)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.0036019506803307 | 8 | Evaluation. N=133, baseline 0.07819957562, candidate 0.0818015263. |
| Evaluation squared angular loss | fail | -0.027963402577566 | 8 | Evaluation angular loss. N=133, baseline 0.2362586082, candidate 0.2642220108. |
| Weakest evaluation block, Brier loss | fail | -0.0093714161258944 | 8 | Four block gains -0.005579048, 0.001413363, -0.009371416, -0.004756474. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.07819957562, candidate 0.0818015263. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.005579048, 0.001413363, -0.009371416, -0.004756474. Score -0.0093714161258944. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24524 and 24525. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 24524

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24523](#phase-24523) · [Earlier phase 21524](../../question_series/browse/sleep_compression.md#phase-21524) (incomplete) · Follow [24526](#phase-24526)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.091841491841492 | 78 | Clue absent 106/110, present 68/78; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 1/1, present 59/64; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/65 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 106/110, present 68/78; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24526. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24525

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24523](#phase-24523) · [Earlier phase 21525](../../question_series/browse/sleep_sphere.md#phase-21525) (mixed) · Follow [24527](#phase-24527)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17948717948718 | 8 | Clue absent 8/8, present 32/39; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 2/2, present 60/66; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/68 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 8/8, present 32/39; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24527. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24526

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24524](#phase-24524) · [Earlier phase 21526](../../question_series/browse/sleep_erasure.md#phase-21526) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013254659414977 | 65 | Ordinary brier. N=65, baseline 0.07166776815, candidate 0.07034230221. |
| Ordinary midpoint, log loss | pass | 0.0083821044461911 | 65 | Ordinary log. N=65, baseline 0.2749382716, candidate 0.2665561671. |
| Sphere midpoint, Brier loss | pass | 0.0012334888594867 | 65 | Sphere brier. N=65, baseline 0.07157899597, candidate 0.07034550711. |
| Sphere midpoint, log loss | pass | 0.0078778691643581 | 65 | Sphere log. N=65, baseline 0.274452757, candidate 0.2665748879. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=65, baseline 0.07166776815, candidate 0.07034230221. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=65, baseline 0.274452757, candidate 0.2665748879. Score 0.0078778691643581. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24527

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24525](#phase-24525) · [Earlier phase 21527](../../question_series/browse/sleep_overlap.md#phase-21527) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021948705607269 | 6 | Ordinary brier. N=68, baseline 0.08690643865, candidate 0.08910130921. |
| Ordinary midpoint, log loss | fail | -0.0044418295223938 | 6 | Ordinary log. N=68, baseline 0.3250776261, candidate 0.3295194556. |
| Sphere midpoint, Brier loss | fail | -0.0016771405428001 | 6 | Sphere brier. N=68, baseline 0.08682787078, candidate 0.08850501132. |
| Sphere midpoint, log loss | fail | -0.0029550767004364 | 6 | Sphere log. N=68, baseline 0.3247365088, candidate 0.3276915855. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=68, baseline 0.08690643865, candidate 0.08910130921. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=68, baseline 0.3247365088, candidate 0.3276915855. Score -0.0029550767004364. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24528

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21528](../../question_series/browse/sleep_enrichment.md#phase-21528) · [Earlier phase 21528](../../question_series/browse/sleep_enrichment.md#phase-21528) (mixed) · Follow [24529](#phase-24529) / [24530](#phase-24530)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.0028514047153597 | 8 | Evaluation. N=133, baseline 0.05818222704, candidate 0.06103363175. |
| Evaluation squared angular loss | fail | -0.031526872899314 | 8 | Evaluation angular loss. N=133, baseline 0.1803804614, candidate 0.2119073343. |
| Weakest evaluation block, Brier loss | fail | -0.0069303414528761 | 8 | Four block gains -0.004688937, 0.001642896, -0.006930341, -0.00555612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.05818222704, candidate 0.06103363175. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004688937, 0.001642896, -0.006930341, -0.00555612. Score -0.0069303414528761. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24529 and 24530. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 24529

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24528](#phase-24528) · [Earlier phase 21529](../../question_series/browse/sleep_compression.md#phase-21529) (incomplete) · Follow [24531](#phase-24531)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11538461538462 | 78 | Clue absent 0/110, present 9/78; direction +1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 4/64; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/65 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/110, present 9/78; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24531. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24530

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24528](#phase-24528) · [Earlier phase 21530](../../question_series/browse/sleep_sphere.md#phase-21530) (four_pass) · Follow [24532](#phase-24532)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12820512820513 | 8 | Clue absent 0/8, present 5/39; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 4/66; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/68 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/8, present 5/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24532. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24531

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24529](#phase-24529) · [Earlier phase 21531](../../question_series/browse/sleep_erasure.md#phase-21531) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021226082665341 | 21 | Ordinary brier. N=65, baseline 0.05821384169, candidate 0.06033644996. |
| Ordinary midpoint, log loss | fail | -0.010872048847354 | 21 | Ordinary log. N=65, baseline 0.2341979851, candidate 0.2450700339. |
| Sphere midpoint, Brier loss | fail | -0.0014757959287727 | 21 | Sphere brier. N=65, baseline 0.05806750035, candidate 0.05954329628. |
| Sphere midpoint, log loss | fail | -0.0081331881425336 | 21 | Sphere log. N=65, baseline 0.2331770934, candidate 0.2413102815. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=65, baseline 0.05821384169, candidate 0.06033644996. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=65, baseline 0.2331770934, candidate 0.2413102815. Score -0.0081331881425336. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24532

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24530](#phase-24530) · [Earlier phase 21532](../../question_series/browse/sleep_overlap.md#phase-21532) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 68 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 68 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 68 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 68 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 68 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 68 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24533

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21533](../../question_series/browse/sleep_enrichment.md#phase-21533) · [Earlier phase 21533](../../question_series/browse/sleep_enrichment.md#phase-21533) (mixed) · Follow [24534](#phase-24534) / [24535](#phase-24535)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.0023287596774384 | 7 | Evaluation. N=133, baseline 0.07759736031, candidate 0.07992611999. |
| Evaluation squared angular loss | fail | -0.02831691124986 | 7 | Evaluation angular loss. N=133, baseline 0.2278313353, candidate 0.2561482465. |
| Weakest evaluation block, Brier loss | fail | -0.010041461225444 | 7 | Four block gains -0.001034589, 0.001607733, -0.01004146, -0.001015022. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.07759736031, candidate 0.07992611999. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001034589, 0.001607733, -0.01004146, -0.001015022. Score -0.010041461225444. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24534 and 24535. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 24534

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24533](#phase-24533) · [Earlier phase 21534](../../question_series/browse/sleep_compression.md#phase-21534) (incomplete) · Follow [24536](#phase-24536)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.098579348579349 | 52 | Clue absent 107/111, present 45/52; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 1/1, present 66/72; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/73 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 107/111, present 45/52; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24536. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24535

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24533](#phase-24533) · [Earlier phase 21535](../../question_series/browse/sleep_sphere.md#phase-21535) (mixed) · Follow [24537](#phase-24537)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15384615384615 | 7 | Clue absent 7/7, present 55/65; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 2/2, present 53/58; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/60 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 7/7, present 55/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24537. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24536

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24534](#phase-24534) · [Earlier phase 21536](../../question_series/browse/sleep_erasure.md#phase-21536) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00017977259366167 | 52 | Ordinary brier. N=73, baseline 0.07588266326, candidate 0.07606243585. |
| Ordinary midpoint, log loss | fail | -0.0022909924233063 | 52 | Ordinary log. N=73, baseline 0.2865031524, candidate 0.2887941448. |
| Sphere midpoint, Brier loss | fail | -0.00029203392900005 | 52 | Sphere brier. N=73, baseline 0.07576691205, candidate 0.07605894598. |
| Sphere midpoint, log loss | fail | -0.0029094823212444 | 52 | Sphere log. N=73, baseline 0.2858781846, candidate 0.2887876669. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=73, baseline 0.07588266326, candidate 0.07606243585. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=73, baseline 0.2858781846, candidate 0.2887876669. Score -0.0029094823212444. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24537

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24535](#phase-24535) · [Earlier phase 21537](../../question_series/browse/sleep_overlap.md#phase-21537) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 60 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 60 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 60 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 60 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24538

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21538](../../question_series/browse/sleep_enrichment.md#phase-21538) · [Earlier phase 21538](../../question_series/browse/sleep_enrichment.md#phase-21538) (four_fail) · Follow [24539](#phase-24539) / [24540](#phase-24540)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.0054809202229704 | 7 | Evaluation. N=133, baseline 0.05627226297, candidate 0.06175318319. |
| Evaluation squared angular loss | fail | -0.045417729064745 | 7 | Evaluation angular loss. N=133, baseline 0.1681290463, candidate 0.2135467754. |
| Weakest evaluation block, Brier loss | fail | -0.011080562236009 | 7 | Four block gains 0.0009679962, -0.003148788, -0.01108056, -0.00874564. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.05627226297, candidate 0.06175318319. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0009679962, -0.003148788, -0.01108056, -0.00874564. Score -0.011080562236009. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24539 and 24540. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 24539

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24538](#phase-24538) · [Earlier phase 21539](../../question_series/browse/sleep_compression.md#phase-21539) (incomplete) · Follow [24541](#phase-24541)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13461538461538 | 52 | Clue absent 0/111, present 7/52; direction +1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 3/72; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/73 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/111, present 7/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24541. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24540

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24538](#phase-24538) · [Earlier phase 21540](../../question_series/browse/sleep_sphere.md#phase-21540) (mixed) · Follow [24542](#phase-24542)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10769230769231 | 7 | Clue absent 0/7, present 7/65; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 5/58; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/60 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/7, present 7/65; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24542. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24541

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24539](#phase-24539) · [Earlier phase 21541](../../question_series/browse/sleep_erasure.md#phase-21541) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0016654292251096 | 21 | Ordinary brier. N=73, baseline 0.04205442322, candidate 0.04371985245. |
| Ordinary midpoint, log loss | fail | -0.0078122355288123 | 21 | Ordinary log. N=73, baseline 0.1905951371, candidate 0.1984073727. |
| Sphere midpoint, Brier loss | fail | -0.0011643228518481 | 21 | Sphere brier. N=73, baseline 0.04147588665, candidate 0.04264020951. |
| Sphere midpoint, log loss | fail | -0.0059868348119516 | 21 | Sphere log. N=73, baseline 0.1870322519, candidate 0.1930190867. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=73, baseline 0.04205442322, candidate 0.04371985245. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=73, baseline 0.1870322519, candidate 0.1930190867. Score -0.0059868348119516. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24542

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24540](#phase-24540) · [Earlier phase 21542](../../question_series/browse/sleep_overlap.md#phase-21542) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 60 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 60 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 60 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 60 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 60 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24543

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21543](../../question_series/browse/sleep_enrichment.md#phase-21543) · [Earlier phase 21543](../../question_series/browse/sleep_enrichment.md#phase-21543) (four_pass) · Follow [24544](#phase-24544) / [24545](#phase-24545)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0046072094716922 | 12 | Cross-fitted calibration. N=235, baseline 0.08287155883, candidate 0.07826434936. |
| Evaluation Brier loss | fail | -0.0099367350949189 | 20 | Evaluation. N=133, baseline 0.07522752933, candidate 0.08516426443. |
| Evaluation squared angular loss | fail | -0.049895722916893 | 20 | Evaluation angular loss. N=133, baseline 0.2181740585, candidate 0.2680697814. |
| Weakest evaluation block, Brier loss | fail | -0.025801355023831 | 20 | Four block gains 0.006254283, -0.00495499, -0.02580136, -0.01311651. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08287155883, candidate 0.07826434936. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.006254283, -0.00495499, -0.02580136, -0.01311651. Score -0.025801355023831. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24544 and 24545. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24544

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24543](#phase-24543) · [Earlier phase 21544](../../question_series/browse/sleep_compression.md#phase-21544) (mixed) · Follow [24546](#phase-24546)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.07590206185567 | 80 | Clue absent 77/80, present 86/97; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 1/1, present 87/93; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/94 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 77/80, present 86/97; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24546. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24545

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24543](#phase-24543) · [Earlier phase 21545](../../question_series/browse/sleep_sphere.md#phase-21545) (four_fail) · Follow [24547](#phase-24547)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27368421052632 | 20 | Clue absent 37/38, present 14/20; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 2/2, present 32/37; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/39 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 37/38, present 14/20; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24547. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24546

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24544](#phase-24544) · [Earlier phase 21546](../../question_series/browse/sleep_erasure.md#phase-21546) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00020392477915681 | 80 | Ordinary brier. N=94, baseline 0.06095727517, candidate 0.06075335039. |
| Ordinary midpoint, log loss | pass | 0.0010929482241014 | 80 | Ordinary log. N=94, baseline 0.2449415315, candidate 0.2438485833. |
| Sphere midpoint, Brier loss | pass | 0.00018122109697696 | 80 | Sphere brier. N=94, baseline 0.06090576492, candidate 0.06072454382. |
| Sphere midpoint, log loss | pass | 0.00096594122210192 | 80 | Sphere log. N=94, baseline 0.2446472928, candidate 0.2436813516. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=94, baseline 0.06095727517, candidate 0.06075335039. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=94, baseline 0.2446472928, candidate 0.2436813516. Score 0.00096594122210192. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24547

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24545](#phase-24545) · [Earlier phase 21547](../../question_series/browse/sleep_overlap.md#phase-21547) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0070176448377182 | 8 | Ordinary brier. N=39, baseline 0.1177966661, candidate 0.124814311. |
| Ordinary midpoint, log loss | fail | -0.016961772487939 | 8 | Ordinary log. N=39, baseline 0.4016343981, candidate 0.4185961706. |
| Sphere midpoint, Brier loss | fail | -0.0059876526268849 | 8 | Sphere brier. N=39, baseline 0.1166449965, candidate 0.1226326491. |
| Sphere midpoint, log loss | fail | -0.015283306640141 | 8 | Sphere log. N=39, baseline 0.3980335978, candidate 0.4133169045. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=39, baseline 0.1177966661, candidate 0.124814311. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=39, baseline 0.3980335978, candidate 0.4133169045. Score -0.015283306640141. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24548

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21548](../../question_series/browse/sleep_enrichment.md#phase-21548) · [Earlier phase 21548](../../question_series/browse/sleep_enrichment.md#phase-21548) (four_fail) · Follow [24549](#phase-24549) / [24550](#phase-24550)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0030282772115999 | 12 | Cross-fitted calibration. N=235, baseline 0.05723904182, candidate 0.0542107646. |
| Evaluation Brier loss | fail | -0.0067921543280741 | 20 | Evaluation. N=133, baseline 0.0564394668, candidate 0.06323162113. |
| Evaluation squared angular loss | fail | -0.052254117229544 | 20 | Evaluation angular loss. N=133, baseline 0.1651083978, candidate 0.217362515. |
| Weakest evaluation block, Brier loss | fail | -0.014775352699389 | 20 | Four block gains 0.008338772, -0.004760209, -0.01442001, -0.01477535. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05723904182, candidate 0.0542107646. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.008338772, -0.004760209, -0.01442001, -0.01477535. Score -0.014775352699389. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24549 and 24550. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24549

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24548](#phase-24548) · [Earlier phase 21549](../../question_series/browse/sleep_compression.md#phase-21549) (mixed) · Follow [24551](#phase-24551)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10309278350515 | 80 | Clue absent 0/80, present 10/97; direction +1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 5/93; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/94 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/80, present 10/97; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24551. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24550

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24548](#phase-24548) · [Earlier phase 21550](../../question_series/browse/sleep_sphere.md#phase-21550) (mixed) · Follow [24552](#phase-24552)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2 | 20 | Clue absent 0/38, present 4/20; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 3/37; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/39 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/38, present 4/20; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24552. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24551

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24549](#phase-24549) · [Earlier phase 21551](../../question_series/browse/sleep_erasure.md#phase-21551) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0023170554843265 | 32 | Ordinary brier. N=94, baseline 0.05119251904, candidate 0.05350957452. |
| Ordinary midpoint, log loss | fail | -0.0132515492647 | 32 | Ordinary log. N=94, baseline 0.2138835803, candidate 0.2271351295. |
| Sphere midpoint, Brier loss | fail | -0.0018976562200461 | 32 | Sphere brier. N=94, baseline 0.05109682265, candidate 0.05299447887. |
| Sphere midpoint, log loss | fail | -0.011280871155465 | 32 | Sphere log. N=94, baseline 0.2132048884, candidate 0.2244857596. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=94, baseline 0.05119251904, candidate 0.05350957452. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=94, baseline 0.2132048884, candidate 0.2244857596. Score -0.011280871155465. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24552

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24550](#phase-24550) · [Earlier phase 21552](../../question_series/browse/sleep_overlap.md#phase-21552) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00012020039963985 | 8 | Ordinary brier. N=39, baseline 0.07469778473, candidate 0.07457758433. |
| Ordinary midpoint, log loss | pass | 0.0025556537250105 | 8 | Ordinary log. N=39, baseline 0.2875833415, candidate 0.2850276878. |
| Sphere midpoint, Brier loss | pass | 0.00023231935077545 | 8 | Sphere brier. N=39, baseline 0.0738296463, candidate 0.07359732695. |
| Sphere midpoint, log loss | pass | 0.0022090451726259 | 8 | Sphere log. N=39, baseline 0.2837836353, candidate 0.2815745901. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=39, baseline 0.07469778473, candidate 0.07457758433. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=39, baseline 0.2837836353, candidate 0.2815745901. Score 0.0022090451726259. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24553

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21553](../../question_series/browse/sleep_enrichment.md#phase-21553) · [Earlier phase 21553](../../question_series/browse/sleep_enrichment.md#phase-21553) (four_pass) · Follow [24554](#phase-24554) / [24555](#phase-24555)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0022264629759125 | 16 | Cross-fitted calibration. N=235, baseline 0.08247018735, candidate 0.08024372437. |
| Evaluation Brier loss | fail | -0.0029830299954035 | 23 | Evaluation. N=133, baseline 0.07550467121, candidate 0.07848770121. |
| Evaluation squared angular loss | fail | -0.0344050960563 | 23 | Evaluation angular loss. N=133, baseline 0.2149061117, candidate 0.2493112078. |
| Weakest evaluation block, Brier loss | fail | -0.0093941258800555 | 22 | Four block gains -0.003042417, 0.0006385738, -0.009394126, -0.001613563. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08247018735, candidate 0.08024372437. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003042417, 0.0006385738, -0.009394126, -0.001613563. Score -0.0093941258800555. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24554 and 24555. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24554

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24553](#phase-24553) · [Earlier phase 21554](../../question_series/browse/sleep_compression.md#phase-21554) (mixed) · Follow [24556](#phase-24556)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.096626180836707 | 78 | Clue absent 92/95, present 68/78; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 1/1, present 100/108; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/109 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 92/95, present 68/78; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24556. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24555

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24553](#phase-24553) · [Earlier phase 21555](../../question_series/browse/sleep_sphere.md#phase-21555) (four_fail) · Follow [24557](#phase-24557)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13600891861761 | 23 | Clue absent 22/23, present 32/39; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 2/2, present 19/22; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/24 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 22/23, present 32/39; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24557. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24556

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24554](#phase-24554) · [Earlier phase 21556](../../question_series/browse/sleep_erasure.md#phase-21556) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -7.4657967381556e-05 | 78 | Ordinary brier. N=109, baseline 0.06895064409, candidate 0.06902530206. |
| Ordinary midpoint, log loss | fail | -0.001212654168292 | 78 | Ordinary log. N=109, baseline 0.2678082301, candidate 0.2690208843. |
| Sphere midpoint, Brier loss | fail | -0.00013988718047193 | 78 | Sphere brier. N=109, baseline 0.06885035002, candidate 0.0689902372. |
| Sphere midpoint, log loss | fail | -0.0015870417773668 | 78 | Sphere log. N=109, baseline 0.2672644502, candidate 0.268851492. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=109, baseline 0.06895064409, candidate 0.06902530206. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=109, baseline 0.2672644502, candidate 0.268851492. Score -0.0015870417773668. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24557

Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24555](#phase-24555) · [Earlier phase 21557](../../question_series/browse/sleep_overlap.md#phase-21557) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.023596797810801 | 8 | Ordinary brier. N=24, baseline 0.1093324338, candidate 0.1329292316. |
| Ordinary midpoint, log loss | fail | -0.068150486726465 | 8 | Ordinary log. N=24, baseline 0.3759626578, candidate 0.4441131445. |
| Sphere midpoint, Brier loss | fail | -0.020450116906056 | 8 | Sphere brier. N=24, baseline 0.1092435348, candidate 0.1296936517. |
| Sphere midpoint, log loss | fail | -0.061136305609697 | 8 | Sphere log. N=24, baseline 0.3755338792, candidate 0.4366701848. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=24, baseline 0.1093324338, candidate 0.1329292316. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=24, baseline 0.3755338792, candidate 0.4366701848. Score -0.061136305609697. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24558

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21558](../../question_series/browse/sleep_enrichment.md#phase-21558) · [Earlier phase 21558](../../question_series/browse/sleep_enrichment.md#phase-21558) (four_fail) · Follow [24559](#phase-24559) / [24560](#phase-24560)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0030788246927635 | 16 | Cross-fitted calibration. N=235, baseline 0.05675604957, candidate 0.05367722488. |
| Evaluation Brier loss | fail | -0.0038572919549132 | 23 | Evaluation. N=133, baseline 0.05592518913, candidate 0.05978248108. |
| Evaluation squared angular loss | fail | -0.04460700832346 | 23 | Evaluation angular loss. N=133, baseline 0.1611250907, candidate 0.2057320991. |
| Weakest evaluation block, Brier loss | fail | -0.0076947055472103 | 22 | Four block gains -0.0009033732, -0.002263469, -0.007694706, -0.004618345. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05675604957, candidate 0.05367722488. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0009033732, -0.002263469, -0.007694706, -0.004618345. Score -0.0076947055472103. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24559 and 24560. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24559

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24558](#phase-24558) · [Earlier phase 21559](../../question_series/browse/sleep_compression.md#phase-21559) (mixed) · Follow [24561](#phase-24561)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11538461538462 | 78 | Clue absent 0/95, present 9/78; direction +1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 5/108; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/109 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/95, present 9/78; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24561. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24560

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24558](#phase-24558) · [Earlier phase 21560](../../question_series/browse/sleep_sphere.md#phase-21560) (mixed) · Follow [24562](#phase-24562)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12820512820513 | 23 | Clue absent 0/23, present 5/39; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 3/22; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/24 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/23, present 5/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24562. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24561

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24559](#phase-24559) · [Earlier phase 21561](../../question_series/browse/sleep_erasure.md#phase-21561) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013948717094382 | 39 | Ordinary brier. N=109, baseline 0.04543216645, candidate 0.04682703816. |
| Ordinary midpoint, log loss | fail | -0.0077334725699165 | 39 | Ordinary log. N=109, baseline 0.1985156774, candidate 0.20624915. |
| Sphere midpoint, Brier loss | fail | -0.0011126749571576 | 39 | Sphere brier. N=109, baseline 0.04520076412, candidate 0.04631343907. |
| Sphere midpoint, log loss | fail | -0.0064870247071761 | 39 | Sphere log. N=109, baseline 0.1970033377, candidate 0.2034903624. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=109, baseline 0.04543216645, candidate 0.04682703816. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=109, baseline 0.1970033377, candidate 0.2034903624. Score -0.0064870247071761. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24562

Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24560](#phase-24560) · [Earlier phase 21562](../../question_series/browse/sleep_overlap.md#phase-21562) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.007695411990795 | 8 | Ordinary brier. N=24, baseline 0.1087245193, candidate 0.1164199313. |
| Ordinary midpoint, log loss | fail | -0.032853007941205 | 8 | Ordinary log. N=24, baseline 0.3722368979, candidate 0.4050899058. |
| Sphere midpoint, Brier loss | fail | -0.006335282105119 | 8 | Sphere brier. N=24, baseline 0.1087341011, candidate 0.1150693832. |
| Sphere midpoint, log loss | fail | -0.028645604388052 | 8 | Sphere log. N=24, baseline 0.3720427673, candidate 0.4006883717. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=24, baseline 0.1087245193, candidate 0.1164199313. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=24, baseline 0.3720427673, candidate 0.4006883717. Score -0.028645604388052. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24563

Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21563](../../question_series/browse/sleep_enrichment.md#phase-21563) · [Earlier phase 21563](../../question_series/browse/sleep_enrichment.md#phase-21563) (mixed) · Follow [24564](#phase-24564) / [24565](#phase-24565)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0017794195765272 | 11 | Cross-fitted calibration. N=235, baseline 0.08278849366, candidate 0.08100907408. |
| Evaluation Brier loss | fail | -0.0067685021167347 | 19 | Evaluation. N=133, baseline 0.07612514202, candidate 0.08289364414. |
| Evaluation squared angular loss | fail | -0.041103541361051 | 19 | Evaluation angular loss. N=133, baseline 0.2209803274, candidate 0.2620838688. |
| Weakest evaluation block, Brier loss | fail | -0.010232037283978 | 19 | Four block gains -0.006828553, -0.00473847, -0.01023204, -0.006181087. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08278849366, candidate 0.08100907408. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.006828553, -0.00473847, -0.01023204, -0.006181087. Score -0.010232037283978. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24564 and 24565. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24564

Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24563](#phase-24563) · [Earlier phase 21564](../../question_series/browse/sleep_compression.md#phase-21564) (four_pass) · Follow [24566](#phase-24566)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.083307299802145 | 97 | Clue absent 95/99, present 85/97; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 2/2, present 93/101; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/103 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 95/99, present 85/97; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24566. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24565

Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24563](#phase-24563) · [Earlier phase 21565](../../question_series/browse/sleep_sphere.md#phase-21565) (mixed) · Follow [24567](#phase-24567)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25 | 19 | Clue absent 19/19, present 15/20; direction -1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 1/1, present 26/29; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/30 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 19/19, present 15/20; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24567. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24566

Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24564](#phase-24564) · [Earlier phase 21566](../../question_series/browse/sleep_erasure.md#phase-21566) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.9687692963608e-06 | 97 | Ordinary brier. N=103, baseline 0.07228410624, candidate 0.07229307501. |
| Ordinary midpoint, log loss | fail | -0.0004992317253642 | 97 | Ordinary log. N=103, baseline 0.2766833183, candidate 0.2771825501. |
| Sphere midpoint, Brier loss | fail | -5.20674360691e-05 | 97 | Sphere brier. N=103, baseline 0.07222913068, candidate 0.07228119811. |
| Sphere midpoint, log loss | fail | -0.0007397181785484 | 97 | Sphere log. N=103, baseline 0.2763806067, candidate 0.2771203249. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=103, baseline 0.07228410624, candidate 0.07229307501. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=103, baseline 0.2763806067, candidate 0.2771203249. Score -0.0007397181785484. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24567

Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24565](#phase-24565) · [Earlier phase 21567](../../question_series/browse/sleep_overlap.md#phase-21567) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.010307129652187 | 8 | Ordinary brier. N=30, baseline 0.09883124882, candidate 0.1091383785. |
| Ordinary midpoint, log loss | fail | -0.023060959519047 | 8 | Ordinary log. N=30, baseline 0.3569861363, candidate 0.3800470959. |
| Sphere midpoint, Brier loss | fail | -0.0085922797575038 | 8 | Sphere brier. N=30, baseline 0.09809284872, candidate 0.1066851285. |
| Sphere midpoint, log loss | fail | -0.020365510955942 | 8 | Sphere log. N=30, baseline 0.354449553, candidate 0.3748150639. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=30, baseline 0.09883124882, candidate 0.1091383785. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=30, baseline 0.354449553, candidate 0.3748150639. Score -0.020365510955942. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24568

Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21568](../../question_series/browse/sleep_enrichment.md#phase-21568) · [Earlier phase 21568](../../question_series/browse/sleep_enrichment.md#phase-21568) (four_fail) · Follow [24569](#phase-24569) / [24570](#phase-24570)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0026267270347255 | 11 | Cross-fitted calibration. N=235, baseline 0.05727514215, candidate 0.05464841512. |
| Evaluation Brier loss | fail | -0.0041476398974827 | 19 | Evaluation. N=133, baseline 0.056179893, candidate 0.0603275329. |
| Evaluation squared angular loss | fail | -0.044209579978668 | 19 | Evaluation angular loss. N=133, baseline 0.1647718845, candidate 0.2089814645. |
| Weakest evaluation block, Brier loss | fail | -0.0077905674994512 | 19 | Four block gains -0.0009097088, -0.002495218, -0.007790567, -0.00564595. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05727514215, candidate 0.05464841512. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0009097088, -0.002495218, -0.007790567, -0.00564595. Score -0.0077905674994512. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24569 and 24570. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24569

Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24568](#phase-24568) · [Earlier phase 21569](../../question_series/browse/sleep_compression.md#phase-21569) (mixed) · Follow [24571](#phase-24571)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11340206185567 | 97 | Clue absent 0/99, present 11/97; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 0/2, present 5/101; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/103 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/99, present 11/97; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24571. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24570

Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24568](#phase-24568) · [Earlier phase 21570](../../question_series/browse/sleep_sphere.md#phase-21570) (mixed) · Follow [24572](#phase-24572)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15 | 19 | Clue absent 0/19, present 3/20; direction +1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 3/29; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/30 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/19, present 3/20; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24572. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24571

Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24569](#phase-24569) · [Earlier phase 21571](../../question_series/browse/sleep_erasure.md#phase-21571) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0002023817648921 | 45 | Ordinary brier. N=103, baseline 0.04760267518, candidate 0.04780505695. |
| Ordinary midpoint, log loss | fail | -0.0012699338035358 | 45 | Ordinary log. N=103, baseline 0.2043965913, candidate 0.2056665251. |
| Sphere midpoint, Brier loss | fail | -0.00016970002170892 | 45 | Sphere brier. N=103, baseline 0.047426415, candidate 0.04759611502. |
| Sphere midpoint, log loss | fail | -0.0011230800990878 | 45 | Sphere log. N=103, baseline 0.2031906364, candidate 0.2043137165. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=103, baseline 0.04760267518, candidate 0.04780505695. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=103, baseline 0.2031906364, candidate 0.2043137165. Score -0.0011230800990878. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24572

Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24570](#phase-24570) · [Earlier phase 21572](../../question_series/browse/sleep_overlap.md#phase-21572) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0052213698432133 | 8 | Ordinary brier. N=30, baseline 0.09030063657, candidate 0.09552200642. |
| Ordinary midpoint, log loss | fail | -0.022618751544208 | 8 | Ordinary log. N=30, baseline 0.3260141827, candidate 0.3486329342. |
| Sphere midpoint, Brier loss | fail | -0.0043741018856282 | 8 | Sphere brier. N=30, baseline 0.09016769053, candidate 0.09454179242. |
| Sphere midpoint, log loss | fail | -0.020611017063084 | 8 | Sphere log. N=30, baseline 0.3253250234, candidate 0.3459360405. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=30, baseline 0.09030063657, candidate 0.09552200642. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=30, baseline 0.3253250234, candidate 0.3459360405. Score -0.020611017063084. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
