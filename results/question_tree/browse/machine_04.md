# Questions across all future actions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25723

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22723](../../question_series/browse/machine_enrichment.md#phase-22723) · [Earlier phase 22723](../../question_series/browse/machine_enrichment.md#phase-22723) (mixed) · Follow [25724](#phase-25724) / [25725](#phase-25725)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24021006733198 | 29 | Cross-fitted calibration. N=1656, baseline 0.240219521, candidate 9.453674091e-06. |
| Evaluation Brier loss | pass | 0.23626894280764 | 43 | Evaluation. N=1674, baseline 0.2362733336, candidate 4.390749862e-06. |
| Evaluation squared angular loss | pass | 0.58810059104481 | 43 | Evaluation angular loss. N=1674, baseline 0.5892371616, candidate 0.001136570552. |
| Weakest evaluation block, Brier loss | pass | 0.23002563848758 | 43 | Four block gains 0.2369298, 0.2407278, 0.2300256, 0.2374545. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.240219521, candidate 9.453674091e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2369298, 0.2407278, 0.2300256, 0.2374545. Score 0.23002563848758. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25724 and 25725. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25724

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25723](#phase-25723) · [Earlier phase 22724](../../question_series/browse/machine_compression.md#phase-22724) (mixed) · Follow [25726](#phase-25726)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 628 | Clue absent 879/879, present 0/628; direction -1. |
| Evaluation rate difference | pass | 1 | 623 | Clue absent 908/908, present 0/623; direction -1. |
| Matched evaluation difference | pass | 1 | 1531 | Matched 1531/1531 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.9983948635634 | 623 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 879/879, present 0/628; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.9983948635634. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25726. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25725

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25723](#phase-25723) · [Earlier phase 22725](../../question_series/browse/machine_sphere.md#phase-22725) (four_pass) · Follow [25727](#phase-25727)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 43 | Clue absent 43/43, present 0/106; direction -1. |
| Evaluation rate difference | pass | 1 | 33 | Clue absent 33/33, present 0/110; direction -1. |
| Matched evaluation difference | pass | 1 | 133 | Matched 133/143 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.96969696969697 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 43/43, present 0/106; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.96969696969697. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25727. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25726

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25724](#phase-25724) · [Earlier phase 22726](../../question_series/browse/machine_erasure.md#phase-22726) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00016674506465526 | 127 | Ordinary brier. N=1531, baseline 0.06052312948, candidate 0.06068987454. |
| Ordinary midpoint, log loss | fail | -0.00044225720195795 | 127 | Ordinary log. N=1531, baseline 0.2793260964, candidate 0.2797683536. |
| Sphere midpoint, Brier loss | fail | -0.0010469354386554 | 127 | Sphere brier. N=1531, baseline 0.02380737401, candidate 0.02485430945. |
| Sphere midpoint, log loss | fail | -0.0038588960995526 | 127 | Sphere log. N=1531, baseline 0.1646390671, candidate 0.1684979632. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1531, baseline 0.06052312948, candidate 0.06068987454. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1531, baseline 0.1646390671, candidate 0.1684979632. Score -0.0038588960995526. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25727

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25725](#phase-25725) · [Earlier phase 22727](../../question_series/browse/machine_overlap.md#phase-22727) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012322448533591 | 13 | Ordinary brier. N=143, baseline 0.04671957021, candidate 0.04795181507. |
| Ordinary midpoint, log loss | fail | -0.0035075221431526 | 13 | Ordinary log. N=143, baseline 0.2258431865, candidate 0.2293507087. |
| Sphere midpoint, Brier loss | fail | -0.003176047035117 | 13 | Sphere brier. N=143, baseline 0.02513105995, candidate 0.02830710698. |
| Sphere midpoint, log loss | fail | -0.010933238417255 | 13 | Sphere log. N=143, baseline 0.1543197614, candidate 0.1652529998. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=143, baseline 0.04671957021, candidate 0.04795181507. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=143, baseline 0.1543197614, candidate 0.1652529998. Score -0.010933238417255. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25728

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22728](../../question_series/browse/machine_enrichment.md#phase-22728) · [Earlier phase 22728](../../question_series/browse/machine_enrichment.md#phase-22728) (four_fail) · Follow [25729](#phase-25729) / [25730](#phase-25730)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.099374964238675 | 29 | Cross-fitted calibration. N=1656, baseline 0.1998087813, candidate 0.1004338171. |
| Evaluation Brier loss | pass | 0.093548098418284 | 43 | Evaluation. N=1674, baseline 0.1949846068, candidate 0.1014365084. |
| Evaluation squared angular loss | pass | 0.24708242229035 | 43 | Evaluation angular loss. N=1674, baseline 0.498776499, candidate 0.2516940767. |
| Weakest evaluation block, Brier loss | pass | 0.08910226761569 | 43 | Four block gains 0.105823, 0.09049462, 0.0891566, 0.08910227. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1998087813, candidate 0.1004338171. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.105823, 0.09049462, 0.0891566, 0.08910227. Score 0.08910226761569. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25729 and 25730. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25729

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25728](#phase-25728) · [Earlier phase 22729](../../question_series/browse/machine_compression.md#phase-22729) (four_fail) · Follow [25731](#phase-25731)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.63375796178344 | 628 | Clue absent 0/879, present 398/628; direction +1. |
| Evaluation rate difference | pass | 0.62600321027287 | 623 | Clue absent 0/908, present 390/623; direction +1. |
| Matched evaluation difference | pass | 0.62600321027287 | 1531 | Matched 1531/1531 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.62439807383628 | 623 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/879, present 398/628; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.62439807383628. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25731. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25730

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25728](#phase-25728) · [Earlier phase 22730](../../question_series/browse/machine_sphere.md#phase-22730) (four_fail) · Follow [25732](#phase-25732)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.75471698113208 | 43 | Clue absent 0/43, present 80/106; direction +1. |
| Evaluation rate difference | pass | 0.69090909090909 | 33 | Clue absent 0/33, present 76/110; direction +1. |
| Matched evaluation difference | pass | 0.68800661703888 | 133 | Matched 133/143 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.66060606060606 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/43, present 80/106; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.66060606060606. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25732. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25731

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25729](#phase-25729) · [Earlier phase 22731](../../question_series/browse/machine_erasure.md#phase-22731) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0040564834835954 | 127 | Ordinary brier. N=1531, baseline 0.1184319278, candidate 0.1143754443. |
| Ordinary midpoint, log loss | pass | 0.0080535572060069 | 127 | Ordinary log. N=1531, baseline 0.3789510027, candidate 0.3708974455. |
| Sphere midpoint, Brier loss | pass | 0.0040937431062845 | 127 | Sphere brier. N=1531, baseline 0.1121579867, candidate 0.1080642436. |
| Sphere midpoint, log loss | pass | 0.0072587657266803 | 127 | Sphere log. N=1531, baseline 0.3436319255, candidate 0.3363731597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1531, baseline 0.1184319278, candidate 0.1143754443. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1531, baseline 0.3436319255, candidate 0.3363731597. Score 0.0072587657266803. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25732

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25730](#phase-25730) · [Earlier phase 22732](../../question_series/browse/machine_overlap.md#phase-22732) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011002009129064 | 13 | Ordinary brier. N=143, baseline 0.1832558993, candidate 0.1821556984. |
| Ordinary midpoint, log loss | pass | 0.0023382354587274 | 13 | Ordinary log. N=143, baseline 0.5532626814, candidate 0.5509244459. |
| Sphere midpoint, Brier loss | pass | 0.00056690081674732 | 13 | Sphere brier. N=143, baseline 0.1749566391, candidate 0.1743897383. |
| Sphere midpoint, log loss | pass | 0.00030902023316104 | 13 | Sphere log. N=143, baseline 0.5304706814, candidate 0.5301616611. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=143, baseline 0.1832558993, candidate 0.1821556984. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=143, baseline 0.5304706814, candidate 0.5301616611. Score 0.00030902023316104. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25733

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22733](../../question_series/browse/machine_enrichment.md#phase-22733) · [Earlier phase 22733](../../question_series/browse/machine_enrichment.md#phase-22733) (four_fail) · Follow [25734](#phase-25734) / [25735](#phase-25735)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.026045096888008 | 29 | Cross-fitted calibration. N=1656, baseline 0.2072599838, candidate 0.1812148869. |
| Evaluation Brier loss | pass | 0.035465169931574 | 43 | Evaluation. N=1674, baseline 0.2100564907, candidate 0.1745913208. |
| Evaluation squared angular loss | pass | 0.07247649600174 | 43 | Evaluation angular loss. N=1674, baseline 0.518235742, candidate 0.445759246. |
| Weakest evaluation block, Brier loss | pass | 0.019796339001663 | 43 | Four block gains 0.03749907, 0.01979634, 0.04269276, 0.0416905. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2072599838, candidate 0.1812148869. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03749907, 0.01979634, 0.04269276, 0.0416905. Score 0.019796339001663. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25734 and 25735. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25734

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25733](#phase-25733) · [Earlier phase 22734](../../question_series/browse/machine_compression.md#phase-22734) (four_fail) · Follow [25736](#phase-25736)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37878100423472 | 464 | Clue absent 100/464, present 542/912; direction +1. |
| Evaluation rate difference | pass | 0.44307459826036 | 456 | Clue absent 82/456, present 593/952; direction +1. |
| Matched evaluation difference | pass | 0.44359548134362 | 1408 | Matched 1408/1408 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.44088161580422 | 456 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 100/464, present 542/912; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.44088161580422. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25736. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25735

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25733](#phase-25733) · [Earlier phase 22735](../../question_series/browse/machine_sphere.md#phase-22735) (four_pass) · Follow [25737](#phase-25737)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 43 | Clue absent 43/43, present 237/237; direction +1. |
| Evaluation rate difference | fail | 0 | 33 | Clue absent 33/33, present 233/233; direction +1. |
| Matched evaluation difference | fail | 0 | 249 | Matched 249/266 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0042918454935622 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 43/43, present 237/237; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0042918454935622. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25737. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25736

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25734](#phase-25734) · [Earlier phase 22736](../../question_series/browse/machine_erasure.md#phase-22736) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00023183314096603 | 96 | Ordinary brier. N=1408, baseline 0.2208242239, candidate 0.2210560571. |
| Ordinary midpoint, log loss | fail | -0.00039632837821457 | 96 | Ordinary log. N=1408, baseline 0.6333138769, candidate 0.6337102053. |
| Sphere midpoint, Brier loss | fail | -0.00018867326669561 | 96 | Sphere brier. N=1408, baseline 0.2201874661, candidate 0.2203761393. |
| Sphere midpoint, log loss | fail | -0.00029097019566371 | 96 | Sphere log. N=1408, baseline 0.6318989477, candidate 0.6321899178. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1408, baseline 0.2208242239, candidate 0.2210560571. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1408, baseline 0.6318989477, candidate 0.6321899178. Score -0.00029097019566371. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25737

Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25735](#phase-25735) · [Earlier phase 22737](../../question_series/browse/machine_overlap.md#phase-22737) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -1.0747202264222e-06 | 43 | Ordinary brier. N=266, baseline 8.654512756e-06, candidate 9.729232982e-06. |
| Ordinary midpoint, log loss | fail | -0.00029324670970018 | 43 | Ordinary log. N=266, baseline 0.002519013003, candidate 0.002812259712. |
| Sphere midpoint, Brier loss | fail | -1.0913927575533e-06 | 43 | Sphere brier. N=266, baseline 7.093135575e-06, candidate 8.184528332e-06. |
| Sphere midpoint, log loss | fail | -0.00026093824232044 | 43 | Sphere log. N=266, baseline 0.002387326765, candidate 0.002648265008. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=266, baseline 8.654512756e-06, candidate 9.729232982e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [first action merging states]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=266, baseline 0.002387326765, candidate 0.002648265008. Score -0.00026093824232044. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25738

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22738](../../question_series/browse/machine_enrichment.md#phase-22738) · [Earlier phase 22738](../../question_series/browse/machine_enrichment.md#phase-22738) (four_pass) · Follow [25739](#phase-25739) / [25740](#phase-25740)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015362359460112 | 29 | Cross-fitted calibration. N=1656, baseline 0.1886078783, candidate 0.1732455188. |
| Evaluation Brier loss | pass | 0.019995353982149 | 43 | Evaluation. N=1674, baseline 0.1864727531, candidate 0.1664773991. |
| Evaluation squared angular loss | pass | 0.042633625655591 | 43 | Evaluation angular loss. N=1674, baseline 0.4700958345, candidate 0.4274622088. |
| Weakest evaluation block, Brier loss | pass | 0.012842115691604 | 43 | Four block gains 0.02122293, 0.01284212, 0.01939373, 0.02641486. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1886078783, candidate 0.1732455188. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02122293, 0.01284212, 0.01939373, 0.02641486. Score 0.012842115691604. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25739 and 25740. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25739

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25738](#phase-25738) · [Earlier phase 22739](../../question_series/browse/machine_compression.md#phase-22739) (four_fail) · Follow [25741](#phase-25741)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29204476709014 | 464 | Clue absent 251/464, present 227/912; direction -1. |
| Evaluation rate difference | pass | 0.33108506560519 | 456 | Clue absent 253/456, present 213/952; direction -1. |
| Matched evaluation difference | pass | 0.33304559170444 | 1408 | Matched 1408/1408 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32889208314905 | 456 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 251/464, present 227/912; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32889208314905. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25741. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25740

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25738](#phase-25738) · [Earlier phase 22740](../../question_series/browse/machine_sphere.md#phase-22740) (four_pass) · Follow [25742](#phase-25742)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 43 | Clue absent 0/43, present 0/237; direction +1. |
| Evaluation rate difference | fail | 0 | 33 | Clue absent 0/33, present 0/233; direction +1. |
| Matched evaluation difference | fail | 0 | 249 | Matched 249/266 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.03030303030303 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/43, present 0/237; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.03030303030303. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25742. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25741

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25739](#phase-25739) · [Earlier phase 22741](../../question_series/browse/machine_erasure.md#phase-22741) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0047725324484618 | 96 | Ordinary brier. N=1408, baseline 0.2051514219, candidate 0.2003788895. |
| Ordinary midpoint, log loss | pass | 0.010483298771982 | 96 | Ordinary log. N=1408, baseline 0.5994316952, candidate 0.5889483965. |
| Sphere midpoint, Brier loss | pass | 0.0049437808272146 | 96 | Sphere brier. N=1408, baseline 0.2051120244, candidate 0.2001682435. |
| Sphere midpoint, log loss | pass | 0.010974446392602 | 96 | Sphere log. N=1408, baseline 0.5993088351, candidate 0.5883343887. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1408, baseline 0.2051514219, candidate 0.2003788895. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1408, baseline 0.5993088351, candidate 0.5883343887. Score 0.010974446392602. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25742

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25740](#phase-25740) · [Earlier phase 22742](../../question_series/browse/machine_overlap.md#phase-22742) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -1.0747202264225e-06 | 43 | Ordinary brier. N=266, baseline 8.654512756e-06, candidate 9.729232982e-06. |
| Ordinary midpoint, log loss | fail | -0.00029324670970022 | 43 | Ordinary log. N=266, baseline 0.002519013003, candidate 0.002812259712. |
| Sphere midpoint, Brier loss | fail | -1.0913927575532e-06 | 43 | Sphere brier. N=266, baseline 7.093135575e-06, candidate 8.184528332e-06. |
| Sphere midpoint, log loss | fail | -0.00026093824232045 | 43 | Sphere log. N=266, baseline 0.002387326765, candidate 0.002648265008. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=266, baseline 8.654512756e-06, candidate 9.729232982e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [first action merging states]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=266, baseline 0.002387326765, candidate 0.002648265008. Score -0.00026093824232045. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25743

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22743](../../question_series/browse/machine_enrichment.md#phase-22743) · [Earlier phase 22743](../../question_series/browse/machine_enrichment.md#phase-22743) (mixed) · Follow [25744](#phase-25744) / [25745](#phase-25745)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.2216069493865 | 75 | Cross-fitted calibration. N=1656, baseline 0.2216112971, candidate 4.347696805e-06. |
| Evaluation Brier loss | pass | 0.21363038014682 | 110 | Evaluation. N=1674, baseline 0.2136324574, candidate 2.07723085e-06. |
| Evaluation squared angular loss | pass | 0.54103408269515 | 110 | Evaluation angular loss. N=1674, baseline 0.5421753109, candidate 0.00114122823. |
| Weakest evaluation block, Brier loss | pass | 0.20209733946601 | 110 | Four block gains 0.2173681, 0.2264841, 0.2020973, 0.2088844. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2216112971, candidate 4.347696805e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2173681, 0.2264841, 0.2020973, 0.2088844. Score 0.20209733946601. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25744 and 25745. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25744

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25743](#phase-25743) · [Earlier phase 22744](../../question_series/browse/machine_compression.md#phase-22744) (mixed) · Follow [25746](#phase-25746)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 440 | Clue absent 812/812, present 0/440; direction -1. |
| Evaluation rate difference | pass | 1 | 439 | Clue absent 855/855, present 0/439; direction -1. |
| Matched evaluation difference | pass | 1 | 1294 | Matched 1294/1294 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99772209567198 | 439 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 812/812, present 0/440; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99772209567198. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25746. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25745

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25743](#phase-25743) · [Earlier phase 22745](../../question_series/browse/machine_sphere.md#phase-22745) (four_pass) · Follow [25747](#phase-25747)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 110 | Clue absent 110/110, present 0/294; direction -1. |
| Evaluation rate difference | pass | 1 | 86 | Clue absent 86/86, present 0/294; direction -1. |
| Matched evaluation difference | pass | 1 | 380 | Matched 380/380 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.98837209302326 | 86 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 110/110, present 0/294; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.98837209302326. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25747. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25746

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25744](#phase-25744) · [Earlier phase 22746](../../question_series/browse/machine_erasure.md#phase-22746) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00019555387016451 | 118 | Ordinary brier. N=1294, baseline 0.05627463421, candidate 0.05647018808. |
| Ordinary midpoint, log loss | fail | -0.0005251151457511 | 118 | Ordinary log. N=1294, baseline 0.2612149586, candidate 0.2617400737. |
| Sphere midpoint, Brier loss | fail | -0.001200768600385 | 118 | Sphere brier. N=1294, baseline 0.02327759234, candidate 0.02447836094. |
| Sphere midpoint, log loss | fail | -0.0044124979658776 | 118 | Sphere log. N=1294, baseline 0.1562881288, candidate 0.1607006267. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1294, baseline 0.05627463421, candidate 0.05647018808. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1294, baseline 0.1562881288, candidate 0.1607006267. Score -0.0044124979658776. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25747

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25745](#phase-25745) · [Earlier phase 22747](../../question_series/browse/machine_overlap.md#phase-22747) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0005485906080532 | 36 | Ordinary brier. N=380, baseline 0.04486659558, candidate 0.04541518618. |
| Ordinary midpoint, log loss | fail | -0.0015565390308181 | 36 | Ordinary log. N=380, baseline 0.217308432, candidate 0.218864971. |
| Sphere midpoint, Brier loss | fail | -0.0020756870384601 | 36 | Sphere brier. N=380, baseline 0.02181551056, candidate 0.0238911976. |
| Sphere midpoint, log loss | fail | -0.0075342289286503 | 36 | Sphere log. N=380, baseline 0.1391273873, candidate 0.1466616163. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=380, baseline 0.04486659558, candidate 0.04541518618. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=380, baseline 0.1391273873, candidate 0.1466616163. Score -0.0075342289286503. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25748

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22748](../../question_series/browse/machine_enrichment.md#phase-22748) · [Earlier phase 22748](../../question_series/browse/machine_enrichment.md#phase-22748) (four_fail) · Follow [25749](#phase-25749) / [25750](#phase-25750)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.086828669195032 | 75 | Cross-fitted calibration. N=1656, baseline 0.1853135259, candidate 0.09848485669. |
| Evaluation Brier loss | pass | 0.076775333711964 | 110 | Evaluation. N=1674, baseline 0.1744852982, candidate 0.09770996453. |
| Evaluation squared angular loss | pass | 0.20994329449632 | 110 | Evaluation angular loss. N=1674, baseline 0.4544177843, candidate 0.2444744898. |
| Weakest evaluation block, Brier loss | pass | 0.065554633001319 | 110 | Four block gains 0.08848742, 0.08090798, 0.07266743, 0.06555463. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1853135259, candidate 0.09848485669. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.08848742, 0.08090798, 0.07266743, 0.06555463. Score 0.065554633001319. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25749 and 25750. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25749

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25748](#phase-25748) · [Earlier phase 22749](../../question_series/browse/machine_compression.md#phase-22749) (four_fail) · Follow [25751](#phase-25751)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.58863636363636 | 440 | Clue absent 0/812, present 259/440; direction +1. |
| Evaluation rate difference | pass | 0.55808656036446 | 439 | Clue absent 0/855, present 245/439; direction +1. |
| Matched evaluation difference | pass | 0.55808656036446 | 1294 | Matched 1294/1294 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55580865603645 | 439 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/812, present 259/440; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55580865603645. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25751. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25750

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25748](#phase-25748) · [Earlier phase 22750](../../question_series/browse/machine_sphere.md#phase-22750) (four_fail) · Follow [25752](#phase-25752)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.74489795918367 | 110 | Clue absent 0/110, present 219/294; direction +1. |
| Evaluation rate difference | pass | 0.75170068027211 | 86 | Clue absent 0/86, present 221/294; direction +1. |
| Matched evaluation difference | pass | 0.75228105228105 | 380 | Matched 380/380 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.74007277329536 | 86 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/110, present 219/294; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.74007277329536. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25752. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25751

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25749](#phase-25749) · [Earlier phase 22751](../../question_series/browse/machine_erasure.md#phase-22751) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013083197295803 | 104 | Ordinary brier. N=1294, baseline 0.09951657092, candidate 0.09820825119. |
| Ordinary midpoint, log loss | pass | 0.0023353554840475 | 104 | Ordinary log. N=1294, baseline 0.3230284385, candidate 0.320693083. |
| Sphere midpoint, Brier loss | pass | 0.0014393372669091 | 104 | Sphere brier. N=1294, baseline 0.09580132971, candidate 0.09436199245. |
| Sphere midpoint, log loss | pass | 0.0015183937537662 | 104 | Sphere log. N=1294, baseline 0.293920216, candidate 0.2924018223. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1294, baseline 0.09951657092, candidate 0.09820825119. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1294, baseline 0.293920216, candidate 0.2924018223. Score 0.0015183937537662. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25752

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25750](#phase-25750) · [Earlier phase 22752](../../question_series/browse/machine_overlap.md#phase-22752) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0029941997514809 | 21 | Ordinary brier. N=380, baseline 0.1704405068, candidate 0.167446307. |
| Ordinary midpoint, log loss | pass | 0.0071999588053963 | 21 | Ordinary log. N=380, baseline 0.52692636, candidate 0.5197264012. |
| Sphere midpoint, Brier loss | pass | 0.0031860416300784 | 21 | Sphere brier. N=380, baseline 0.1609172027, candidate 0.1577311611. |
| Sphere midpoint, log loss | pass | 0.0073116570717532 | 21 | Sphere log. N=380, baseline 0.5003760547, candidate 0.4930643976. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=380, baseline 0.1704405068, candidate 0.167446307. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=380, baseline 0.5003760547, candidate 0.4930643976. Score 0.0073116570717532. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25753

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22753](../../question_series/browse/machine_enrichment.md#phase-22753) · [Earlier phase 22753](../../question_series/browse/machine_enrichment.md#phase-22753) (four_fail) · Follow [25754](#phase-25754) / [25755](#phase-25755)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.007194170691707 | 75 | Cross-fitted calibration. N=1656, baseline 0.09696402153, candidate 0.08976985084. |
| Evaluation Brier loss | pass | 0.0075197358539755 | 110 | Evaluation. N=1674, baseline 0.08949706595, candidate 0.08197733009. |
| Evaluation squared angular loss | pass | 0.021220312640616 | 110 | Evaluation angular loss. N=1674, baseline 0.2359942213, candidate 0.2147739086. |
| Weakest evaluation block, Brier loss | pass | 0.0010577470293603 | 110 | Four block gains 0.0075171, 0.001057747, 0.01040883, 0.01098577. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.09696402153, candidate 0.08976985084. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0075171, 0.001057747, 0.01040883, 0.01098577. Score 0.0010577470293603. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25754 and 25755. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25754

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25753](#phase-25753) · [Earlier phase 22754](../../question_series/browse/machine_compression.md#phase-22754) (four_fail) · Follow [25756](#phase-25756)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23421974773904 | 397 | Clue absent 33/397, present 172/542; direction +1. |
| Evaluation rate difference | pass | 0.23498950918306 | 403 | Clue absent 29/403, present 159/518; direction +1. |
| Matched evaluation difference | pass | 0.23108384568416 | 921 | Matched 921/921 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23250811960489 | 403 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 33/397, present 172/542; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23250811960489. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25756. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25755

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25753](#phase-25753) · [Earlier phase 22755](../../question_series/browse/machine_sphere.md#phase-22755) (four_pass) · Follow [25757](#phase-25757)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 110 | Clue absent 110/110, present 607/607; direction +1. |
| Evaluation rate difference | fail | 0 | 86 | Clue absent 86/86, present 667/667; direction +1. |
| Matched evaluation difference | fail | 0 | 753 | Matched 753/753 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0014992503748126 | 86 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 110/110, present 607/607; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0014992503748126. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25757. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25756

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25754](#phase-25754) · [Earlier phase 22756](../../question_series/browse/machine_erasure.md#phase-22756) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014141575333236 | 113 | Ordinary brier. N=921, baseline 0.1524764618, candidate 0.1510623043. |
| Ordinary midpoint, log loss | pass | 0.0036393083479048 | 113 | Ordinary log. N=921, baseline 0.4750206578, candidate 0.4713813495. |
| Sphere midpoint, Brier loss | pass | 0.0013895791901624 | 113 | Sphere brier. N=921, baseline 0.1521059592, candidate 0.15071638. |
| Sphere midpoint, log loss | pass | 0.0036518736356201 | 113 | Sphere log. N=921, baseline 0.4734606913, candidate 0.4698088177. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=921, baseline 0.1524764618, candidate 0.1510623043. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=921, baseline 0.4734606913, candidate 0.4698088177. Score 0.0036518736356201. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25757

Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25755](#phase-25755) · [Earlier phase 22757](../../question_series/browse/machine_overlap.md#phase-22757) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.9043180869025e-07 | 110 | Ordinary brier. N=753, baseline 1.283110158e-06, candidate 1.092678349e-06. |
| Ordinary midpoint, log loss | fail | -5.3703122541513e-05 | 110 | Ordinary log. N=753, baseline 0.000970284044, candidate 0.001023987167. |
| Sphere midpoint, Brier loss | pass | 4.0658614424182e-08 | 110 | Sphere brier. N=753, baseline 1.055136924e-06, candidate 1.01447831e-06. |
| Sphere midpoint, log loss | fail | -6.993032623926e-05 | 110 | Sphere log. N=753, baseline 0.0009217564717, candidate 0.0009916867979. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=753, baseline 1.283110158e-06, candidate 1.092678349e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=753, baseline 0.0009217564717, candidate 0.0009916867979. Score -6.993032623926e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25758

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22758](../../question_series/browse/machine_enrichment.md#phase-22758) · [Earlier phase 22758](../../question_series/browse/machine_enrichment.md#phase-22758) (four_pass) · Follow [25759](#phase-25759) / [25760](#phase-25760)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0059116679442859 | 75 | Cross-fitted calibration. N=1656, baseline 0.1421859339, candidate 0.136274266. |
| Evaluation Brier loss | pass | 0.0063333902136896 | 110 | Evaluation. N=1674, baseline 0.1375305885, candidate 0.1311971983. |
| Evaluation squared angular loss | pass | 0.013293772888016 | 110 | Evaluation angular loss. N=1674, baseline 0.3396431673, candidate 0.3263493944. |
| Weakest evaluation block, Brier loss | pass | 0.0032364800149488 | 110 | Four block gains 0.006020074, 0.00323648, 0.00492373, 0.01106211. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1421859339, candidate 0.136274266. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.006020074, 0.00323648, 0.00492373, 0.01106211. Score 0.0032364800149488. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25759 and 25760. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25759

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25758](#phase-25758) · [Earlier phase 22759](../../question_series/browse/machine_compression.md#phase-22759) (four_fail) · Follow [25761](#phase-25761)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21342262541013 | 397 | Clue absent 251/397, present 227/542; direction -1. |
| Evaluation rate difference | pass | 0.21659465207852 | 403 | Clue absent 253/403, present 213/518; direction -1. |
| Matched evaluation difference | pass | 0.2140548255652 | 921 | Matched 921/921 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21411326250036 | 403 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 251/397, present 227/542; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21411326250036. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25761. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25760

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25758](#phase-25758) · [Earlier phase 22760](../../question_series/browse/machine_sphere.md#phase-22760) (four_pass) · Follow [25762](#phase-25762)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 110 | Clue absent 0/110, present 0/607; direction +1. |
| Evaluation rate difference | fail | 0 | 86 | Clue absent 0/86, present 0/667; direction +1. |
| Matched evaluation difference | fail | 0 | 753 | Matched 753/753 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.011627906976744 | 86 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/110, present 0/607; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.011627906976744. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25762. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25761

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25759](#phase-25759) · [Earlier phase 22761](../../question_series/browse/machine_erasure.md#phase-22761) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0023472282709358 | 113 | Ordinary brier. N=921, baseline 0.2414248127, candidate 0.2390775844. |
| Ordinary midpoint, log loss | pass | 0.0047537820135216 | 113 | Ordinary log. N=921, baseline 0.6759262386, candidate 0.6711724566. |
| Sphere midpoint, Brier loss | pass | 0.002383436488898 | 113 | Sphere brier. N=921, baseline 0.241388633, candidate 0.2390051965. |
| Sphere midpoint, log loss | pass | 0.0048291492209185 | 113 | Sphere log. N=921, baseline 0.6758526671, candidate 0.6710235178. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=921, baseline 0.2414248127, candidate 0.2390775844. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=921, baseline 0.6758526671, candidate 0.6710235178. Score 0.0048291492209185. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25762

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25760](#phase-25760) · [Earlier phase 22762](../../question_series/browse/machine_overlap.md#phase-22762) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.9043180869024e-07 | 110 | Ordinary brier. N=753, baseline 1.283110158e-06, candidate 1.092678349e-06. |
| Ordinary midpoint, log loss | fail | -5.3703122541522e-05 | 110 | Ordinary log. N=753, baseline 0.000970284044, candidate 0.001023987167. |
| Sphere midpoint, Brier loss | pass | 4.0658614424082e-08 | 110 | Sphere brier. N=753, baseline 1.055136924e-06, candidate 1.01447831e-06. |
| Sphere midpoint, log loss | fail | -6.9930326239332e-05 | 110 | Sphere log. N=753, baseline 0.0009217564717, candidate 0.0009916867979. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=753, baseline 1.283110158e-06, candidate 1.092678349e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=753, baseline 0.0009217564717, candidate 0.0009916867979. Score -6.9930326239332e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25763

Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22763](../../question_series/browse/machine_enrichment.md#phase-22763) · [Earlier phase 22763](../../question_series/browse/machine_enrichment.md#phase-22763) (four_fail) · Follow [25764](#phase-25764) / [25765](#phase-25765)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -3.6849534691547e-05 | 23 | Cross-fitted calibration. N=1656, baseline 0.2284617777, candidate 0.2284986273. |
| Evaluation Brier loss | fail | -0.00068466950865298 | 33 | Evaluation. N=1674, baseline 0.2322064539, candidate 0.2328911234. |
| Evaluation squared angular loss | fail | -0.0011298869528116 | 33 | Evaluation angular loss. N=1674, baseline 0.5736215344, candidate 0.5747514213. |
| Weakest evaluation block, Brier loss | fail | -0.0018648389306464 | 33 | Four block gains -0.001864839, -0.001029194, -0.0004591081, 0.0005622062. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2284617777, candidate 0.2284986273. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the two actions commuting]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001864839, -0.001029194, -0.0004591081, 0.0005622062. Score -0.0018648389306464. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25764 and 25765. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25764

Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25763](#phase-25763) · [Earlier phase 22764](../../question_series/browse/machine_compression.md#phase-22764) (four_fail) · Follow [25766](#phase-25766)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.048062981846975 | 311 | Clue absent 607/1202, present 172/311; direction +1. |
| Evaluation rate difference | fail | -0.023201108912524 | 311 | Clue absent 667/1248, present 159/311; direction +1. |
| Matched evaluation difference | fail | -0.028733136037446 | 1559 | Matched 1559/1559 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.026416542996125 | 311 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 607/1202, present 172/311; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.026416542996125. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25766. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25765

Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25763](#phase-25763) · [Earlier phase 22765](../../question_series/browse/machine_sphere.md#phase-22765) (four_pass) · Follow [25767](#phase-25767)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 33 | Clue absent 110/110, present 33/33; direction +1. |
| Evaluation rate difference | fail | 0 | 29 | Clue absent 86/86, present 29/29; direction +1. |
| Matched evaluation difference | fail | 0 | 89 | Matched 89/115 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.03448275862069 | 29 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 110/110, present 33/33; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.03448275862069. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25767. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25766

Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25764](#phase-25764) · [Earlier phase 22766](../../question_series/browse/machine_erasure.md#phase-22766) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00017179357276864 | 311 | Ordinary brier. N=1559, baseline 0.2496081748, candidate 0.2494363813. |
| Ordinary midpoint, log loss | pass | 0.00034421943426666 | 311 | Ordinary log. N=1559, baseline 0.6923640045, candidate 0.6920197851. |
| Sphere midpoint, Brier loss | pass | 0.00017199589673814 | 311 | Sphere brier. N=1559, baseline 0.2496083782, candidate 0.2494363823. |
| Sphere midpoint, log loss | pass | 0.00034462610013564 | 311 | Sphere log. N=1559, baseline 0.6923644133, candidate 0.6920197872. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1559, baseline 0.2496081748, candidate 0.2494363813. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1559, baseline 0.6923644133, candidate 0.6920197872. Score 0.00034462610013564. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25767

Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25765](#phase-25765) · [Earlier phase 22767](../../question_series/browse/machine_overlap.md#phase-22767) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.2918193889722e-06 | 33 | Ordinary brier. N=115, baseline 3.272800793e-05, candidate 2.843618855e-05. |
| Ordinary midpoint, log loss | pass | 0.00014528730059838 | 33 | Ordinary log. N=115, baseline 0.005291067464, candidate 0.005145780163. |
| Sphere midpoint, Brier loss | pass | 2.514743697902e-06 | 33 | Sphere brier. N=115, baseline 2.844522381e-05, candidate 2.593048011e-05. |
| Sphere midpoint, log loss | pass | 7.4021655354552e-05 | 33 | Sphere log. N=115, baseline 0.005033402468, candidate 0.004959380813. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=115, baseline 3.272800793e-05, candidate 2.843618855e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=115, baseline 0.005033402468, candidate 0.004959380813. Score 7.4021655354552e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25768

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22768](../../question_series/browse/machine_enrichment.md#phase-22768) · [Earlier phase 22768](../../question_series/browse/machine_enrichment.md#phase-22768) (four_pass) · Follow [25769](#phase-25769) / [25770](#phase-25770)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0028891754506279 | 23 | Cross-fitted calibration. N=1656, baseline 0.1975841873, candidate 0.1946950119. |
| Evaluation Brier loss | pass | 0.0030638987549272 | 33 | Evaluation. N=1674, baseline 0.195440603, candidate 0.1923767042. |
| Evaluation squared angular loss | pass | 0.0069266804732689 | 33 | Evaluation angular loss. N=1674, baseline 0.4969308967, candidate 0.4900042162. |
| Weakest evaluation block, Brier loss | pass | 0.0013518495120428 | 33 | Four block gains 0.00135185, 0.003158474, 0.003928242, 0.003758823. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1975841873, candidate 0.1946950119. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the two actions commuting]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.00135185, 0.003158474, 0.003928242, 0.003758823. Score 0.0013518495120428. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25769 and 25770. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25769

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25768](#phase-25768) · [Earlier phase 22769](../../question_series/browse/machine_compression.md#phase-22769) (four_fail) · Follow [25771](#phase-25771)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1426855562273 | 311 | Clue absent 415/1202, present 63/311; direction -1. |
| Evaluation rate difference | pass | 0.14444461620909 | 311 | Clue absent 409/1248, present 57/311; direction -1. |
| Matched evaluation difference | pass | 0.14568463810924 | 1559 | Matched 1559/1559 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14122918212548 | 311 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 415/1202, present 63/311; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14122918212548. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25771. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25770

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25768](#phase-25768) · [Earlier phase 22770](../../question_series/browse/machine_sphere.md#phase-22770) (four_pass) · Follow [25772](#phase-25772)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 33 | Clue absent 0/110, present 0/33; direction +1. |
| Evaluation rate difference | fail | 0 | 29 | Clue absent 0/86, present 0/29; direction +1. |
| Matched evaluation difference | fail | 0 | 89 | Matched 89/115 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.011627906976744 | 29 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/110, present 0/33; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.011627906976744. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25772. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25771

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25769](#phase-25769) · [Earlier phase 22771](../../question_series/browse/machine_erasure.md#phase-22771) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00087773157955967 | 107 | Ordinary brier. N=1559, baseline 0.2074056561, candidate 0.2065279245. |
| Ordinary midpoint, log loss | pass | 0.001926378009261 | 107 | Ordinary log. N=1559, baseline 0.6046773507, candidate 0.6027509726. |
| Sphere midpoint, Brier loss | pass | 0.00085758481002171 | 107 | Sphere brier. N=1559, baseline 0.2073446552, candidate 0.2064870704. |
| Sphere midpoint, log loss | pass | 0.0018893325778278 | 107 | Sphere log. N=1559, baseline 0.6045184764, candidate 0.6026291438. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1559, baseline 0.2074056561, candidate 0.2065279245. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1559, baseline 0.6045184764, candidate 0.6026291438. Score 0.0018893325778278. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25772

Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25770](#phase-25770) · [Earlier phase 22772](../../question_series/browse/machine_overlap.md#phase-22772) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.2918193889728e-06 | 33 | Ordinary brier. N=115, baseline 3.272800793e-05, candidate 2.843618855e-05. |
| Ordinary midpoint, log loss | pass | 0.00014528730059847 | 33 | Ordinary log. N=115, baseline 0.005291067464, candidate 0.005145780163. |
| Sphere midpoint, Brier loss | pass | 2.5147436979015e-06 | 33 | Sphere brier. N=115, baseline 2.844522381e-05, candidate 2.593048011e-05. |
| Sphere midpoint, log loss | pass | 7.4021655354467e-05 | 33 | Sphere log. N=115, baseline 0.005033402468, candidate 0.004959380813. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=115, baseline 3.272800793e-05, candidate 2.843618855e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=115, baseline 0.005033402468, candidate 0.004959380813. Score 7.4021655354467e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
