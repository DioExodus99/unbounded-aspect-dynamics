# Fault-tolerant follow-up questions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 26023

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23023](../../question_series/browse/probes_enrichment.md#phase-23023) · [Earlier phase 23023](../../question_series/browse/probes_enrichment.md#phase-23023) (four_pass) · Follow [26024](#phase-26024) / [26025](#phase-26025)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.017435978880357 | 371 | Cross-fitted calibration. N=4124, baseline 0.1284977707, candidate 0.1110617919. |
| Evaluation Brier loss | pass | 0.016834414833212 | 515 | Evaluation. N=4067, baseline 0.1268288991, candidate 0.1099944843. |
| Evaluation squared angular loss | pass | 0.050673969663788 | 515 | Evaluation angular loss. N=4067, baseline 0.3365436237, candidate 0.2858696541. |
| Weakest evaluation block, Brier loss | pass | 0.014079886119584 | 515 | Four block gains 0.01777538, 0.01925573, 0.01407989, 0.01625895. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1284977707, candidate 0.1110617919. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01777538, 0.01925573, 0.01407989, 0.01625895. Score 0.014079886119584. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26024 and 26025. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26024

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26023](#phase-26023) · [Earlier phase 23024](../../question_series/browse/probes_compression.md#phase-23024) (four_fail) · Follow [26026](#phase-26026)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.30053674203321 | 1524 | Clue absent 65/1524, present 534/1556; direction +1. |
| Evaluation rate difference | pass | 0.29652355920994 | 1516 | Clue absent 74/1548, present 522/1516; direction +1. |
| Matched evaluation difference | pass | 0.29501108501402 | 3064 | Matched 3064/3064 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29586392860308 | 1516 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 65/1524, present 534/1556; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29586392860308. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26026. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26025

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26023](#phase-26023) · [Earlier phase 23025](../../question_series/browse/probes_sphere.md#phase-23025) (four_pass) · Follow [26027](#phase-26027)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.095145631067961 | 515 | Clue absent 0/529, present 49/515; direction +1. |
| Evaluation rate difference | fail | 0.072691552062868 | 494 | Clue absent 0/494, present 37/509; direction +1. |
| Matched evaluation difference | fail | 0.073250355847594 | 1003 | Matched 1003/1003 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.070667260564893 | 494 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/529, present 49/515; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.070667260564893. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 26027. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26026

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26024](#phase-26024) · [Earlier phase 23026](../../question_series/browse/probes_erasure.md#phase-23026) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0018268422454934 | 750 | Ordinary brier. N=3064, baseline 0.1400574148, candidate 0.1382305725. |
| Ordinary midpoint, log loss | pass | 0.0047255230665972 | 750 | Ordinary log. N=3064, baseline 0.4376414899, candidate 0.4329159668. |
| Sphere midpoint, Brier loss | pass | 0.0017809677050319 | 750 | Sphere brier. N=3064, baseline 0.1395225396, candidate 0.1377415719. |
| Sphere midpoint, log loss | pass | 0.0048902908601706 | 750 | Sphere log. N=3064, baseline 0.4343464834, candidate 0.4294561926. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3064, baseline 0.1400574148, candidate 0.1382305725. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3064, baseline 0.4343464834, candidate 0.4294561926. Score 0.0048902908601706. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26027

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26025](#phase-26025) · [Earlier phase 23027](../../question_series/browse/probes_overlap.md#phase-23027) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.001136099511697 | 509 | Ordinary brier. N=1003, baseline 0.03449573119, candidate 0.0356318307. |
| Ordinary midpoint, log loss | fail | -0.014336674556706 | 509 | Ordinary log. N=1003, baseline 0.1442688368, candidate 0.1586055114. |
| Sphere midpoint, Brier loss | fail | -0.0012819414908279 | 509 | Sphere brier. N=1003, baseline 0.03433158887, candidate 0.03561353036. |
| Sphere midpoint, log loss | fail | -0.018456722272592 | 509 | Sphere log. N=1003, baseline 0.1399792903, candidate 0.1584360126. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1003, baseline 0.03449573119, candidate 0.0356318307. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an endpoint probe for zero or seven]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1003, baseline 0.1399792903, candidate 0.1584360126. Score -0.018456722272592. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26028

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23028](../../question_series/browse/probes_enrichment.md#phase-23028) · [Earlier phase 23028](../../question_series/browse/probes_enrichment.md#phase-23028) (four_pass) · Follow [26029](#phase-26029) / [26030](#phase-26030)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030110058455071 | 379 | Cross-fitted calibration. N=4124, baseline 0.1897788857, candidate 0.1596688273. |
| Evaluation Brier loss | pass | 0.035402899626626 | 509 | Evaluation. N=4067, baseline 0.1923252904, candidate 0.1569223907. |
| Evaluation squared angular loss | pass | 0.085522422502346 | 509 | Evaluation angular loss. N=4067, baseline 0.4860492448, candidate 0.4005268223. |
| Weakest evaluation block, Brier loss | pass | 0.029140781380297 | 509 | Four block gains 0.03845484, 0.04110068, 0.03325859, 0.02914078. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1897788857, candidate 0.1596688273. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03845484, 0.04110068, 0.03325859, 0.02914078. Score 0.029140781380297. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26029 and 26030. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26029

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26028](#phase-26028) · [Earlier phase 23029](../../question_series/browse/probes_compression.md#phase-23029) (four_fail) · Follow [26031](#phase-26031)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.38643016830472 | 1510 | Clue absent 209/1510, present 824/1570; direction +1. |
| Evaluation rate difference | pass | 0.41751331131688 | 1502 | Clue absent 211/1562, present 830/1502; direction +1. |
| Matched evaluation difference | pass | 0.41607132315252 | 3064 | Matched 3064/3064 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.41684753235549 | 1502 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 209/1510, present 824/1570; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.41684753235549. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26031. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26030

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26028](#phase-26028) · [Earlier phase 23030](../../question_series/browse/probes_sphere.md#phase-23030) (four_pass) · Follow [26032](#phase-26032)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1981308411215 | 509 | Clue absent 0/509, present 106/535; direction +1. |
| Evaluation rate difference | pass | 0.21676891615542 | 489 | Clue absent 0/514, present 106/489; direction +1. |
| Matched evaluation difference | pass | 0.22545144913566 | 1003 | Matched 1003/1003 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21472392638037 | 489 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/509, present 106/535; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21472392638037. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26032. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26031

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26029](#phase-26029) · [Earlier phase 23031](../../question_series/browse/probes_erasure.md#phase-23031) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.024793159577366 | 743 | Ordinary brier. N=3064, baseline 0.1934096788, candidate 0.1686165192. |
| Ordinary midpoint, log loss | pass | 0.058008931360248 | 743 | Ordinary log. N=3064, baseline 0.5702992275, candidate 0.5122902961. |
| Sphere midpoint, Brier loss | pass | 0.029360429737558 | 743 | Sphere brier. N=3064, baseline 0.1928166648, candidate 0.163456235. |
| Sphere midpoint, log loss | pass | 0.077460328017511 | 743 | Sphere log. N=3064, baseline 0.5685218819, candidate 0.4910615539. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3064, baseline 0.1934096788, candidate 0.1686165192. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3064, baseline 0.5685218819, candidate 0.4910615539. Score 0.077460328017511. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26032

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26030](#phase-26030) · [Earlier phase 23032](../../question_series/browse/probes_overlap.md#phase-23032) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.016075942323262 | 244 | Ordinary brier. N=1003, baseline 0.08628430325, candidate 0.07020836093. |
| Ordinary midpoint, log loss | pass | 0.062996236968717 | 244 | Ordinary log. N=1003, baseline 0.2895415756, candidate 0.2265453387. |
| Sphere midpoint, Brier loss | pass | 0.015040335001886 | 244 | Sphere brier. N=1003, baseline 0.08565294002, candidate 0.07061260502. |
| Sphere midpoint, log loss | pass | 0.063263672402429 | 244 | Sphere log. N=1003, baseline 0.2796894422, candidate 0.2164257698. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1003, baseline 0.08628430325, candidate 0.07020836093. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1003, baseline 0.2796894422, candidate 0.2164257698. Score 0.063263672402429. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26033

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23033](../../question_series/browse/probes_enrichment.md#phase-23033) · [Earlier phase 23033](../../question_series/browse/probes_enrichment.md#phase-23033) (four_pass) · Follow [26034](#phase-26034) / [26035](#phase-26035)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.016276839408627 | 349 | Cross-fitted calibration. N=4124, baseline 0.1310760008, candidate 0.1147991614. |
| Evaluation Brier loss | pass | 0.015429237462079 | 495 | Evaluation. N=4067, baseline 0.1299344546, candidate 0.1145052172. |
| Evaluation squared angular loss | pass | 0.048430848537842 | 495 | Evaluation angular loss. N=4067, baseline 0.3459221415, candidate 0.2974912929. |
| Weakest evaluation block, Brier loss | pass | 0.013445105013776 | 495 | Four block gains 0.01685784, 0.01575294, 0.01344511, 0.01565432. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1310760008, candidate 0.1147991614. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01685784, 0.01575294, 0.01344511, 0.01565432. Score 0.013445105013776. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26034 and 26035. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26034

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26033](#phase-26033) · [Earlier phase 23034](../../question_series/browse/probes_compression.md#phase-23034) (four_fail) · Follow [26036](#phase-26036)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28192661159218 | 1530 | Clue absent 56/1530, present 502/1576; direction +1. |
| Evaluation rate difference | pass | 0.27602877019219 | 1496 | Clue absent 65/1542, present 476/1496; direction +1. |
| Matched evaluation difference | pass | 0.2785093309759 | 3038 | Matched 3038/3038 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27536032099433 | 1496 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 56/1530, present 502/1576; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27536032099433. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26036. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26035

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26033](#phase-26033) · [Earlier phase 23035](../../question_series/browse/probes_sphere.md#phase-23035) (four_pass) · Follow [26037](#phase-26037)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14642795063445 | 495 | Clue absent 9/523, present 81/495; direction +1. |
| Evaluation rate difference | pass | 0.13889981096408 | 500 | Clue absent 9/500, present 83/529; direction +1. |
| Matched evaluation difference | pass | 0.13756288692378 | 1029 | Matched 1029/1029 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13689981096408 | 500 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 9/523, present 81/495; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13689981096408. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26037. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26036

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26034](#phase-26034) · [Earlier phase 23036](../../question_series/browse/probes_erasure.md#phase-23036) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.010164769268582 | 751 | Ordinary brier. N=3038, baseline 0.1318885221, candidate 0.1217237528. |
| Ordinary midpoint, log loss | pass | 0.027988528085971 | 751 | Ordinary log. N=3038, baseline 0.4172379911, candidate 0.389249463. |
| Sphere midpoint, Brier loss | pass | 0.010382023203404 | 751 | Sphere brier. N=3038, baseline 0.1313864476, candidate 0.1210044244. |
| Sphere midpoint, log loss | pass | 0.033527696164185 | 751 | Sphere log. N=3038, baseline 0.4138692897, candidate 0.3803415935. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3038, baseline 0.1318885221, candidate 0.1217237528. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3038, baseline 0.4138692897, candidate 0.3803415935. Score 0.033527696164185. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26037

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26035](#phase-26035) · [Earlier phase 23037](../../question_series/browse/probes_overlap.md#phase-23037) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0047513200099015 | 244 | Ordinary brier. N=1029, baseline 0.07767857202, candidate 0.07292725201. |
| Ordinary midpoint, log loss | pass | 0.021239764038297 | 244 | Ordinary log. N=1029, baseline 0.2772151818, candidate 0.2559754178. |
| Sphere midpoint, Brier loss | pass | 0.0045089008265076 | 244 | Sphere brier. N=1029, baseline 0.07755975493, candidate 0.0730508541. |
| Sphere midpoint, log loss | pass | 0.022293663139943 | 244 | Sphere log. N=1029, baseline 0.2754990381, candidate 0.2532053749. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1029, baseline 0.07767857202, candidate 0.07292725201. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1029, baseline 0.2754990381, candidate 0.2532053749. Score 0.022293663139943. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26038

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23038](../../question_series/browse/probes_enrichment.md#phase-23038) · [Earlier phase 23038](../../question_series/browse/probes_enrichment.md#phase-23038) (four_pass) · Follow [26039](#phase-26039) / [26040](#phase-26040)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030183275891349 | 363 | Cross-fitted calibration. N=4124, baseline 0.188817794, candidate 0.1586345181. |
| Evaluation Brier loss | pass | 0.030635645919195 | 509 | Evaluation. N=4067, baseline 0.1902399211, candidate 0.1596042751. |
| Evaluation squared angular loss | pass | 0.073648407170333 | 509 | Evaluation angular loss. N=4067, baseline 0.4801266584, candidate 0.4064782512. |
| Weakest evaluation block, Brier loss | pass | 0.026473130540792 | 509 | Four block gains 0.0395782, 0.02664947, 0.02647313, 0.02991988. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.188817794, candidate 0.1586345181. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0395782, 0.02664947, 0.02647313, 0.02991988. Score 0.026473130540792. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26039 and 26040. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26039

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26038](#phase-26038) · [Earlier phase 23039](../../question_series/browse/probes_compression.md#phase-23039) (four_fail) · Follow [26041](#phase-26041)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.38804784181016 | 1530 | Clue absent 230/1576, present 817/1530; direction +1. |
| Evaluation rate difference | pass | 0.39051478391144 | 1496 | Clue absent 222/1496, present 831/1542; direction +1. |
| Matched evaluation difference | pass | 0.39217485920911 | 3038 | Matched 3038/3038 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.38984633471358 | 1496 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 230/1576, present 817/1530; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.38984633471358. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26041. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26040

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26038](#phase-26038) · [Earlier phase 23040](../../question_series/browse/probes_sphere.md#phase-23040) (four_pass) · Follow [26042](#phase-26042)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18074656188605 | 509 | Clue absent 0/509, present 92/509; direction +1. |
| Evaluation rate difference | pass | 0.18252427184466 | 514 | Clue absent 0/514, present 94/515; direction +1. |
| Matched evaluation difference | pass | 0.18918591626048 | 1029 | Matched 1029/1029 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18057874655283 | 514 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/509, present 92/509; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18057874655283. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26042. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26041

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26039](#phase-26039) · [Earlier phase 23041](../../question_series/browse/probes_erasure.md#phase-23041) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.025915380995896 | 751 | Ordinary brier. N=3038, baseline 0.1980595058, candidate 0.1721441248. |
| Ordinary midpoint, log loss | pass | 0.060697868155283 | 751 | Ordinary log. N=3038, baseline 0.5809761846, candidate 0.5202783165. |
| Sphere midpoint, Brier loss | pass | 0.030482663463004 | 751 | Sphere brier. N=3038, baseline 0.1975946493, candidate 0.1671119859. |
| Sphere midpoint, log loss | pass | 0.079929535423549 | 751 | Sphere log. N=3038, baseline 0.5795959958, candidate 0.4996664604. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3038, baseline 0.1980595058, candidate 0.1721441248. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3038, baseline 0.5795959958, candidate 0.4996664604. Score 0.079929535423549. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26042

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26040](#phase-26040) · [Earlier phase 23042](../../question_series/browse/probes_overlap.md#phase-23042) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.012385057694014 | 244 | Ordinary brier. N=1029, baseline 0.0768083145, candidate 0.0644232568. |
| Ordinary midpoint, log loss | pass | 0.053198355681056 | 244 | Ordinary log. N=1029, baseline 0.2655067893, candidate 0.2123084337. |
| Sphere midpoint, Brier loss | pass | 0.01160384526376 | 244 | Sphere brier. N=1029, baseline 0.07631194879, candidate 0.06470810353. |
| Sphere midpoint, log loss | pass | 0.053625934336423 | 244 | Sphere log. N=1029, baseline 0.2570084071, candidate 0.2033824727. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1029, baseline 0.0768083145, candidate 0.0644232568. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1029, baseline 0.2570084071, candidate 0.2033824727. Score 0.053625934336423. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26043

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23043](../../question_series/browse/probes_enrichment.md#phase-23043) · [Earlier phase 23043](../../question_series/browse/probes_enrichment.md#phase-23043) (four_pass) · Follow [26044](#phase-26044) / [26045](#phase-26045)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.017590443280604 | 373 | Cross-fitted calibration. N=4124, baseline 0.1290056415, candidate 0.1114151982. |
| Evaluation Brier loss | pass | 0.015426878054316 | 514 | Evaluation. N=4067, baseline 0.1280258758, candidate 0.1125989977. |
| Evaluation squared angular loss | pass | 0.048413492534331 | 514 | Evaluation angular loss. N=4067, baseline 0.340593621, candidate 0.2921801285. |
| Weakest evaluation block, Brier loss | pass | 0.012314857899439 | 514 | Four block gains 0.01749436, 0.01657561, 0.01231486, 0.01533474. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1290056415, candidate 0.1114151982. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01749436, 0.01657561, 0.01231486, 0.01533474. Score 0.012314857899439. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26044 and 26045. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26044

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26043](#phase-26043) · [Earlier phase 23044](../../question_series/browse/probes_compression.md#phase-23044) (four_fail) · Follow [26046](#phase-26046)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.30114617157913 | 1526 | Clue absent 65/1539, present 524/1526; direction +1. |
| Evaluation rate difference | pass | 0.27967171557347 | 1533 | Clue absent 74/1533, present 507/1546; direction +1. |
| Matched evaluation difference | pass | 0.27915616591444 | 3079 | Matched 3079/3079 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27901939985266 | 1533 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 65/1539, present 524/1526; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27901939985266. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26046. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26045

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26043](#phase-26043) · [Earlier phase 23045](../../question_series/browse/probes_sphere.md#phase-23045) (four_pass) · Follow [26047](#phase-26047)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10825688073394 | 514 | Clue absent 0/514, present 59/545; direction +1. |
| Evaluation rate difference | pass | 0.10855949895616 | 479 | Clue absent 0/509, present 52/479; direction +1. |
| Matched evaluation difference | pass | 0.11083996917544 | 988 | Matched 988/988 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10647181628392 | 479 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/514, present 59/545; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10647181628392. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26047. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26046

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26044](#phase-26044) · [Earlier phase 23046](../../question_series/browse/probes_erasure.md#phase-23046) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0038548241265508 | 750 | Ordinary brier. N=3079, baseline 0.1377280813, candidate 0.1338732571. |
| Ordinary midpoint, log loss | pass | 0.0093862204168183 | 750 | Ordinary log. N=3079, baseline 0.4327794061, candidate 0.4233931856. |
| Sphere midpoint, Brier loss | pass | 0.0036382415060452 | 750 | Sphere brier. N=3079, baseline 0.1371962484, candidate 0.1335580069. |
| Sphere midpoint, log loss | pass | 0.0089302135283023 | 750 | Sphere log. N=3079, baseline 0.4295577245, candidate 0.420627511. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3079, baseline 0.1377280813, candidate 0.1338732571. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3079, baseline 0.4295577245, candidate 0.420627511. Score 0.0089302135283023. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26047

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26045](#phase-26045) · [Earlier phase 23047](../../question_series/browse/probes_overlap.md#phase-23047) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00098632962903274 | 255 | Ordinary brier. N=988, baseline 0.047665786, candidate 0.04667945637. |
| Ordinary midpoint, log loss | pass | 0.0057567037817568 | 255 | Ordinary log. N=988, baseline 0.1834403365, candidate 0.1776836327. |
| Sphere midpoint, Brier loss | pass | 0.00085185341958393 | 255 | Sphere brier. N=988, baseline 0.04746761842, candidate 0.046615765. |
| Sphere midpoint, log loss | pass | 0.0045633313100223 | 255 | Sphere log. N=988, baseline 0.1783063087, candidate 0.1737429773. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=988, baseline 0.047665786, candidate 0.04667945637. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=988, baseline 0.1783063087, candidate 0.1737429773. Score 0.0045633313100223. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26048

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23048](../../question_series/browse/probes_enrichment.md#phase-23048) · [Earlier phase 23048](../../question_series/browse/probes_enrichment.md#phase-23048) (four_pass) · Follow [26049](#phase-26049) / [26050](#phase-26050)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030218424632529 | 375 | Cross-fitted calibration. N=4124, baseline 0.1897739323, candidate 0.1595555077. |
| Evaluation Brier loss | pass | 0.035932543522482 | 515 | Evaluation. N=4067, baseline 0.1909792389, candidate 0.1550466954. |
| Evaluation squared angular loss | pass | 0.086117947482308 | 515 | Evaluation angular loss. N=4067, baseline 0.4839605013, candidate 0.3978425538. |
| Weakest evaluation block, Brier loss | pass | 0.029528234505828 | 515 | Four block gains 0.038751, 0.04073914, 0.0350627, 0.02952823. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1897739323, candidate 0.1595555077. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.038751, 0.04073914, 0.0350627, 0.02952823. Score 0.029528234505828. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26049 and 26050. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26049

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26048](#phase-26048) · [Earlier phase 23049](../../question_series/browse/probes_compression.md#phase-23049) (four_fail) · Follow [26051](#phase-26051)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.38698214115338 | 1504 | Clue absent 209/1504, present 821/1561; direction +1. |
| Evaluation rate difference | pass | 0.42466596996178 | 1511 | Clue absent 211/1568, present 845/1511; direction +1. |
| Matched evaluation difference | pass | 0.42278275464463 | 3079 | Matched 3079/3079 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42400415659315 | 1511 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 209/1504, present 821/1561; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42400415659315. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26051. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26050

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26048](#phase-26048) · [Earlier phase 23050](../../question_series/browse/probes_sphere.md#phase-23050) (four_pass) · Follow [26052](#phase-26052)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20036764705882 | 515 | Clue absent 0/515, present 109/544; direction +1. |
| Evaluation rate difference | pass | 0.18958333333333 | 480 | Clue absent 0/508, present 91/480; direction +1. |
| Matched evaluation difference | pass | 0.19782608695652 | 988 | Matched 988/988 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1875 | 480 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/515, present 109/544; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1875. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26052. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26051

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26049](#phase-26049) · [Earlier phase 23051](../../question_series/browse/probes_erasure.md#phase-23051) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.025349537192353 | 749 | Ordinary brier. N=3079, baseline 0.193750598, candidate 0.1684010608. |
| Ordinary midpoint, log loss | pass | 0.058907434392681 | 749 | Ordinary log. N=3079, baseline 0.5710106788, candidate 0.5121032444. |
| Sphere midpoint, Brier loss | pass | 0.029989830755479 | 749 | Sphere brier. N=3079, baseline 0.1931582675, candidate 0.1631684368. |
| Sphere midpoint, log loss | pass | 0.078385808288684 | 749 | Sphere log. N=3079, baseline 0.5692342975, candidate 0.4908484892. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3079, baseline 0.193750598, candidate 0.1684010608. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3079, baseline 0.5692342975, candidate 0.4908484892. Score 0.078385808288684. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26052

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26050](#phase-26050) · [Earlier phase 23052](../../question_series/browse/probes_overlap.md#phase-23052) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.013717533549278 | 255 | Ordinary brier. N=988, baseline 0.07672344751, candidate 0.06300591396. |
| Ordinary midpoint, log loss | pass | 0.056071252157548 | 255 | Ordinary log. N=988, baseline 0.265945036, candidate 0.2098737838. |
| Sphere midpoint, Brier loss | pass | 0.013005238688417 | 255 | Sphere brier. N=988, baseline 0.07597074783, candidate 0.06296550914. |
| Sphere midpoint, log loss | pass | 0.057271807272261 | 255 | Sphere log. N=988, baseline 0.2555038234, candidate 0.1982320161. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=988, baseline 0.07672344751, candidate 0.06300591396. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=988, baseline 0.2555038234, candidate 0.1982320161. Score 0.057271807272261. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26053

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23053](../../question_series/browse/probes_enrichment.md#phase-23053) · [Earlier phase 23053](../../question_series/browse/probes_enrichment.md#phase-23053) (four_pass) · Follow [26054](#phase-26054) / [26055](#phase-26055)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.016126814092369 | 367 | Cross-fitted calibration. N=4124, baseline 0.1316123292, candidate 0.1154855151. |
| Evaluation Brier loss | pass | 0.015150749702195 | 503 | Evaluation. N=4067, baseline 0.1294808905, candidate 0.1143301408. |
| Evaluation squared angular loss | pass | 0.047659681759285 | 503 | Evaluation angular loss. N=4067, baseline 0.3452530611, candidate 0.2975933794. |
| Weakest evaluation block, Brier loss | pass | 0.012912226875682 | 503 | Four block gains 0.01671332, 0.01557911, 0.01291223, 0.01539121. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1316123292, candidate 0.1154855151. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01671332, 0.01557911, 0.01291223, 0.01539121. Score 0.012912226875682. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26054 and 26055. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26054

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26053](#phase-26053) · [Earlier phase 23054](../../question_series/browse/probes_compression.md#phase-23054) (mixed) · Follow [26056](#phase-26056)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27668320926385 | 1550 | Clue absent 58/1550, present 490/1560; direction +1. |
| Evaluation rate difference | pass | 0.27345232880713 | 1512 | Clue absent 70/1522, present 483/1512; direction +1. |
| Matched evaluation difference | pass | 0.27390478779488 | 3034 | Matched 3034/3034 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27279095314575 | 1512 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 58/1550, present 490/1560; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27279095314575. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26056. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26055

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26053](#phase-26053) · [Earlier phase 23055](../../question_series/browse/probes_sphere.md#phase-23055) (four_pass) · Follow [26057](#phase-26057)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16807958511164 | 503 | Clue absent 7/503, present 93/511; direction +1. |
| Evaluation rate difference | pass | 0.14045584045584 | 513 | Clue absent 4/520, present 76/513; direction +1. |
| Matched evaluation difference | pass | 0.14416328695696 | 1033 | Matched 1033/1033 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13850652271705 | 513 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 7/503, present 93/511; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13850652271705. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26057. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26056

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26054](#phase-26054) · [Earlier phase 23056](../../question_series/browse/probes_erasure.md#phase-23056) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.010631571318048 | 765 | Ordinary brier. N=3034, baseline 0.1349624284, candidate 0.1243308571. |
| Ordinary midpoint, log loss | pass | 0.029652824018923 | 765 | Ordinary log. N=3034, baseline 0.4248989715, candidate 0.3952461474. |
| Sphere midpoint, Brier loss | pass | 0.010810819945016 | 765 | Sphere brier. N=3034, baseline 0.1345850154, candidate 0.1237741955. |
| Sphere midpoint, log loss | pass | 0.035196093485728 | 765 | Sphere log. N=3034, baseline 0.4221218457, candidate 0.3869257523. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3034, baseline 0.1349624284, candidate 0.1243308571. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3034, baseline 0.4221218457, candidate 0.3869257523. Score 0.035196093485728. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26057

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26055](#phase-26055) · [Earlier phase 23057](../../question_series/browse/probes_overlap.md#phase-23057) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0037142827105166 | 244 | Ordinary brier. N=1033, baseline 0.06776295053, candidate 0.06404866782. |
| Ordinary midpoint, log loss | pass | 0.015786173119734 | 244 | Ordinary log. N=1033, baseline 0.2488139451, candidate 0.233027772. |
| Sphere midpoint, Brier loss | pass | 0.0036241535357553 | 244 | Sphere brier. N=1033, baseline 0.06738799638, candidate 0.06376384285. |
| Sphere midpoint, log loss | pass | 0.016838910516319 | 244 | Sphere log. N=1033, baseline 0.2449146501, candidate 0.2280757396. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1033, baseline 0.06776295053, candidate 0.06404866782. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1033, baseline 0.2449146501, candidate 0.2280757396. Score 0.016838910516319. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26058

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23058](../../question_series/browse/probes_enrichment.md#phase-23058) · [Earlier phase 23058](../../question_series/browse/probes_enrichment.md#phase-23058) (four_pass) · Follow [26059](#phase-26059) / [26060](#phase-26060)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.029579377753981 | 367 | Cross-fitted calibration. N=4124, baseline 0.1895554844, candidate 0.1599761067. |
| Evaluation Brier loss | pass | 0.031023261642316 | 499 | Evaluation. N=4067, baseline 0.1902936057, candidate 0.159270344. |
| Evaluation squared angular loss | pass | 0.073780399032004 | 499 | Evaluation angular loss. N=4067, baseline 0.480611861, candidate 0.406831462. |
| Weakest evaluation block, Brier loss | pass | 0.02575983091495 | 499 | Four block gains 0.0406406, 0.02707254, 0.02575983, 0.03068075. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1895554844, candidate 0.1599761067. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0406406, 0.02707254, 0.02575983, 0.03068075. Score 0.02575983091495. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26059 and 26060. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26059

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26058](#phase-26058) · [Earlier phase 23059](../../question_series/browse/probes_compression.md#phase-23059) (four_fail) · Follow [26061](#phase-26061)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.3807759119861 | 1540 | Clue absent 230/1570, present 812/1540; direction +1. |
| Evaluation rate difference | pass | 0.39397252749163 | 1502 | Clue absent 222/1502, present 830/1532; direction +1. |
| Matched evaluation difference | pass | 0.395868109784 | 3034 | Matched 3034/3034 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39330674853025 | 1502 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 230/1570, present 812/1540; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39330674853025. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26061. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26060

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26058](#phase-26058) · [Earlier phase 23060](../../question_series/browse/probes_sphere.md#phase-23060) (four_pass) · Follow [26062](#phase-26062)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19438877755511 | 499 | Clue absent 0/515, present 97/499; direction +1. |
| Evaluation rate difference | pass | 0.18095238095238 | 508 | Clue absent 0/508, present 95/525; direction +1. |
| Matched evaluation difference | pass | 0.18414918414918 | 1033 | Matched 1033/1033 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17898387701537 | 508 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/515, present 97/499; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17898387701537. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26062. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26061

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26059](#phase-26059) · [Earlier phase 23061](../../question_series/browse/probes_erasure.md#phase-23061) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.025364275141955 | 765 | Ordinary brier. N=3034, baseline 0.198178756, candidate 0.1728144808. |
| Ordinary midpoint, log loss | pass | 0.059507388059952 | 765 | Ordinary log. N=3034, baseline 0.5811066918, candidate 0.5215993037. |
| Sphere midpoint, Brier loss | pass | 0.029843620147352 | 765 | Sphere brier. N=3034, baseline 0.1977370663, candidate 0.1678934461. |
| Sphere midpoint, log loss | pass | 0.078484236003442 | 765 | Sphere log. N=3034, baseline 0.5797795404, candidate 0.5012953044. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3034, baseline 0.198178756, candidate 0.1728144808. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3034, baseline 0.5797795404, candidate 0.5012953044. Score 0.078484236003442. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26062

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26060](#phase-26060) · [Earlier phase 23062](../../question_series/browse/probes_overlap.md#phase-23062) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.013062055876109 | 244 | Ordinary brier. N=1033, baseline 0.07711899035, candidate 0.06405693447. |
| Ordinary midpoint, log loss | pass | 0.054862719396375 | 244 | Ordinary log. N=1033, baseline 0.2671745385, candidate 0.2123118191. |
| Sphere midpoint, Brier loss | pass | 0.012338948035693 | 244 | Sphere brier. N=1033, baseline 0.07653147894, candidate 0.0641925309. |
| Sphere midpoint, log loss | pass | 0.05580978561585 | 244 | Sphere log. N=1033, baseline 0.2580891057, candidate 0.2022793201. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1033, baseline 0.07711899035, candidate 0.06405693447. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1033, baseline 0.2580891057, candidate 0.2022793201. Score 0.05580978561585. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26063

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23063](../../question_series/browse/probes_enrichment.md#phase-23063) · [Earlier phase 23063](../../question_series/browse/probes_enrichment.md#phase-23063) (four_pass) · Follow [26064](#phase-26064) / [26065](#phase-26065)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.018443044113631 | 352 | Cross-fitted calibration. N=4124, baseline 0.1274186317, candidate 0.1089755876. |
| Evaluation Brier loss | pass | 0.016769119521427 | 501 | Evaluation. N=4067, baseline 0.1266006069, candidate 0.1098314874. |
| Evaluation squared angular loss | pass | 0.050437822416633 | 501 | Evaluation angular loss. N=4067, baseline 0.3331392326, candidate 0.2827014101. |
| Weakest evaluation block, Brier loss | pass | 0.013303391321899 | 501 | Four block gains 0.01809968, 0.01777732, 0.01330339, 0.01784265. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1274186317, candidate 0.1089755876. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01809968, 0.01777732, 0.01330339, 0.01784265. Score 0.013303391321899. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26064 and 26065. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26064

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26063](#phase-26063) · [Earlier phase 23064](../../question_series/browse/probes_compression.md#phase-23064) (four_fail) · Follow [26066](#phase-26066)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31032085319929 | 1551 | Clue absent 65/1551, present 553/1570; direction +1. |
| Evaluation rate difference | pass | 0.29755285742175 | 1502 | Clue absent 74/1521, present 520/1502; direction +1. |
| Matched evaluation difference | pass | 0.29755372269536 | 3023 | Matched 3023/3023 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29688707846037 | 1502 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 65/1551, present 553/1570; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29688707846037. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26066. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26065

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26063](#phase-26063) · [Earlier phase 23065](../../question_series/browse/probes_sphere.md#phase-23065) (four_pass) · Follow [26067](#phase-26067)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.059880239520958 | 501 | Clue absent 0/502, present 30/501; direction +1. |
| Evaluation rate difference | fail | 0.074569789674952 | 521 | Clue absent 0/521, present 39/523; direction +1. |
| Matched evaluation difference | fail | 0.07527280554755 | 1044 | Matched 1044/1044 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.072650403878407 | 521 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/502, present 30/501; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.072650403878407. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 26067. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26066

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26064](#phase-26064) · [Earlier phase 23066](../../question_series/browse/probes_erasure.md#phase-23066) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0039739185149133 | 762 | Ordinary brier. N=3023, baseline 0.1408266434, candidate 0.1368527249. |
| Ordinary midpoint, log loss | pass | 0.0095264193876385 | 762 | Ordinary log. N=3023, baseline 0.4396382823, candidate 0.430111863. |
| Sphere midpoint, Brier loss | pass | 0.0037592016675191 | 762 | Sphere brier. N=3023, baseline 0.1402477797, candidate 0.136488578. |
| Sphere midpoint, log loss | pass | 0.0090992014648817 | 762 | Sphere log. N=3023, baseline 0.4361629638, candidate 0.4270637623. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3023, baseline 0.1408266434, candidate 0.1368527249. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3023, baseline 0.4361629638, candidate 0.4270637623. Score 0.0090992014648817. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26067

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26065](#phase-26065) · [Earlier phase 23067](../../question_series/browse/probes_overlap.md#phase-23067) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00082343377347361 | 494 | Ordinary brier. N=1044, baseline 0.03511482791, candidate 0.03593826168. |
| Ordinary midpoint, log loss | fail | -0.014363067267964 | 494 | Ordinary log. N=1044, baseline 0.14488895, candidate 0.1592520173. |
| Sphere midpoint, Brier loss | fail | -0.00086056705530075 | 494 | Sphere brier. N=1044, baseline 0.03508547001, candidate 0.03594603707. |
| Sphere midpoint, log loss | fail | -0.016632403384759 | 494 | Sphere log. N=1044, baseline 0.1427695064, candidate 0.1594019098. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1044, baseline 0.03511482791, candidate 0.03593826168. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1044, baseline 0.1427695064, candidate 0.1594019098. Score -0.016632403384759. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26068

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23068](../../question_series/browse/probes_enrichment.md#phase-23068) · [Earlier phase 23068](../../question_series/browse/probes_enrichment.md#phase-23068) (four_pass) · Follow [26069](#phase-26069) / [26070](#phase-26070)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.033643593413857 | 352 | Cross-fitted calibration. N=4124, baseline 0.1755525545, candidate 0.1419089611. |
| Evaluation Brier loss | pass | 0.033901922289204 | 501 | Evaluation. N=4067, baseline 0.1751734134, candidate 0.1412714911. |
| Evaluation squared angular loss | pass | 0.076575544529342 | 501 | Evaluation angular loss. N=4067, baseline 0.4340325003, candidate 0.3574569558. |
| Weakest evaluation block, Brier loss | pass | 0.031517572653041 | 501 | Four block gains 0.03547161, 0.03525338, 0.03349828, 0.03151757. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1755525545, candidate 0.1419089611. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03547161, 0.03525338, 0.03349828, 0.03151757. Score 0.031517572653041. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26069 and 26070. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26069

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26068](#phase-26068) · [Earlier phase 23069](../../question_series/browse/probes_compression.md#phase-23069) (four_fail) · Follow [26071](#phase-26071)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.42299933882804 | 1551 | Clue absent 236/1551, present 903/1570; direction +1. |
| Evaluation rate difference | pass | 0.42754521475202 | 1502 | Clue absent 254/1521, present 893/1502; direction +1. |
| Matched evaluation difference | pass | 0.42694730887208 | 3023 | Matched 3023/3023 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42687943579063 | 1502 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 236/1551, present 903/1570; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42687943579063. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26071. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26070

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26068](#phase-26068) · [Earlier phase 23070](../../question_series/browse/probes_sphere.md#phase-23070) (four_pass) · Follow [26072](#phase-26072)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 501 | Clue absent 0/502, present 0/501; direction +1. |
| Evaluation rate difference | fail | 0 | 521 | Clue absent 0/521, present 0/523; direction +1. |
| Matched evaluation difference | fail | 0 | 1044 | Matched 1044/1044 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0019193857965451 | 521 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/502, present 0/501; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0019193857965451. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 26072. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26071

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26069](#phase-26069) · [Earlier phase 23071](../../question_series/browse/probes_erasure.md#phase-23071) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00058292593725737 | 752 | Ordinary brier. N=3023, baseline 0.2016948626, candidate 0.2011119366. |
| Ordinary midpoint, log loss | pass | 0.0010894123066737 | 752 | Ordinary log. N=3023, baseline 0.5899883255, candidate 0.5888989132. |
| Sphere midpoint, Brier loss | pass | 0.00059050527212176 | 752 | Sphere brier. N=3023, baseline 0.2011082913, candidate 0.200517786. |
| Sphere midpoint, log loss | pass | 0.001087037457502 | 752 | Sphere log. N=3023, baseline 0.5883909696, candidate 0.5873039322. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3023, baseline 0.2016948626, candidate 0.2011119366. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3023, baseline 0.5883909696, candidate 0.5873039322. Score 0.001087037457502. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26072

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26070](#phase-26070) · [Earlier phase 23072](../../question_series/browse/probes_overlap.md#phase-23072) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -3.8826065706157e-10 | 494 | Ordinary brier. N=1044, baseline 5.572891645e-07, candidate 5.576774252e-07. |
| Ordinary midpoint, log loss | fail | -2.2343432677348e-07 | 494 | Ordinary log. N=1044, baseline 0.0007467966461, candidate 0.0007470200805. |
| Sphere midpoint, Brier loss | fail | -3.0240008016621e-10 | 494 | Sphere brier. N=1044, baseline 5.25979647e-07, candidate 5.262820471e-07. |
| Sphere midpoint, log loss | fail | -1.8101477231545e-07 | 494 | Sphere log. N=1044, baseline 0.0007255075368, candidate 0.0007256885516. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1044, baseline 5.572891645e-07, candidate 5.576774252e-07. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1044, baseline 0.0007255075368, candidate 0.0007256885516. Score -1.8101477231545e-07. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
