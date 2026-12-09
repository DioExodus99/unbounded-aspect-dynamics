# Reports after awakening · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24423

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21423](../../question_series/browse/sleep_enrichment.md#phase-21423) · [Earlier phase 21423](../../question_series/browse/sleep_enrichment.md#phase-21423) (incomplete) · Follow [24424](#phase-24424) / [24425](#phase-24425)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00050682941329484 | 5 | Cross-fitted calibration. N=235, baseline 0.08290149708, candidate 0.08239466766. |
| Evaluation Brier loss | fail | -0.0040187986079946 | 82 | Evaluation. N=133, baseline 0.0760666331, candidate 0.08008543171. |
| Evaluation squared angular loss | fail | -0.035020659063448 | 82 | Evaluation angular loss. N=133, baseline 0.221998226, candidate 0.257018885. |
| Weakest evaluation block, Brier loss | fail | -0.010417855743416 | 22 | Four block gains -0.003620868, -0.0006030477, -0.01041786, -0.002620527. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08290149708, candidate 0.08239466766. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003620868, -0.0006030477, -0.01041786, -0.002620527. Score -0.010417855743416. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24424 and 24425. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24424

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24423](#phase-24423) · [Earlier phase 21424](../../question_series/browse/sleep_compression.md#phase-21424) (incomplete) · Follow [24426](#phase-24426)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.055555555555556 | 9 | Clue absent 34/36, present 8/9; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/0 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 34/36, present 8/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24426. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24425

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24423](#phase-24423) · [Earlier phase 21425](../../question_series/browse/sleep_sphere.md#phase-21425) (incomplete) · Follow [24427](#phase-24427)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12375790424571 | 82 | Clue absent 80/82, present 92/108; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 119/130; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/133 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 80/82, present 92/108; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24427. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24426

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24424](#phase-24424) · [Earlier phase 21426](../../question_series/browse/sleep_erasure.md#phase-21426) (mixed)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 0 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 0 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24427

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24425](#phase-24425) · [Earlier phase 21427](../../question_series/browse/sleep_overlap.md#phase-21427) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00012471473697366 | 23 | Ordinary brier. N=133, baseline 0.07732463659, candidate 0.07744935133. |
| Ordinary midpoint, log loss | fail | -0.00055521943612846 | 23 | Ordinary log. N=133, baseline 0.2926229125, candidate 0.293178132. |
| Sphere midpoint, Brier loss | fail | -0.00010836954609156 | 23 | Sphere brier. N=133, baseline 0.07721340071, candidate 0.07732177026. |
| Sphere midpoint, log loss | fail | -0.00047242632613559 | 23 | Sphere log. N=133, baseline 0.2920589991, candidate 0.2925314254. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=133, baseline 0.07732463659, candidate 0.07744935133. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=133, baseline 0.2920589991, candidate 0.2925314254. Score -0.00047242632613559. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24428

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21428](../../question_series/browse/sleep_enrichment.md#phase-21428) · [Earlier phase 21428](../../question_series/browse/sleep_enrichment.md#phase-21428) (incomplete) · Follow [24429](#phase-24429) / [24430](#phase-24430)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0020286089297222 | 5 | Cross-fitted calibration. N=235, baseline 0.05701929854, candidate 0.05499068961. |
| Evaluation Brier loss | fail | -0.0036019771289031 | 82 | Evaluation. N=133, baseline 0.05664319443, candidate 0.06024517156. |
| Evaluation squared angular loss | fail | -0.03703251246684 | 82 | Evaluation angular loss. N=133, baseline 0.1699765842, candidate 0.2070090967. |
| Weakest evaluation block, Brier loss | fail | -0.0073054333650702 | 22 | Four block gains -0.0006761243, -0.001899657, -0.007305433, -0.00481439. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05701929854, candidate 0.05499068961. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0006761243, -0.001899657, -0.007305433, -0.00481439. Score -0.0073054333650702. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24429 and 24430. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24429

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24428](#phase-24428) · [Earlier phase 21429](../../question_series/browse/sleep_compression.md#phase-21429) (incomplete) · Follow [24431](#phase-24431)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11111111111111 | 9 | Clue absent 0/36, present 1/9; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/0 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/36, present 1/9; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24431. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24430

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24428](#phase-24428) · [Earlier phase 21430](../../question_series/browse/sleep_sphere.md#phase-21430) (incomplete) · Follow [24432](#phase-24432)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12037037037037 | 82 | Clue absent 0/82, present 13/108; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 8/130; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/133 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/82, present 13/108; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24432. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24431

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24429](#phase-24429) · [Earlier phase 21431](../../question_series/browse/sleep_erasure.md#phase-21431) (mixed)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 0 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 0 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24432

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24430](#phase-24430) · [Earlier phase 21432](../../question_series/browse/sleep_overlap.md#phase-21432) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010243150108476 | 23 | Ordinary brier. N=133, baseline 0.0577297216, candidate 0.05875403661. |
| Ordinary midpoint, log loss | fail | -0.0054921552169491 | 23 | Ordinary log. N=133, baseline 0.2349154305, candidate 0.2404075857. |
| Sphere midpoint, Brier loss | fail | -0.00087097907174372 | 23 | Sphere brier. N=133, baseline 0.05760353111, candidate 0.05847451019. |
| Sphere midpoint, log loss | fail | -0.0048514998312273 | 23 | Sphere log. N=133, baseline 0.2340665565, candidate 0.2389180563. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=133, baseline 0.0577297216, candidate 0.05875403661. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=133, baseline 0.2340665565, candidate 0.2389180563. Score -0.0048514998312273. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24433

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21433](../../question_series/browse/sleep_enrichment.md#phase-21433) · [Earlier phase 21433](../../question_series/browse/sleep_enrichment.md#phase-21433) (incomplete) · Follow [24434](#phase-24434) / [24435](#phase-24435)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0022462689210435 | 5 | Cross-fitted calibration. N=235, baseline 0.08305896166, candidate 0.08081269274. |
| Evaluation Brier loss | fail | -0.0034143652255827 | 9 | Evaluation. N=133, baseline 0.07667784669, candidate 0.08009221192. |
| Evaluation squared angular loss | fail | -0.030493206764263 | 9 | Evaluation angular loss. N=133, baseline 0.2264030811, candidate 0.2568962879. |
| Weakest evaluation block, Brier loss | fail | -0.0096393174758556 | 9 | Four block gains -0.003525618, 0.0002971274, -0.009639317, -0.002509807. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08305896166, candidate 0.08081269274. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003525618, 0.0002971274, -0.009639317, -0.002509807. Score -0.0096393174758556. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24434 and 24435. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24434

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24433](#phase-24433) · [Earlier phase 21434](../../question_series/browse/sleep_compression.md#phase-21434) (incomplete) · Follow [24436](#phase-24436)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.057539682539683 | 9 | Clue absent 53/56, present 8/9; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 1/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 53/56, present 8/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24436. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24435

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24433](#phase-24433) · [Earlier phase 21435](../../question_series/browse/sleep_sphere.md#phase-21435) (incomplete) · Follow [24437](#phase-24437)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13201911589008 | 62 | Clue absent 61/62, present 92/108; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 118/128; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/131 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 61/62, present 92/108; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24437. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24436

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24434](#phase-24434) · [Earlier phase 21436](../../question_series/browse/sleep_erasure.md#phase-21436) (four_fail)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24437

Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24435](#phase-24435) · [Earlier phase 21437](../../question_series/browse/sleep_overlap.md#phase-21437) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00057964131598602 | 31 | Ordinary brier. N=131, baseline 0.07278373136, candidate 0.07220409004. |
| Ordinary midpoint, log loss | pass | 0.0026720664049256 | 31 | Ordinary log. N=131, baseline 0.2812964864, candidate 0.27862442. |
| Sphere midpoint, Brier loss | pass | 0.00055147882809466 | 31 | Sphere brier. N=131, baseline 0.07266958734, candidate 0.07211810851. |
| Sphere midpoint, log loss | pass | 0.0024836808392262 | 31 | Sphere log. N=131, baseline 0.2807024958, candidate 0.2782188149. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.07278373136, candidate 0.07220409004. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=131, baseline 0.2807024958, candidate 0.2782188149. Score 0.0024836808392262. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24438

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21438](../../question_series/browse/sleep_enrichment.md#phase-21438) · [Earlier phase 21438](../../question_series/browse/sleep_enrichment.md#phase-21438) (incomplete) · Follow [24439](#phase-24439) / [24440](#phase-24440)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0021337264533458 | 5 | Cross-fitted calibration. N=235, baseline 0.05625163044, candidate 0.05411790398. |
| Evaluation Brier loss | fail | -0.0023151710502006 | 9 | Evaluation. N=133, baseline 0.05764509285, candidate 0.0599602639. |
| Evaluation squared angular loss | fail | -0.028597164122927 | 9 | Evaluation angular loss. N=133, baseline 0.1779895831, candidate 0.2065867472. |
| Weakest evaluation block, Brier loss | fail | -0.006540882748781 | 9 | Four block gains -0.0009422322, 0.0006853041, -0.006540883, -0.004330189. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05625163044, candidate 0.05411790398. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0009422322, 0.0006853041, -0.006540883, -0.004330189. Score -0.006540882748781. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24439 and 24440. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24439

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24438](#phase-24438) · [Earlier phase 21439](../../question_series/browse/sleep_compression.md#phase-21439) (incomplete) · Follow [24441](#phase-24441)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11111111111111 | 9 | Clue absent 0/56, present 1/9; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 1/2; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/56, present 1/9; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24441. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24440

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24438](#phase-24438) · [Earlier phase 21440](../../question_series/browse/sleep_sphere.md#phase-21440) (incomplete) · Follow [24442](#phase-24442)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12037037037037 | 62 | Clue absent 0/62, present 13/108; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 7/128; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/131 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/62, present 13/108; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24442. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24441

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24439](#phase-24439) · [Earlier phase 21441](../../question_series/browse/sleep_erasure.md#phase-21441) (mixed)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24442

Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24440](#phase-24440) · [Earlier phase 21442](../../question_series/browse/sleep_overlap.md#phase-21442) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00019140613288248 | 24 | Ordinary brier. N=131, baseline 0.05268821336, candidate 0.0528796195. |
| Ordinary midpoint, log loss | fail | -0.0010970696256131 | 24 | Ordinary log. N=131, baseline 0.2220689073, candidate 0.2231659769. |
| Sphere midpoint, Brier loss | fail | -0.00017479135327054 | 24 | Sphere brier. N=131, baseline 0.0525714965, candidate 0.05274628785. |
| Sphere midpoint, log loss | fail | -0.0010740330253032 | 24 | Sphere log. N=131, baseline 0.2213012171, candidate 0.2223752501. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.05268821336, candidate 0.0528796195. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=131, baseline 0.2213012171, candidate 0.2223752501. Score -0.0010740330253032. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24443

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21443](../../question_series/browse/sleep_enrichment.md#phase-21443) · [Earlier phase 21443](../../question_series/browse/sleep_enrichment.md#phase-21443) (four_pass) · Follow [24444](#phase-24444) / [24445](#phase-24445)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0028137622995853 | 15 | Cross-fitted calibration. N=235, baseline 0.08335486787, candidate 0.08054110557. |
| Evaluation Brier loss | fail | -0.0044422998632359 | 33 | Evaluation. N=133, baseline 0.07615139968, candidate 0.08059369954. |
| Evaluation squared angular loss | fail | -0.038067134215026 | 33 | Evaluation angular loss. N=133, baseline 0.2199239562, candidate 0.2579910904. |
| Weakest evaluation block, Brier loss | fail | -0.010785002328562 | 22 | Four block gains -0.003978069, -0.001271222, -0.010785, -0.002599421. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08335486787, candidate 0.08054110557. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003978069, -0.001271222, -0.010785, -0.002599421. Score -0.010785002328562. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24444 and 24445. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24444

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24443](#phase-24443) · [Earlier phase 21444](../../question_series/browse/sleep_compression.md#phase-21444) (mixed) · Follow [24446](#phase-24446)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15151515151515 | 23 | Clue absent 23/23, present 28/33; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 30/30; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/30 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 23/23, present 28/33; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24446. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24445

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24443](#phase-24443) · [Earlier phase 21445](../../question_series/browse/sleep_sphere.md#phase-21445) (mixed) · Follow [24447](#phase-24447)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10075187969925 | 84 | Clue absent 91/95, present 72/84; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 89/100; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/103 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 91/95, present 72/84; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24447. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24446

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24444](#phase-24444) · [Earlier phase 21446](../../question_series/browse/sleep_erasure.md#phase-21446) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0020827200019481 | 30 | Ordinary brier. N=30, baseline 0.01667403186, candidate 0.01875675186. |
| Ordinary midpoint, log loss | fail | -0.0090285507494527 | 30 | Ordinary log. N=30, baseline 0.1382602325, candidate 0.1472887833. |
| Sphere midpoint, Brier loss | fail | -0.0018411789146668 | 30 | Sphere brier. N=30, baseline 0.01621486587, candidate 0.01805604479. |
| Sphere midpoint, log loss | fail | -0.0080944111867224 | 30 | Sphere log. N=30, baseline 0.1362065172, candidate 0.1443009284. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=30, baseline 0.01667403186, candidate 0.01875675186. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=30, baseline 0.1362065172, candidate 0.1443009284. Score -0.0080944111867224. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24447

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24445](#phase-24445) · [Earlier phase 21447](../../question_series/browse/sleep_overlap.md#phase-21447) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.5006925194108e-05 | 34 | Ordinary brier. N=103, baseline 0.09527341208, candidate 0.09533841901. |
| Ordinary midpoint, log loss | fail | -0.00030776749331773 | 34 | Ordinary log. N=103, baseline 0.3389279047, candidate 0.3392356722. |
| Sphere midpoint, Brier loss | fail | -5.2928009592612e-05 | 34 | Sphere brier. N=103, baseline 0.09524281713, candidate 0.09529574514. |
| Sphere midpoint, log loss | fail | -0.00025298549059238 | 34 | Sphere log. N=103, baseline 0.3387605694, candidate 0.3390135549. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=103, baseline 0.09527341208, candidate 0.09533841901. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=103, baseline 0.3387605694, candidate 0.3390135549. Score -0.00025298549059238. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24448

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21448](../../question_series/browse/sleep_enrichment.md#phase-21448) · [Earlier phase 21448](../../question_series/browse/sleep_enrichment.md#phase-21448) (mixed) · Follow [24449](#phase-24449) / [24450](#phase-24450)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0022711438788111 | 15 | Cross-fitted calibration. N=235, baseline 0.05720211812, candidate 0.05493097424. |
| Evaluation Brier loss | fail | -0.0035409623534758 | 33 | Evaluation. N=133, baseline 0.05717393524, candidate 0.0607148976. |
| Evaluation squared angular loss | fail | -0.042219083074498 | 33 | Evaluation angular loss. N=133, baseline 0.1666985491, candidate 0.2089176321. |
| Weakest evaluation block, Brier loss | fail | -0.0080168228499373 | 22 | Four block gains 0.0001271228, -0.001464379, -0.008016823, -0.005185429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05720211812, candidate 0.05493097424. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0001271228, -0.001464379, -0.008016823, -0.005185429. Score -0.0080168228499373. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24449 and 24450. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24449

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24448](#phase-24448) · [Earlier phase 21449](../../question_series/browse/sleep_compression.md#phase-21449) (four_pass) · Follow [24451](#phase-24451)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12121212121212 | 23 | Clue absent 0/23, present 4/33; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/30; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/30 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/23, present 4/33; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24451. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24450

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24448](#phase-24448) · [Earlier phase 21450](../../question_series/browse/sleep_sphere.md#phase-21450) (mixed) · Follow [24452](#phase-24452)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11904761904762 | 84 | Clue absent 0/95, present 10/84; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 8/100; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/103 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/95, present 10/84; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24452. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24451

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24449](#phase-24449) · [Earlier phase 21451](../../question_series/browse/sleep_erasure.md#phase-21451) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013942175219653 | 30 | Ordinary brier. N=30, baseline 0.01116195521, candidate 0.01255617273. |
| Ordinary midpoint, log loss | fail | -0.007186464958552 | 30 | Ordinary log. N=30, baseline 0.1116582546, candidate 0.1188447196. |
| Sphere midpoint, Brier loss | fail | -0.0012256401737034 | 30 | Sphere brier. N=30, baseline 0.01084397538, candidate 0.01206961555. |
| Sphere midpoint, log loss | fail | -0.006413661133399 | 30 | Sphere log. N=30, baseline 0.1099648886, candidate 0.1163785497. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=30, baseline 0.01116195521, candidate 0.01255617273. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=30, baseline 0.1099648886, candidate 0.1163785497. Score -0.006413661133399. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24452

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24450](#phase-24450) · [Earlier phase 21452](../../question_series/browse/sleep_overlap.md#phase-21452) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010256399333869 | 34 | Ordinary brier. N=103, baseline 0.07160172474, candidate 0.07262736467. |
| Ordinary midpoint, log loss | fail | -0.0059702715348409 | 34 | Ordinary log. N=103, baseline 0.2723189567, candidate 0.2782892283. |
| Sphere midpoint, Brier loss | fail | -0.00083345865830159 | 34 | Sphere brier. N=103, baseline 0.07153950903, candidate 0.07237296769. |
| Sphere midpoint, log loss | fail | -0.0050991750282387 | 34 | Sphere log. N=103, baseline 0.2717987754, candidate 0.2768979505. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=103, baseline 0.07160172474, candidate 0.07262736467. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=103, baseline 0.2717987754, candidate 0.2768979505. Score -0.0050991750282387. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24453

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21453](../../question_series/browse/sleep_enrichment.md#phase-21453) · [Earlier phase 21453](../../question_series/browse/sleep_enrichment.md#phase-21453) (four_pass) · Follow [24454](#phase-24454) / [24455](#phase-24455)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0029466483521521 | 17 | Cross-fitted calibration. N=235, baseline 0.08381316185, candidate 0.0808665135. |
| Evaluation Brier loss | fail | -0.0039214274425987 | 26 | Evaluation. N=133, baseline 0.07551837973, candidate 0.07943980717. |
| Evaluation squared angular loss | fail | -0.037336136293209 | 26 | Evaluation angular loss. N=133, baseline 0.2186245783, candidate 0.2559607146. |
| Weakest evaluation block, Brier loss | fail | -0.010540882043283 | 22 | Four block gains -0.003947664, -4.16653e-05, -0.01054088, -0.002887293. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08381316185, candidate 0.0808665135. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003947664, -4.16653e-05, -0.01054088, -0.002887293. Score -0.010540882043283. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24454 and 24455. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24454

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24453](#phase-24453) · [Earlier phase 21454](../../question_series/browse/sleep_compression.md#phase-21454) (mixed) · Follow [24456](#phase-24456)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.080901856763926 | 26 | Clue absent 28/29, present 23/26; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 25/25; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/25 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 28/29, present 23/26; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24456. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24455

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24453](#phase-24453) · [Earlier phase 21455](../../question_series/browse/sleep_sphere.md#phase-21455) (mixed) · Follow [24457](#phase-24457)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12013828867761 | 89 | Clue absent 86/89, present 77/91; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 94/105; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/108 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 86/89, present 77/91; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24457. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24456

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24454](#phase-24454) · [Earlier phase 21456](../../question_series/browse/sleep_erasure.md#phase-21456) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00052968573712874 | 25 | Ordinary brier. N=25, baseline 0.01102361115, candidate 0.01155329689. |
| Ordinary midpoint, log loss | fail | -0.0027892036126952 | 25 | Ordinary log. N=25, baseline 0.1109241711, candidate 0.1137133747. |
| Sphere midpoint, Brier loss | fail | -0.0004727982571297 | 25 | Sphere brier. N=25, baseline 0.01075312959, candidate 0.01122592784. |
| Sphere midpoint, log loss | fail | -0.0025192640699176 | 25 | Sphere log. N=25, baseline 0.1094770859, candidate 0.1119963499. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=25, baseline 0.01102361115, candidate 0.01155329689. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=25, baseline 0.1094770859, candidate 0.1119963499. Score -0.0025192640699176. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24457

Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24455](#phase-24455) · [Earlier phase 21457](../../question_series/browse/sleep_overlap.md#phase-21457) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.2989890966706e-05 | 30 | Ordinary brier. N=108, baseline 0.09179646727, candidate 0.09174347738. |
| Ordinary midpoint, log loss | pass | 0.00045386355688648 | 30 | Ordinary log. N=108, baseline 0.3303702606, candidate 0.329916397. |
| Sphere midpoint, Brier loss | pass | 0.00012007229563502 | 30 | Sphere brier. N=108, baseline 0.09171881118, candidate 0.09159873889. |
| Sphere midpoint, log loss | pass | 0.00070456059488427 | 30 | Sphere log. N=108, baseline 0.3299791926, candidate 0.329274632. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=108, baseline 0.09179646727, candidate 0.09174347738. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=108, baseline 0.3299791926, candidate 0.329274632. Score 0.00070456059488427. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24458

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21458](../../question_series/browse/sleep_enrichment.md#phase-21458) · [Earlier phase 21458](../../question_series/browse/sleep_enrichment.md#phase-21458) (four_fail) · Follow [24459](#phase-24459) / [24460](#phase-24460)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.002953924506802 | 17 | Cross-fitted calibration. N=235, baseline 0.05710108486, candidate 0.05414716036. |
| Evaluation Brier loss | fail | -0.0040883928372816 | 26 | Evaluation. N=133, baseline 0.05651922832, candidate 0.06060762116. |
| Evaluation squared angular loss | fail | -0.043857467478155 | 26 | Evaluation angular loss. N=133, baseline 0.1649895557, candidate 0.2088470231. |
| Weakest evaluation block, Brier loss | fail | -0.0084500694401564 | 22 | Four block gains -0.0005319358, -0.002171567, -0.008450069, -0.005410756. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05710108486, candidate 0.05414716036. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005319358, -0.002171567, -0.008450069, -0.005410756. Score -0.0084500694401564. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24459 and 24460. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24459

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24458](#phase-24458) · [Earlier phase 21459](../../question_series/browse/sleep_compression.md#phase-21459) (mixed) · Follow [24461](#phase-24461)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11538461538462 | 26 | Clue absent 0/29, present 3/26; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/25; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/25 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/29, present 3/26; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24461. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24460

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24458](#phase-24458) · [Earlier phase 21460](../../question_series/browse/sleep_sphere.md#phase-21460) (four_fail) · Follow [24462](#phase-24462)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12087912087912 | 89 | Clue absent 0/89, present 11/91; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 8/105; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/108 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/89, present 11/91; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24462. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24461

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24459](#phase-24459) · [Earlier phase 21461](../../question_series/browse/sleep_erasure.md#phase-21461) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0039008916323731 | 20 | Ordinary brier. N=25, baseline 0.009228448645, candidate 0.01312934028. |
| Ordinary midpoint, log loss | fail | -0.02069931601315 | 20 | Ordinary log. N=25, baseline 0.100997619, candidate 0.121696935. |
| Sphere midpoint, Brier loss | fail | -0.0031863943798611 | 20 | Sphere brier. N=25, baseline 0.008714080573, candidate 0.01190047495. |
| Sphere midpoint, log loss | fail | -0.017513126410521 | 20 | Sphere log. N=25, baseline 0.09799795242, candidate 0.1155110788. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=25, baseline 0.009228448645, candidate 0.01312934028. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=25, baseline 0.09799795242, candidate 0.1155110788. Score -0.017513126410521. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24462

Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24460](#phase-24460) · [Earlier phase 21462](../../question_series/browse/sleep_overlap.md#phase-21462) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.930862297186e-05 | 30 | Ordinary brier. N=108, baseline 0.06878120293, candidate 0.06881051156. |
| Ordinary midpoint, log loss | fail | -0.00018554527332104 | 30 | Ordinary log. N=108, baseline 0.2648381791, candidate 0.2650237244. |
| Sphere midpoint, Brier loss | fail | -5.0428572520439e-06 | 30 | Sphere brier. N=108, baseline 0.06869198788, candidate 0.06869703073. |
| Sphere midpoint, log loss | fail | -0.00010549852981834 | 30 | Sphere log. N=108, baseline 0.2641678556, candidate 0.2642733541. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=108, baseline 0.06878120293, candidate 0.06881051156. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=108, baseline 0.2641678556, candidate 0.2642733541. Score -0.00010549852981834. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24463

Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21463](../../question_series/browse/sleep_enrichment.md#phase-21463) · [Earlier phase 21463](../../question_series/browse/sleep_enrichment.md#phase-21463) (mixed) · Follow [24464](#phase-24464) / [24465](#phase-24465)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0033651345668482 | 7 | Cross-fitted calibration. N=235, baseline 0.08450860616, candidate 0.08114347159. |
| Evaluation Brier loss | fail | -0.008631364470039 | 13 | Evaluation. N=133, baseline 0.07731004077, candidate 0.08594140524. |
| Evaluation squared angular loss | fail | -0.047294319949214 | 13 | Evaluation angular loss. N=133, baseline 0.2256402854, candidate 0.2729346054. |
| Weakest evaluation block, Brier loss | fail | -0.014958186843887 | 13 | Four block gains -0.009227997, -0.004375417, -0.01495819, -0.00841575. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08450860616, candidate 0.08114347159. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.009227997, -0.004375417, -0.01495819, -0.00841575. Score -0.014958186843887. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24464 and 24465. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24464

Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24463](#phase-24463) · [Earlier phase 21464](../../question_series/browse/sleep_compression.md#phase-21464) (mixed) · Follow [24466](#phase-24466)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17521367521368 | 13 | Clue absent 17/18, present 10/13; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 31/33; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/33 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 17/18, present 10/13; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24466. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24465

Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24463](#phase-24463) · [Earlier phase 21465](../../question_series/browse/sleep_sphere.md#phase-21465) (mixed) · Follow [24467](#phase-24467)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10461538461538 | 100 | Clue absent 97/100, present 90/104; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 88/97; direction -1. |
| Matched evaluation difference | insufficient | — | 49 | Matched 49/100 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 97/100, present 90/104; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24467. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24466

Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24464](#phase-24464) · [Earlier phase 21466](../../question_series/browse/sleep_erasure.md#phase-21466) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0026829640711852 | 12 | Ordinary brier. N=33, baseline 0.07507879084, candidate 0.07776175491. |
| Ordinary midpoint, log loss | fail | -0.00838006178652 | 12 | Ordinary log. N=33, baseline 0.3031105583, candidate 0.3114906201. |
| Sphere midpoint, Brier loss | fail | -0.0023730571391055 | 12 | Sphere brier. N=33, baseline 0.07428586992, candidate 0.07665892706. |
| Sphere midpoint, log loss | fail | -0.0075090215148426 | 12 | Sphere log. N=33, baseline 0.3005733322, candidate 0.3080823537. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=33, baseline 0.07507879084, candidate 0.07776175491. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=33, baseline 0.3005733322, candidate 0.3080823537. Score -0.0075090215148426. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24467

Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24465](#phase-24465) · [Earlier phase 21467](../../question_series/browse/sleep_overlap.md#phase-21467) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010839972492596 | 49 | Ordinary brier. N=100, baseline 0.08210573995, candidate 0.08102174271. |
| Ordinary midpoint, log loss | pass | 0.0054413383863495 | 49 | Ordinary log. N=100, baseline 0.3033689592, candidate 0.2979276208. |
| Sphere midpoint, Brier loss | pass | 0.001003204346928 | 49 | Sphere brier. N=100, baseline 0.08204750447, candidate 0.08104430012. |
| Sphere midpoint, log loss | pass | 0.0050572233708842 | 49 | Sphere log. N=100, baseline 0.3030369557, candidate 0.2979797323. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=100, baseline 0.08210573995, candidate 0.08102174271. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=100, baseline 0.3030369557, candidate 0.2979797323. Score 0.0050572233708842. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24468

Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21468](../../question_series/browse/sleep_enrichment.md#phase-21468) · [Earlier phase 21468](../../question_series/browse/sleep_enrichment.md#phase-21468) (mixed) · Follow [24469](#phase-24469) / [24470](#phase-24470)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0035958030989205 | 7 | Cross-fitted calibration. N=235, baseline 0.05737410041, candidate 0.05377829731. |
| Evaluation Brier loss | fail | -0.011183812841095 | 13 | Evaluation. N=133, baseline 0.05793498625, candidate 0.06911879909. |
| Evaluation squared angular loss | fail | -0.059291543616286 | 13 | Evaluation angular loss. N=133, baseline 0.1720967588, candidate 0.2313883024. |
| Weakest evaluation block, Brier loss | fail | -0.014133316190688 | 13 | Four block gains -0.008609343, -0.009612749, -0.01413332, -0.01292214. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05737410041, candidate 0.05377829731. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.008609343, -0.009612749, -0.01413332, -0.01292214. Score -0.014133316190688. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24469 and 24470. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24469

Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24468](#phase-24468) · [Earlier phase 21469](../../question_series/browse/sleep_compression.md#phase-21469) (mixed) · Follow [24471](#phase-24471)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23076923076923 | 13 | Clue absent 0/18, present 3/13; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 1/33; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/33 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/18, present 3/13; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24471. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24470

Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24468](#phase-24468) · [Earlier phase 21470](../../question_series/browse/sleep_sphere.md#phase-21470) (mixed) · Follow [24472](#phase-24472)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10576923076923 | 100 | Clue absent 0/100, present 11/104; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 7/97; direction +1. |
| Matched evaluation difference | insufficient | — | 49 | Matched 49/100 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/100, present 11/104; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24472. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24471

Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24469](#phase-24469) · [Earlier phase 21471](../../question_series/browse/sleep_erasure.md#phase-21471) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.002965233884705 | 12 | Ordinary brier. N=33, baseline 0.05170047644, candidate 0.05466571033. |
| Ordinary midpoint, log loss | fail | -0.0098538842341451 | 12 | Ordinary log. N=33, baseline 0.244084039, candidate 0.2539379233. |
| Sphere midpoint, Brier loss | fail | -0.0024834468218629 | 12 | Sphere brier. N=33, baseline 0.0500430472, candidate 0.05252649402. |
| Sphere midpoint, log loss | fail | -0.0084778281267343 | 12 | Sphere log. N=33, baseline 0.238391619, candidate 0.2468694471. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=33, baseline 0.05170047644, candidate 0.05466571033. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early central alpha fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=33, baseline 0.238391619, candidate 0.2468694471. Score -0.0084778281267343. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24472

Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24470](#phase-24470) · [Earlier phase 21472](../../question_series/browse/sleep_overlap.md#phase-21472) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00037255133268688 | 49 | Ordinary brier. N=100, baseline 0.06508633686, candidate 0.06471378552. |
| Ordinary midpoint, log loss | pass | 0.0024089747333319 | 49 | Ordinary log. N=100, baseline 0.2531111002, candidate 0.2507021254. |
| Sphere midpoint, Brier loss | pass | 0.00033699322764001 | 49 | Sphere brier. N=100, baseline 0.06503758366, candidate 0.06470059043. |
| Sphere midpoint, log loss | pass | 0.0021741056053952 | 49 | Sphere log. N=100, baseline 0.2526514504, candidate 0.2504773448. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=100, baseline 0.06508633686, candidate 0.06471378552. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=100, baseline 0.2526514504, candidate 0.2504773448. Score 0.0021741056053952. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
