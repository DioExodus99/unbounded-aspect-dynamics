# Reports after awakening · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24473

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21473](../../question_series/browse/sleep_enrichment.md#phase-21473) · [Earlier phase 21473](../../question_series/browse/sleep_enrichment.md#phase-21473) (incomplete) · Follow [24474](#phase-24474) / [24475](#phase-24475)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00061553087843748 | 6 | Cross-fitted calibration. N=235, baseline 0.08216292601, candidate 0.08277845688. |
| Evaluation Brier loss | pass | 0.0015603048802313 | 11 | Evaluation. N=133, baseline 0.0759389225, candidate 0.07437861762. |
| Evaluation squared angular loss | pass | 0.0025998609885536 | 11 | Evaluation angular loss. N=133, baseline 0.2219151349, candidate 0.2193152739. |
| Weakest evaluation block, Brier loss | fail | -0.0021187260071829 | 11 | Four block gains 0.00325037, 0.004704701, -0.002040843, -0.002118726. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08216292601, candidate 0.08277845688. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.00325037, 0.004704701, -0.002040843, -0.002118726. Score -0.0021187260071829. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24474 and 24475. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24474

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24473](#phase-24473) · [Earlier phase 21474](../../question_series/browse/sleep_compression.md#phase-21474) (incomplete) · Follow [24476](#phase-24476)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.04742125302873 | 107 | Clue absent 94/107, present 100/108; direction +1. |
| Evaluation rate difference | fail | 0.097647897362794 | 61 | Clue absent 60/69, present 59/61; direction +1. |
| Matched evaluation difference | pass | 0.10469436001351 | 130 | Matched 130/130 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.081254454739843 | 61 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 94/107, present 100/108; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.081254454739843. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24476. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 24475

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24473](#phase-24473) · [Earlier phase 21475](../../question_series/browse/sleep_sphere.md#phase-21475) (incomplete) · Follow [24477](#phase-24477)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 9 | Clue absent 11/11, present 9/9; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 3/3, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/3 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 11/11, present 9/9; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early eye-channel slow fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24477. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24476

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24474](#phase-24474) · [Earlier phase 21476](../../question_series/browse/sleep_erasure.md#phase-21476) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00096444731404877 | 98 | Ordinary brier. N=130, baseline 0.07672609215, candidate 0.07769053946. |
| Ordinary midpoint, log loss | fail | -0.0054610798585772 | 98 | Ordinary log. N=130, baseline 0.2858039542, candidate 0.2912650341. |
| Sphere midpoint, Brier loss | fail | -0.00097338442899952 | 98 | Sphere brier. N=130, baseline 0.07671671375, candidate 0.07769009818. |
| Sphere midpoint, log loss | fail | -0.0055239127561661 | 98 | Sphere log. N=130, baseline 0.285738699, candidate 0.2912626117. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=130, baseline 0.07672609215, candidate 0.07769053946. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=130, baseline 0.285738699, candidate 0.2912626117. Score -0.0055239127561661. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24477

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24475](#phase-24475) · [Earlier phase 21477](../../question_series/browse/sleep_overlap.md#phase-21477) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early eye-channel slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24478

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21478](../../question_series/browse/sleep_enrichment.md#phase-21478) · [Earlier phase 21478](../../question_series/browse/sleep_enrichment.md#phase-21478) (incomplete) · Follow [24479](#phase-24479) / [24480](#phase-24480)

**Conclusion** · Supported — Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | pass | 5.5004722897739e-05 | 7 | Evaluation. N=133, baseline 0.05649215743, candidate 0.05643715271. |
| Evaluation squared angular loss | fail | -0.001170832422984 | 7 | Evaluation angular loss. N=133, baseline 0.1665696344, candidate 0.1677404669. |
| Weakest evaluation block, Brier loss | fail | -1.1345766011764e-05 | 7 | Four block gains -1.134577e-05, 2.607635e-05, 0.0001246073, 8.16298e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.05649215743, candidate 0.05643715271. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [central slow fraction rising from early to late]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -1.134577e-05, 2.607635e-05, 0.0001246073, 8.16298e-05. Score -1.1345766011764e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24479 and 24480. |

Ordinary decision code 63. Equivalent UAD sphere point (0.99115044247788, 0, -0.13274336283186).

## Phase 24479

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24478](#phase-24478) · [Earlier phase 21479](../../question_series/browse/sleep_compression.md#phase-21479) (incomplete) · Follow [24481](#phase-24481)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.00715157858015 | 98 | Clue absent 8/117, present 6/98; direction -1. |
| Evaluation rate difference | fail | 0.044540229885057 | 58 | Clue absent 5/58, present 3/72; direction -1. |
| Matched evaluation difference | fail | 0.065414490946406 | 130 | Matched 130/130 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.027298850574713 | 58 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 8/117, present 6/98; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.027298850574713. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24481. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24480

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24478](#phase-24478) · [Earlier phase 21480](../../question_series/browse/sleep_sphere.md#phase-21480) (incomplete) · Follow [24482](#phase-24482)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 7 | Clue absent 0/7, present 0/13; direction +1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/2, present 0/1; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/3 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/7, present 0/13; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24482. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24481

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24479](#phase-24479) · [Earlier phase 21481](../../question_series/browse/sleep_erasure.md#phase-21481) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00024712942073641 | 98 | Ordinary brier. N=130, baseline 0.05772320746, candidate 0.05797033688. |
| Ordinary midpoint, log loss | fail | -0.0019258910982177 | 98 | Ordinary log. N=130, baseline 0.2309650306, candidate 0.2328909217. |
| Sphere midpoint, Brier loss | fail | -0.00024414248470607 | 98 | Sphere brier. N=130, baseline 0.05772345229, candidate 0.05796759477. |
| Sphere midpoint, log loss | fail | -0.0019050903957204 | 98 | Sphere log. N=130, baseline 0.2309669039, candidate 0.2328719943. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=130, baseline 0.05772320746, candidate 0.05797033688. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=130, baseline 0.2309669039, candidate 0.2328719943. Score -0.0019050903957204. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24482

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24480](#phase-24480) · [Earlier phase 21482](../../question_series/browse/sleep_overlap.md#phase-21482) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24483

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21483](../../question_series/browse/sleep_enrichment.md#phase-21483) · [Earlier phase 21483](../../question_series/browse/sleep_enrichment.md#phase-21483) (incomplete) · Follow [24484](#phase-24484) / [24485](#phase-24485)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00017772022493183 | 6 | Cross-fitted calibration. N=235, baseline 0.08221687935, candidate 0.08239459957. |
| Evaluation Brier loss | fail | -0.0039693044167736 | 11 | Evaluation. N=133, baseline 0.07626295215, candidate 0.08023225657. |
| Evaluation squared angular loss | fail | -0.02661252691264 | 11 | Evaluation angular loss. N=133, baseline 0.2272460242, candidate 0.2538585511. |
| Weakest evaluation block, Brier loss | fail | -0.0070717622036337 | 11 | Four block gains -0.002510877, -0.003339704, -0.007071762, -0.002037387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08221687935, candidate 0.08239459957. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.002510877, -0.003339704, -0.007071762, -0.002037387. Score -0.0070717622036337. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24484 and 24485. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24484

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24483](#phase-24483) · [Earlier phase 21484](../../question_series/browse/sleep_compression.md#phase-21484) (incomplete) · Follow [24486](#phase-24486)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.094033069734004 | 65 | Clue absent 92/107, present 62/65; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 118/128, present 1/2; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/130 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 92/107, present 62/65; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24486. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24485

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24483](#phase-24483) · [Earlier phase 21485](../../question_series/browse/sleep_sphere.md#phase-21485) (incomplete) · Follow [24487](#phase-24487)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.057692307692308 | 11 | Clue absent 11/11, present 49/52; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 3/3, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/3 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 11/11, present 49/52; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24487. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24486

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24484](#phase-24484) · [Earlier phase 21486](../../question_series/browse/sleep_erasure.md#phase-21486) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0016819962740111 | 65 | Ordinary brier. N=130, baseline 0.07965818606, candidate 0.07797618978. |
| Ordinary midpoint, log loss | pass | 0.0085306704967468 | 65 | Ordinary log. N=130, baseline 0.3013301436, candidate 0.2927994731. |
| Sphere midpoint, Brier loss | pass | 0.0016571078524076 | 65 | Sphere brier. N=130, baseline 0.07963284418, candidate 0.07797573633. |
| Sphere midpoint, log loss | pass | 0.008481101672471 | 65 | Sphere log. N=130, baseline 0.3012782378, candidate 0.2927971362. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=130, baseline 0.07965818606, candidate 0.07797618978. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=130, baseline 0.3012782378, candidate 0.2927971362. Score 0.008481101672471. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24487

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24485](#phase-24485) · [Earlier phase 21487](../../question_series/browse/sleep_overlap.md#phase-21487) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [central slow fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24488

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21488](../../question_series/browse/sleep_enrichment.md#phase-21488) · [Earlier phase 21488](../../question_series/browse/sleep_enrichment.md#phase-21488) (incomplete) · Follow [24489](#phase-24489) / [24490](#phase-24490)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 5.4546103941289e-05 | 6 | Cross-fitted calibration. N=235, baseline 0.05548006002, candidate 0.05542551392. |
| Evaluation Brier loss | fail | -0.003415340682981 | 11 | Evaluation. N=133, baseline 0.05693524302, candidate 0.06035058371. |
| Evaluation squared angular loss | fail | -0.026483364958786 | 11 | Evaluation angular loss. N=133, baseline 0.1774109006, candidate 0.2038942656. |
| Weakest evaluation block, Brier loss | fail | -0.0045466336066165 | 11 | Four block gains -0.0005662851, -0.003908075, -0.004546634, -0.003255173. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.05548006002, candidate 0.05542551392. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005662851, -0.003908075, -0.004546634, -0.003255173. Score -0.0045466336066165. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24489 and 24490. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24489

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24488](#phase-24488) · [Earlier phase 21489](../../question_series/browse/sleep_compression.md#phase-21489) (incomplete) · Follow [24491](#phase-24491)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.08138030194105 | 65 | Clue absent 12/107, present 2/65; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 7/128, present 1/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/130 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 12/107, present 2/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24491. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24490

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24488](#phase-24488) · [Earlier phase 21490](../../question_series/browse/sleep_sphere.md#phase-21490) (incomplete) · Follow [24492](#phase-24492)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 11 | Clue absent 0/11, present 0/52; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/3, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/3 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/11, present 0/52; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24492. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24491

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24489](#phase-24489) · [Earlier phase 21491](../../question_series/browse/sleep_erasure.md#phase-21491) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013368227838211 | 65 | Ordinary brier. N=130, baseline 0.05971646657, candidate 0.05837964379. |
| Ordinary midpoint, log loss | pass | 0.0084113288730412 | 65 | Ordinary log. N=130, baseline 0.2439584306, candidate 0.2355471017. |
| Sphere midpoint, Brier loss | pass | 0.0013168610695159 | 65 | Sphere brier. N=130, baseline 0.05969459813, candidate 0.05837773706. |
| Sphere midpoint, log loss | pass | 0.0083959464952553 | 65 | Sphere log. N=130, baseline 0.2439311242, candidate 0.2355351777. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=130, baseline 0.05971646657, candidate 0.05837964379. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=130, baseline 0.2439311242, candidate 0.2355351777. Score 0.0083959464952553. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24492

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24490](#phase-24490) · [Earlier phase 21492](../../question_series/browse/sleep_overlap.md#phase-21492) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 3 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 3 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 3 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 3 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 3 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24493

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21493](../../question_series/browse/sleep_enrichment.md#phase-21493) · [Earlier phase 21493](../../question_series/browse/sleep_enrichment.md#phase-21493) (incomplete) · Follow [24494](#phase-24494) / [24495](#phase-24495)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.0026702775213405 | 8 | Evaluation. N=133, baseline 0.07688596938, candidate 0.0795562469. |
| Evaluation squared angular loss | fail | -0.016921841462608 | 8 | Evaluation angular loss. N=133, baseline 0.2342509506, candidate 0.251172792. |
| Weakest evaluation block, Brier loss | fail | -0.0044332129291799 | 8 | Four block gains -0.001669191, -0.002343334, -0.004433213, -0.001669191. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.07688596938, candidate 0.0795562469. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001669191, -0.002343334, -0.004433213, -0.001669191. Score -0.0044332129291799. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24494 and 24495. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 24494

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24493](#phase-24493) · [Earlier phase 21494](../../question_series/browse/sleep_compression.md#phase-21494) (incomplete) · Follow [24496](#phase-24496)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.063636363636364 | 55 | Clue absent 95/110, present 51/55; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 119/129, present 1/2; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/131 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 95/110, present 51/55; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24496. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24495

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24493](#phase-24493) · [Earlier phase 21495](../../question_series/browse/sleep_sphere.md#phase-21495) (incomplete) · Follow [24497](#phase-24497)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.032258064516129 | 8 | Clue absent 8/8, present 60/62; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 2/2, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 8/8, present 60/62; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24497. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24496

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24494](#phase-24494) · [Earlier phase 21496](../../question_series/browse/sleep_erasure.md#phase-21496) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.002339015846356 | 55 | Ordinary brier. N=131, baseline 0.079256043, candidate 0.07691702715. |
| Ordinary midpoint, log loss | pass | 0.011488524593544 | 55 | Ordinary log. N=131, baseline 0.3000483541, candidate 0.2885598295. |
| Sphere midpoint, Brier loss | pass | 0.0023643014666898 | 55 | Sphere brier. N=131, baseline 0.07924515785, candidate 0.07688085638. |
| Sphere midpoint, log loss | pass | 0.011643613883878 | 55 | Sphere log. N=131, baseline 0.3000109009, candidate 0.288367287. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.079256043, candidate 0.07691702715. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=131, baseline 0.3000109009, candidate 0.288367287. Score 0.011643613883878. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24497

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24495](#phase-24495) · [Earlier phase 21497](../../question_series/browse/sleep_overlap.md#phase-21497) (four_pass)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24498

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21498](../../question_series/browse/sleep_enrichment.md#phase-21498) · [Earlier phase 21498](../../question_series/browse/sleep_enrichment.md#phase-21498) (incomplete) · Follow [24499](#phase-24499) / [24500](#phase-24500)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00029480400990118 | 12 | Cross-fitted calibration. N=235, baseline 0.0553374735, candidate 0.05563227751. |
| Evaluation Brier loss | fail | -0.0011606302149996 | 19 | Evaluation. N=133, baseline 0.05715810516, candidate 0.05831873537. |
| Evaluation squared angular loss | fail | -0.0071406286053295 | 19 | Evaluation angular loss. N=133, baseline 0.1804897245, candidate 0.1876303531. |
| Weakest evaluation block, Brier loss | fail | -0.0021640411198359 | 19 | Four block gains 0.0002804325, -0.0007906843, -0.002164041, -0.001913407. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.0553374735, candidate 0.05563227751. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [central slow fraction rising from early to late]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0002804325, -0.0007906843, -0.002164041, -0.001913407. Score -0.0021640411198359. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24499 and 24500. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24499

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24498](#phase-24498) · [Earlier phase 21499](../../question_series/browse/sleep_compression.md#phase-21499) (incomplete) · Follow [24501](#phase-24501)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.023809523809524 | 60 | Clue absent 8/105, present 6/60; direction +1. |
| Evaluation rate difference | fail | -0.043079096045198 | 59 | Clue absent 5/59, present 3/72; direction +1. |
| Matched evaluation difference | fail | -0.070138888888889 | 129 | Matched 129/131 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.060028248587571 | 59 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 8/105, present 6/60; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.060028248587571. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24501. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24500

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24498](#phase-24498) · [Earlier phase 21500](../../question_series/browse/sleep_sphere.md#phase-21500) (incomplete) · Follow [24502](#phase-24502)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 19 | Clue absent 0/19, present 0/51; direction +1. |
| Evaluation rate difference | insufficient | — | 1 | Clue absent 0/1, present 0/1; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 1 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/19, present 0/51; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [central slow fraction rising from early to late], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24502. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24501

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24499](#phase-24499) · [Earlier phase 21501](../../question_series/browse/sleep_erasure.md#phase-21501) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00072588100145512 | 55 | Ordinary brier. N=131, baseline 0.05856033755, candidate 0.05928621855. |
| Ordinary midpoint, log loss | fail | -0.0045591575400694 | 55 | Ordinary log. N=131, baseline 0.237862731, candidate 0.2424218886. |
| Sphere midpoint, Brier loss | fail | -0.00072875739670495 | 55 | Sphere brier. N=131, baseline 0.0585474557, candidate 0.05927621309. |
| Sphere midpoint, log loss | fail | -0.0046350753484944 | 55 | Sphere log. N=131, baseline 0.2377891181, candidate 0.2424241935. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.05856033755, candidate 0.05928621855. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early central alpha fraction above the calibration median]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=131, baseline 0.2377891181, candidate 0.2424241935. Score -0.0046350753484944. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24502

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24500](#phase-24500) · [Earlier phase 21502](../../question_series/browse/sleep_overlap.md#phase-21502) (four_fail)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [central slow fraction rising from early to late]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24503

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21503](../../question_series/browse/sleep_enrichment.md#phase-21503) · [Earlier phase 21503](../../question_series/browse/sleep_enrichment.md#phase-21503) (incomplete) · Follow [24504](#phase-24504) / [24505](#phase-24505)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.003097824600301 | 7 | Evaluation. N=133, baseline 0.07642380011, candidate 0.07952162471. |
| Evaluation squared angular loss | fail | -0.021586993361502 | 7 | Evaluation angular loss. N=133, baseline 0.2290133846, candidate 0.250600378. |
| Weakest evaluation block, Brier loss | fail | -0.0054909563713064 | 7 | Four block gains -0.001904398, -0.002595597, -0.005490956, -0.001716737. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.07642380011, candidate 0.07952162471. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001904398, -0.002595597, -0.005490956, -0.001716737. Score -0.0054909563713064. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24504 and 24505. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 24504

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24503](#phase-24503) · [Earlier phase 21504](../../question_series/browse/sleep_compression.md#phase-21504) (incomplete) · Follow [24506](#phase-24506)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.068468468468468 | 75 | Clue absent 96/111, present 70/75; direction +1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 119/129, present 1/2; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/131 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 96/111, present 70/75; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24506. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24505

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24503](#phase-24503) · [Earlier phase 21505](../../question_series/browse/sleep_sphere.md#phase-21505) (incomplete) · Follow [24507](#phase-24507)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.023809523809524 | 7 | Clue absent 7/7, present 41/42; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 2/2, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 7/7, present 41/42; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24507. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24506

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24504](#phase-24504) · [Earlier phase 21506](../../question_series/browse/sleep_erasure.md#phase-21506) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0020744291295524 | 75 | Ordinary brier. N=131, baseline 0.07891741928, candidate 0.07684299015. |
| Ordinary midpoint, log loss | pass | 0.01048621885074 | 75 | Ordinary log. N=131, baseline 0.2986404353, candidate 0.2881542165. |
| Sphere midpoint, Brier loss | pass | 0.0020610853964126 | 75 | Sphere brier. N=131, baseline 0.07889548911, candidate 0.07683440371. |
| Sphere midpoint, log loss | pass | 0.010449714416527 | 75 | Sphere log. N=131, baseline 0.2985552429, candidate 0.2881055285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.07891741928, candidate 0.07684299015. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=131, baseline 0.2985552429, candidate 0.2881055285. Score 0.010449714416527. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24507

Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24505](#phase-24505) · [Earlier phase 21507](../../question_series/browse/sleep_overlap.md#phase-21507) (four_pass)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24508

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21508](../../question_series/browse/sleep_enrichment.md#phase-21508) · [Earlier phase 21508](../../question_series/browse/sleep_enrichment.md#phase-21508) (incomplete) · Follow [24509](#phase-24509) / [24510](#phase-24510)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 235 cases, minimum required support 3. |
| Evaluation Brier loss | fail | -0.0033183416693852 | 7 | Evaluation. N=133, baseline 0.05674580166, candidate 0.06006414333. |
| Evaluation squared angular loss | fail | -0.028107128141589 | 7 | Evaluation angular loss. N=133, baseline 0.1736750533, candidate 0.2017821814. |
| Weakest evaluation block, Brier loss | fail | -0.0044969983846115 | 7 | Four block gains -0.0002496796, -0.003841888, -0.004496998, -0.003226799. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=133, baseline 0.05674580166, candidate 0.06006414333. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early central alpha fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002496796, -0.003841888, -0.004496998, -0.003226799. Score -0.0044969983846115. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24509 and 24510. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 24509

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24508](#phase-24508) · [Earlier phase 21509](../../question_series/browse/sleep_compression.md#phase-21509) (incomplete) · Follow [24511](#phase-24511)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.081441441441441 | 75 | Clue absent 12/111, present 2/75; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 7/129, present 1/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/131 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 12/111, present 2/75; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24511. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24510

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24508](#phase-24508) · [Earlier phase 21510](../../question_series/browse/sleep_sphere.md#phase-21510) (incomplete) · Follow [24512](#phase-24512)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 7 | Clue absent 0/7, present 0/42; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/2, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/2 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/7, present 0/42; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early central alpha fraction above the calibration median], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24512. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24511

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24509](#phase-24509) · [Earlier phase 21511](../../question_series/browse/sleep_erasure.md#phase-21511) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010482232843039 | 75 | Ordinary brier. N=131, baseline 0.05897275063, candidate 0.05792452735. |
| Ordinary midpoint, log loss | pass | 0.0070932278669398 | 75 | Ordinary log. N=131, baseline 0.2410880153, candidate 0.2339947874. |
| Sphere midpoint, Brier loss | pass | 0.0010334561681523 | 75 | Sphere brier. N=131, baseline 0.05894848405, candidate 0.05791502788. |
| Sphere midpoint, log loss | pass | 0.0071287753048204 | 75 | Sphere log. N=131, baseline 0.2410643832, candidate 0.2339356079. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=131, baseline 0.05897275063, candidate 0.05792452735. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=131, baseline 0.2410643832, candidate 0.2339356079. Score 0.0071287753048204. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24512

Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24510](#phase-24510) · [Earlier phase 21512](../../question_series/browse/sleep_overlap.md#phase-21512) (four_fail)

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
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 2 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [early eye-channel slow fraction above the calibration median]. Third clue [early central alpha fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 2 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 24513

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21513](../../question_series/browse/sleep_enrichment.md#phase-21513) · [Earlier phase 21513](../../question_series/browse/sleep_enrichment.md#phase-21513) (four_pass) · Follow [24514](#phase-24514) / [24515](#phase-24515)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0020375808241496 | 6 | Cross-fitted calibration. N=235, baseline 0.08325687968, candidate 0.08121929885. |
| Evaluation Brier loss | fail | -0.0040877178514405 | 11 | Evaluation. N=133, baseline 0.07567235003, candidate 0.07976006788. |
| Evaluation squared angular loss | fail | -0.030326397999699 | 11 | Evaluation angular loss. N=133, baseline 0.2280078865, candidate 0.2583342845. |
| Weakest evaluation block, Brier loss | fail | -0.0082525028872332 | 11 | Four block gains -0.005216916, -0.001892271, -0.008252503, -0.00172155. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.08325687968, candidate 0.08121929885. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.005216916, -0.001892271, -0.008252503, -0.00172155. Score -0.0082525028872332. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24514 and 24515. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24514

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24513](#phase-24513) · [Earlier phase 21514](../../question_series/browse/sleep_compression.md#phase-21514) (incomplete) · Follow [24516](#phase-24516)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.089377385810188 | 71 | Clue absent 103/107, present 62/71; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 60/63; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/63 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 103/107, present 62/71; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24516. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 24515

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24513](#phase-24513) · [Earlier phase 21515](../../question_series/browse/sleep_sphere.md#phase-21515) (mixed) · Follow [24517](#phase-24517)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17391304347826 | 11 | Clue absent 11/11, present 38/46; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 3/3, present 59/67; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/70 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 11/11, present 38/46; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24517. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24516

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24514](#phase-24514) · [Earlier phase 21516](../../question_series/browse/sleep_erasure.md#phase-21516) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011163680728379 | 63 | Ordinary brier. N=63, baseline 0.04849449709, candidate 0.04737812902. |
| Ordinary midpoint, log loss | pass | 0.0058960771389819 | 63 | Ordinary log. N=63, baseline 0.2121725508, candidate 0.2062764737. |
| Sphere midpoint, Brier loss | pass | 0.00095542539300051 | 63 | Sphere brier. N=63, baseline 0.04830238688, candidate 0.04734696149. |
| Sphere midpoint, log loss | pass | 0.0050318772636357 | 63 | Sphere log. N=63, baseline 0.2111312238, candidate 0.2060993465. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=63, baseline 0.04849449709, candidate 0.04737812902. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=63, baseline 0.2111312238, candidate 0.2060993465. Score 0.0050318772636357. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24517

Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24515](#phase-24515) · [Earlier phase 21517](../../question_series/browse/sleep_overlap.md#phase-21517) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.004508910488154 | 5 | Ordinary brier. N=70, baseline 0.1028974732, candidate 0.1074063837. |
| Ordinary midpoint, log loss | fail | -0.014084497283244 | 5 | Ordinary log. N=70, baseline 0.3617371847, candidate 0.375821682. |
| Sphere midpoint, Brier loss | fail | -0.0040041885813543 | 5 | Sphere brier. N=70, baseline 0.1028108297, candidate 0.1068150183. |
| Sphere midpoint, log loss | fail | -0.012774570981163 | 5 | Sphere log. N=70, baseline 0.3612849016, candidate 0.3740594726. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a report with recalled dream content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=70, baseline 0.1028974732, candidate 0.1074063837. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=70, baseline 0.3612849016, candidate 0.3740594726. Score -0.012774570981163. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24518

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21518](../../question_series/browse/sleep_enrichment.md#phase-21518) · [Earlier phase 21518](../../question_series/browse/sleep_enrichment.md#phase-21518) (four_fail) · Follow [24519](#phase-24519) / [24520](#phase-24520)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.002023559588807 | 6 | Cross-fitted calibration. N=235, baseline 0.0581787993, candidate 0.05615523971. |
| Evaluation Brier loss | fail | -0.0034419597163133 | 11 | Evaluation. N=133, baseline 0.05726027089, candidate 0.06070223061. |
| Evaluation squared angular loss | fail | -0.034203899526762 | 11 | Evaluation angular loss. N=133, baseline 0.1767199808, candidate 0.2109238803. |
| Weakest evaluation block, Brier loss | fail | -0.0051650518429805 | 11 | Four block gains -0.004123112, -0.003047158, -0.005165052, -0.0009885831. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=235, baseline 0.0581787993, candidate 0.05615523971. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.004123112, -0.003047158, -0.005165052, -0.0009885831. Score -0.0051650518429805. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24519 and 24520. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24519

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24518](#phase-24518) · [Earlier phase 21519](../../question_series/browse/sleep_compression.md#phase-21519) (incomplete) · Follow [24521](#phase-24521)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11267605633803 | 71 | Clue absent 0/107, present 8/71; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 3/63; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/63 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/107, present 8/71; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24521. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24520

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24518](#phase-24518) · [Earlier phase 21520](../../question_series/browse/sleep_sphere.md#phase-21520) (mixed) · Follow [24522](#phase-24522)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1304347826087 | 11 | Clue absent 0/11, present 6/46; direction +1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 0/3, present 5/67; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/70 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/11, present 6/46; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [early occipital slow fraction above the calibration median], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 24522. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 24521

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24519](#phase-24519) · [Earlier phase 21521](../../question_series/browse/sleep_erasure.md#phase-21521) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00055265954437984 | 29 | Ordinary brier. N=63, baseline 0.04658711923, candidate 0.04713977878. |
| Ordinary midpoint, log loss | fail | -0.0032006362121766 | 29 | Ordinary log. N=63, baseline 0.2009351302, candidate 0.2041357664. |
| Sphere midpoint, Brier loss | fail | -0.00041398176838561 | 29 | Sphere brier. N=63, baseline 0.04634639669, candidate 0.04676037846. |
| Sphere midpoint, log loss | fail | -0.0025414902794883 | 29 | Sphere log. N=63, baseline 0.1993179486, candidate 0.2018594388. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=63, baseline 0.04658711923, candidate 0.04713977878. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [central slow fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=63, baseline 0.1993179486, candidate 0.2018594388. Score -0.0025414902794883. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24522

Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24520](#phase-24520) · [Earlier phase 21522](../../question_series/browse/sleep_overlap.md#phase-21522) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0021704669726711 | 5 | Ordinary brier. N=70, baseline 0.06879773308, candidate 0.07096820005. |
| Ordinary midpoint, log loss | fail | -0.0091679277449445 | 5 | Ordinary log. N=70, baseline 0.2703109872, candidate 0.279478915. |
| Sphere midpoint, Brier loss | fail | -0.0019972375469061 | 5 | Sphere brier. N=70, baseline 0.0687440015, candidate 0.07074123905. |
| Sphere midpoint, log loss | fail | -0.0085862370522568 | 5 | Sphere log. N=70, baseline 0.2699986463, candidate 0.2785848833. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Participants giving reports after awakening in the French and Finnish studies. |
| **What** | What specific proposition does this phase test? | Reports after awakening · a reported impression of dreaming without content · at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The eight-second sleep-eeg windows. Source `results/dream_probe/features.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=70, baseline 0.06879773308, candidate 0.07096820005. |
| **When** | When were the measurements or evaluation partitions defined? | One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [occipital alpha fraction rising from early to late]. Third clue [early occipital slow fraction above the calibration median]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=70, baseline 0.2699986463, candidate 0.2785848833. Score -0.0085862370522568. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
