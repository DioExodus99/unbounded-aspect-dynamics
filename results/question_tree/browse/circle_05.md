# Conflicting circular answers · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25473

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22473](../../question_series/browse/circle_enrichment.md#phase-22473) · [Earlier phase 22473](../../question_series/browse/circle_enrichment.md#phase-22473) (incomplete) · Follow [25474](#phase-25474) / [25475](#phase-25475)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -2.6742879585543e-05 | 6 | Cross-fitted calibration. N=162, baseline 0.03087511197, candidate 0.03090185485. |
| Evaluation Brier loss | pass | 0.001971377548527 | 13 | Evaluation. N=189, baseline 0.05454001969, candidate 0.05256864214. |
| Evaluation squared angular loss | pass | 0.0053611601388752 | 13 | Evaluation angular loss. N=189, baseline 0.1425329228, candidate 0.1371717626. |
| Weakest evaluation block, Brier loss | fail | -0.00053386216493453 | 13 | Four block gains 0.002509922, 0.003831982, 0.002362588, -0.0005338622. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.03087511197, candidate 0.03090185485. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002509922, 0.003831982, 0.002362588, -0.0005338622. Score -0.00053386216493453. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25474 and 25475. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 25474

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25473](#phase-25473) · [Earlier phase 22474](../../question_series/browse/circle_compression.md#phase-22474) (incomplete) · Follow [25476](#phase-25476)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.076923076923077 | 9 | Clue absent 1/13, present 0/9; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 4/26, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/26 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/13, present 0/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25476. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 25475

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25473](#phase-25473) · [Earlier phase 22475](../../question_series/browse/circle_sphere.md#phase-22475) (mixed) · Follow [25477](#phase-25477)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.048192771084337 | 57 | Clue absent 4/83, present 0/57; direction -1. |
| Evaluation rate difference | fail | 0.08433734939759 | 80 | Clue absent 7/83, present 0/80; direction -1. |
| Matched evaluation difference | fail | 0.030769230769231 | 143 | Matched 143/163 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.07183734939759 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 4/83, present 0/57; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.07183734939759. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25477. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25476

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25474](#phase-25474) · [Earlier phase 22476](../../question_series/browse/circle_erasure.md#phase-22476) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 26 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 26 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 26 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 26 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25477

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25475](#phase-25475) · [Earlier phase 22477](../../question_series/browse/circle_overlap.md#phase-22477) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0018356067336895 | 9 | Ordinary brier. N=163, baseline 0.04040550659, candidate 0.03856989986. |
| Ordinary midpoint, log loss | pass | 0.008016225722596 | 9 | Ordinary log. N=163, baseline 0.1658027729, candidate 0.1577865472. |
| Sphere midpoint, Brier loss | pass | 0.0014333126003903 | 9 | Sphere brier. N=163, baseline 0.04039964202, candidate 0.03896632942. |
| Sphere midpoint, log loss | pass | 0.0056847351630063 | 9 | Sphere log. N=163, baseline 0.1652494144, candidate 0.1595646792. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=163, baseline 0.04040550659, candidate 0.03856989986. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=163, baseline 0.1652494144, candidate 0.1595646792. Score 0.0056847351630063. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25478

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22478](../../question_series/browse/circle_enrichment.md#phase-22478) · [Earlier phase 22478](../../question_series/browse/circle_enrichment.md#phase-22478) (incomplete) · Follow [25479](#phase-25479) / [25480](#phase-25480)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0039235304634814 | 6 | Cross-fitted calibration. N=162, baseline 0.1531960568, candidate 0.1492725263. |
| Evaluation Brier loss | pass | 0.0091780527744237 | 13 | Evaluation. N=189, baseline 0.134944939, candidate 0.1257668862. |
| Evaluation squared angular loss | pass | 0.028854381724265 | 13 | Evaluation angular loss. N=189, baseline 0.3662453947, candidate 0.337391013. |
| Weakest evaluation block, Brier loss | fail | -0.0048821128449876 | 13 | Four block gains 0.02302314, 0.001491756, -0.004882113, 0.01849343. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1531960568, candidate 0.1492725263. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02302314, 0.001491756, -0.004882113, 0.01849343. Score -0.0048821128449876. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25479 and 25480. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25479

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25478](#phase-25478) · [Earlier phase 22479](../../question_series/browse/circle_compression.md#phase-22479) (incomplete) · Follow [25481](#phase-25481)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.35897435897436 | 9 | Clue absent 9/13, present 3/9; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 15/26, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/26 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 9/13, present 3/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25481. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 25480

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25478](#phase-25478) · [Earlier phase 22480](../../question_series/browse/circle_sphere.md#phase-22480) (four_fail) · Follow [25482](#phase-25482)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11709997886282 | 57 | Clue absent 17/83, present 5/57; direction -1. |
| Evaluation rate difference | pass | 0.26506024096386 | 80 | Clue absent 22/83, present 0/80; direction -1. |
| Matched evaluation difference | pass | 0.18461538461538 | 143 | Matched 143/163 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25256024096386 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 17/83, present 5/57; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25256024096386. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25482. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25481

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25479](#phase-25479) · [Earlier phase 22481](../../question_series/browse/circle_erasure.md#phase-22481) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 26 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 26 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 26 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a neighboring pair 30° apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 26 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25482

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25480](#phase-25480) · [Earlier phase 22482](../../question_series/browse/circle_overlap.md#phase-22482) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 163 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 163 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 163 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 163 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 163 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 163 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25483

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22483](../../question_series/browse/circle_enrichment.md#phase-22483) · [Earlier phase 22483](../../question_series/browse/circle_enrichment.md#phase-22483) (four_fail) · Follow [25484](#phase-25484) / [25485](#phase-25485)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0043262029269996 | 8 | Cross-fitted calibration. N=162, baseline 0.03025922918, candidate 0.02593302626. |
| Evaluation Brier loss | pass | 0.015440728045195 | 13 | Evaluation. N=189, baseline 0.05503830564, candidate 0.0395975776. |
| Evaluation squared angular loss | pass | 0.049966493341825 | 13 | Evaluation angular loss. N=189, baseline 0.1464743593, candidate 0.09650786593. |
| Weakest evaluation block, Brier loss | pass | 0.0043372201885162 | 13 | Four block gains 0.01928275, 0.02372588, 0.01591667, 0.00433722. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.03025922918, candidate 0.02593302626. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01928275, 0.02372588, 0.01591667, 0.00433722. Score 0.0043372201885162. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25484 and 25485. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25484

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25483](#phase-25483) · [Earlier phase 22484](../../question_series/browse/circle_compression.md#phase-22484) (incomplete) · Follow [25486](#phase-25486)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.076923076923077 | 13 | Clue absent 1/13, present 0/77; direction -1. |
| Evaluation rate difference | pass | 0.19047619047619 | 21 | Clue absent 4/21, present 0/70; direction -1. |
| Matched evaluation difference | pass | 0.25 | 79 | Matched 79/91 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14285714285714 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 1/13, present 0/77; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25486. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25485

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25483](#phase-25483) · [Earlier phase 22485](../../question_series/browse/circle_sphere.md#phase-22485) (mixed) · Follow [25487](#phase-25487)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26666666666667 | 15 | Clue absent 4/15, present 0/57; direction -1. |
| Evaluation rate difference | pass | 0.53846153846154 | 13 | Clue absent 7/13, present 0/85; direction -1. |
| Matched evaluation difference | insufficient | — | 8 | Matched 8/98 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.46153846153846 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 4/15, present 0/57; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.46153846153846. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25487. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25486

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25484](#phase-25484) · [Earlier phase 22486](../../question_series/browse/circle_erasure.md#phase-22486) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0032970435329274 | 8 | Ordinary brier. N=91, baseline 0.03950445013, candidate 0.04280149366. |
| Ordinary midpoint, log loss | fail | -0.053186721846377 | 8 | Ordinary log. N=91, baseline 0.1431336581, candidate 0.1963203799. |
| Sphere midpoint, Brier loss | fail | -0.0027195908120178 | 8 | Sphere brier. N=91, baseline 0.0400697069, candidate 0.04278929771. |
| Sphere midpoint, log loss | fail | -0.048106646158797 | 8 | Sphere log. N=91, baseline 0.1480385656, candidate 0.1961452118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=91, baseline 0.03950445013, candidate 0.04280149366. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=91, baseline 0.1480385656, candidate 0.1961452118. Score -0.048106646158797. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25487

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25485](#phase-25485) · [Earlier phase 22487](../../question_series/browse/circle_overlap.md#phase-22487) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 98 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 98 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 98 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 98 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 98 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 98 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25488

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22488](../../question_series/browse/circle_enrichment.md#phase-22488) · [Earlier phase 22488](../../question_series/browse/circle_enrichment.md#phase-22488) (four_pass) · Follow [25489](#phase-25489) / [25490](#phase-25490)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014859764575626 | 8 | Cross-fitted calibration. N=162, baseline 0.1638473535, candidate 0.1489875889. |
| Evaluation Brier loss | pass | 0.0091460520098663 | 13 | Evaluation. N=189, baseline 0.1505781025, candidate 0.1414320505. |
| Evaluation squared angular loss | pass | 0.032896675259852 | 13 | Evaluation angular loss. N=189, baseline 0.397896317, candidate 0.3649996417. |
| Weakest evaluation block, Brier loss | fail | -0.011605442600243 | 13 | Four block gains -0.01160544, 0.006606945, -0.0002161147, 0.03770429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1638473535, candidate 0.1489875889. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.01160544, 0.006606945, -0.0002161147, 0.03770429. Score -0.011605442600243. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25489 and 25490. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25489

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25488](#phase-25488) · [Earlier phase 22489](../../question_series/browse/circle_compression.md#phase-22489) (incomplete) · Follow [25491](#phase-25491)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.4975024975025 | 13 | Clue absent 9/13, present 15/77; direction -1. |
| Evaluation rate difference | pass | 0.24761904761905 | 21 | Clue absent 10/21, present 16/70; direction -1. |
| Matched evaluation difference | pass | 0.30952380952381 | 79 | Matched 79/91 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 9/13, present 15/77; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25491. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25490

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25488](#phase-25488) · [Earlier phase 22490](../../question_series/browse/circle_sphere.md#phase-22490) (mixed) · Follow [25492](#phase-25492)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24561403508772 | 15 | Clue absent 5/15, present 5/57; direction -1. |
| Evaluation rate difference | pass | 0.4027149321267 | 13 | Clue absent 6/13, present 5/85; direction -1. |
| Matched evaluation difference | insufficient | — | 8 | Matched 8/98 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32579185520362 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 5/15, present 5/57; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32579185520362. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25492. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25491

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25489](#phase-25489) · [Earlier phase 22491](../../question_series/browse/circle_erasure.md#phase-22491) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0049482291615349 | 7 | Ordinary brier. N=91, baseline 0.1932209436, candidate 0.1981691727. |
| Ordinary midpoint, log loss | fail | -0.015293469795127 | 7 | Ordinary log. N=91, baseline 0.5732564093, candidate 0.5885498791. |
| Sphere midpoint, Brier loss | fail | -0.005935600888126 | 7 | Sphere brier. N=91, baseline 0.1932179981, candidate 0.199153599. |
| Sphere midpoint, log loss | fail | -0.018994341156986 | 7 | Sphere log. N=91, baseline 0.5732449384, candidate 0.5922392795. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=91, baseline 0.1932209436, candidate 0.1981691727. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=91, baseline 0.5732449384, candidate 0.5922392795. Score -0.018994341156986. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25492

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25490](#phase-25490) · [Earlier phase 22492](../../question_series/browse/circle_overlap.md#phase-22492) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 98 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 98 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 98 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 98 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 98 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 98 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25493

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22493](../../question_series/browse/circle_enrichment.md#phase-22493) · [Earlier phase 22493](../../question_series/browse/circle_enrichment.md#phase-22493) (incomplete) · Follow [25494](#phase-25494) / [25495](#phase-25495)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 189 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 189 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, 0.02023368, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.02023368, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25494 and 25495. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25494

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25493](#phase-25493) · [Earlier phase 22494](../../question_series/browse/circle_compression.md#phase-22494) (incomplete) · Follow [25496](#phase-25496)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 2/3, present 0/8; direction -1. |
| Evaluation rate difference | pass | 0.5 | 6 | Clue absent 3/6, present 0/9; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/15 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33333333333333 | 6 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 3/6, present 0/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25496. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25495

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25493](#phase-25493) · [Earlier phase 22495](../../question_series/browse/circle_sphere.md#phase-22495) (four_fail) · Follow [25497](#phase-25497)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12 | 25 | Clue absent 3/25, present 0/126; direction -1. |
| Evaluation rate difference | pass | 0.28571428571429 | 28 | Clue absent 8/28, present 0/146; direction -1. |
| Matched evaluation difference | pass | 0.3030303030303 | 96 | Matched 96/174 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 3/25, present 0/126; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25497. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25496

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25494](#phase-25494) · [Earlier phase 22496](../../question_series/browse/circle_erasure.md#phase-22496) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 15 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 15 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 15 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 15 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 15 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 15 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25497

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25495](#phase-25495) · [Earlier phase 22497](../../question_series/browse/circle_overlap.md#phase-22497) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 174 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 174 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 174 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 174 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 174 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 174 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25498

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22498](../../question_series/browse/circle_enrichment.md#phase-22498) · [Earlier phase 22498](../../question_series/browse/circle_enrichment.md#phase-22498) (mixed) · Follow [25499](#phase-25499) / [25500](#phase-25500)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 189 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 189 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, 0.009760478, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.009760478, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25499 and 25500. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25499

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25498](#phase-25498) · [Earlier phase 22499](../../question_series/browse/circle_compression.md#phase-22499) (incomplete) · Follow [25501](#phase-25501)

**Conclusion** · Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 1/3, present 1/8; direction -1. |
| Evaluation rate difference | fail | -0.055555555555556 | 6 | Clue absent 3/6, present 5/9; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/15 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.22222222222222 | 6 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 3/6, present 5/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.22222222222222. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25501. |

Ordinary decision code 60. Equivalent UAD sphere point (0.70588235294118, 0.70588235294118, 0.058823529411765).

## Phase 25500

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25498](#phase-25498) · [Earlier phase 22500](../../question_series/browse/circle_sphere.md#phase-22500) (mixed) · Follow [25502](#phase-25502)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.36920634920635 | 25 | Clue absent 13/25, present 19/126; direction -1. |
| Evaluation rate difference | pass | 0.35469667318982 | 28 | Clue absent 13/28, present 16/146; direction -1. |
| Matched evaluation difference | pass | 0.19277389277389 | 96 | Matched 96/174 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.31898238747554 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 13/25, present 19/126; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.31898238747554. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25502. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25501

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25499](#phase-25499) · [Earlier phase 22501](../../question_series/browse/circle_erasure.md#phase-22501) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 15 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 15 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 15 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 15 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 15 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 15 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25502

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25500](#phase-25500) · [Earlier phase 22502](../../question_series/browse/circle_overlap.md#phase-22502) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0084830972649718 | 15 | Ordinary brier. N=174, baseline 0.1280455388, candidate 0.1195624416. |
| Ordinary midpoint, log loss | pass | 0.029372735225269 | 15 | Ordinary log. N=174, baseline 0.4217946686, candidate 0.3924219334. |
| Sphere midpoint, Brier loss | pass | 0.0095812371844675 | 15 | Sphere brier. N=174, baseline 0.1281652062, candidate 0.118583969. |
| Sphere midpoint, log loss | pass | 0.034107400433075 | 15 | Sphere log. N=174, baseline 0.4219128127, candidate 0.3878054122. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=174, baseline 0.1280455388, candidate 0.1195624416. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=174, baseline 0.4219128127, candidate 0.3878054122. Score 0.034107400433075. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25503

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22503](../../question_series/browse/circle_enrichment.md#phase-22503) · [Earlier phase 22503](../../question_series/browse/circle_enrichment.md#phase-22503) (four_pass) · Follow [25504](#phase-25504) / [25505](#phase-25505)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 189 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 189 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25504 and 25505. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25504

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25503](#phase-25503) · [Earlier phase 22504](../../question_series/browse/circle_compression.md#phase-22504) (incomplete) · Follow [25506](#phase-25506)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/26; direction -1. |
| Evaluation rate difference | pass | 0.3 | 8 | Clue absent 4/8, present 4/20; direction -1. |
| Matched evaluation difference | pass | 0.43137254901961 | 20 | Matched 20/28 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.175 | 8 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 4/8, present 4/20; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.175. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25506. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 25505

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25503](#phase-25503) · [Earlier phase 22505](../../question_series/browse/circle_sphere.md#phase-22505) (mixed) · Follow [25507](#phase-25507)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 0/128; direction -1. |
| Evaluation rate difference | pass | 0.3 | 10 | Clue absent 3/10, present 0/151; direction -1. |
| Matched evaluation difference | pass | 0.2962962962963 | 83 | Matched 83/161 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2 | 10 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 3/10, present 0/151; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25507. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 25506

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25504](#phase-25504) · [Earlier phase 22506](../../question_series/browse/circle_erasure.md#phase-22506) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 28 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 28 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 28 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 28 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 28 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 28 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25507

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25505](#phase-25505) · [Earlier phase 22507](../../question_series/browse/circle_overlap.md#phase-22507) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 161 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 161 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 161 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 161 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 161 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 161 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25508

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22508](../../question_series/browse/circle_enrichment.md#phase-22508) · [Earlier phase 22508](../../question_series/browse/circle_enrichment.md#phase-22508) (four_pass) · Follow [25509](#phase-25509) / [25510](#phase-25510)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0022619759041704 | 7 | Cross-fitted calibration. N=162, baseline 0.1555414842, candidate 0.1532795083. |
| Evaluation Brier loss | pass | 0.013464251434808 | 10 | Evaluation. N=189, baseline 0.1449265294, candidate 0.1314622779. |
| Evaluation squared angular loss | pass | 0.035559498293465 | 10 | Evaluation angular loss. N=189, baseline 0.3820342862, candidate 0.3464747879. |
| Weakest evaluation block, Brier loss | pass | 0.0042607537155669 | 10 | Four block gains 0.02702062, 0.004260754, 0.004988054, 0.01891137. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1555414842, candidate 0.1532795083. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02702062, 0.004260754, 0.004988054, 0.01891137. Score 0.0042607537155669. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25509 and 25510. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25509

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25508](#phase-25508) · [Earlier phase 22509](../../question_series/browse/circle_compression.md#phase-22509) (incomplete) · Follow [25511](#phase-25511)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1 | 10 | Clue absent 10/20, present 4/10; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 13/26, present 0/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/28 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 10/20, present 4/10; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25511. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 25510

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25508](#phase-25508) · [Earlier phase 22510](../../question_series/browse/circle_sphere.md#phase-22510) (four_fail) · Follow [25512](#phase-25512)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1390977443609 | 56 | Clue absent 16/76, present 4/56; direction -1. |
| Evaluation rate difference | pass | 0.28915662650602 | 78 | Clue absent 24/83, present 0/78; direction -1. |
| Matched evaluation difference | pass | 0.20588235294118 | 146 | Matched 146/161 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27633611368551 | 78 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 16/76, present 4/56; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27633611368551. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25512. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25511

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25509](#phase-25509) · [Earlier phase 22511](../../question_series/browse/circle_erasure.md#phase-22511) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 28 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 28 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 28 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 28 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 28 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 28 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25512

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25510](#phase-25510) · [Earlier phase 22512](../../question_series/browse/circle_overlap.md#phase-22512) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0039304056819058 | 8 | Ordinary brier. N=161, baseline 0.1182221362, candidate 0.1221525418. |
| Ordinary midpoint, log loss | fail | -0.016059757906905 | 8 | Ordinary log. N=161, baseline 0.3868174199, candidate 0.4028771778. |
| Sphere midpoint, Brier loss | fail | -0.0041305479826522 | 8 | Sphere brier. N=161, baseline 0.1180233285, candidate 0.1221538765. |
| Sphere midpoint, log loss | fail | -0.017145299337319 | 8 | Sphere log. N=161, baseline 0.3856782733, candidate 0.4028235726. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=161, baseline 0.1182221362, candidate 0.1221525418. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=161, baseline 0.3856782733, candidate 0.4028235726. Score -0.017145299337319. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25513

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22513](../../question_series/browse/circle_enrichment.md#phase-22513) · [Earlier phase 22513](../../question_series/browse/circle_enrichment.md#phase-22513) (four_pass) · Follow [25514](#phase-25514) / [25515](#phase-25515)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 189 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 189 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25514 and 25515. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25514

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25513](#phase-25513) · [Earlier phase 22514](../../question_series/browse/circle_compression.md#phase-22514) (incomplete) · Follow [25516](#phase-25516)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/86; direction -1. |
| Evaluation rate difference | pass | 0.52491694352159 | 7 | Clue absent 4/7, present 4/86; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/93 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.38205980066445 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 4/7, present 4/86; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.38205980066445. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25516. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25515

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25513](#phase-25513) · [Earlier phase 22515](../../question_series/browse/circle_sphere.md#phase-22515) (mixed) · Follow [25517](#phase-25517)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 0/68; direction -1. |
| Evaluation rate difference | pass | 0.27272727272727 | 11 | Clue absent 3/11, present 0/85; direction -1. |
| Matched evaluation difference | insufficient | — | 9 | Matched 9/96 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18181818181818 | 11 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 3/11, present 0/85; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18181818181818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25517. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25516

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25514](#phase-25514) · [Earlier phase 22516](../../question_series/browse/circle_erasure.md#phase-22516) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 93 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 93 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 93 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 93 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 93 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an antipodal pair]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 93 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25517

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25515](#phase-25515) · [Earlier phase 22517](../../question_series/browse/circle_overlap.md#phase-22517) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 96 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 96 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 96 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 96 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 96 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 96 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25518

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22518](../../question_series/browse/circle_enrichment.md#phase-22518) · [Earlier phase 22518](../../question_series/browse/circle_enrichment.md#phase-22518) (four_pass) · Follow [25519](#phase-25519) / [25520](#phase-25520)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01303003601866 | 8 | Cross-fitted calibration. N=162, baseline 0.160768326, candidate 0.14773829. |
| Evaluation Brier loss | pass | 0.010646711047151 | 12 | Evaluation. N=189, baseline 0.150707379, candidate 0.1400606679. |
| Evaluation squared angular loss | pass | 0.034076425345397 | 12 | Evaluation angular loss. N=189, baseline 0.3944897153, candidate 0.3604132899. |
| Weakest evaluation block, Brier loss | fail | -0.0082150828381598 | 12 | Four block gains -0.008215083, 0.004210618, 0.003446495, 0.03904409. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.160768326, candidate 0.14773829. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.008215083, 0.004210618, 0.003446495, 0.03904409. Score -0.0082150828381598. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25519 and 25520. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25519

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25518](#phase-25518) · [Earlier phase 22519](../../question_series/browse/circle_compression.md#phase-22519) (incomplete) · Follow [25521](#phase-25521)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.40878378378378 | 16 | Clue absent 10/16, present 16/74; direction -1. |
| Evaluation rate difference | pass | 0.19246031746032 | 21 | Clue absent 9/21, present 17/72; direction -1. |
| Matched evaluation difference | pass | 0.30952380952381 | 79 | Matched 79/93 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14484126984127 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 10/16, present 16/74; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14484126984127. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25521. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25520

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25518](#phase-25518) · [Earlier phase 22520](../../question_series/browse/circle_sphere.md#phase-22520) (four_pass) · Follow [25522](#phase-25522)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26666666666667 | 12 | Clue absent 4/12, present 4/60; direction -1. |
| Evaluation rate difference | pass | 0.4902687673772 | 13 | Clue absent 7/13, present 4/83; direction -1. |
| Matched evaluation difference | pass | 0.4 | 84 | Matched 84/96 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.41334569045412 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 4/12, present 4/60; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.41334569045412. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25522. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25521

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25519](#phase-25519) · [Earlier phase 22521](../../question_series/browse/circle_erasure.md#phase-22521) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 93 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 93 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 93 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 93 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 93 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 93 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25522

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25520](#phase-25520) · [Earlier phase 22522](../../question_series/browse/circle_overlap.md#phase-22522) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 96 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 96 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 96 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 96 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 96 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 96 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).
