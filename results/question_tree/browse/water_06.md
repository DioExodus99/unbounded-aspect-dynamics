# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23723

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20723](../../question_series/browse/water_enrichment.md#phase-20723) · [Earlier phase 20723](../../question_series/browse/water_enrichment.md#phase-20723) (mixed) · Follow [23724](#phase-23724) / [23725](#phase-23725)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0065588322756443 | 43 | Cross-fitted calibration. N=556, baseline 0.2459802249, candidate 0.2394213926. |
| Evaluation Brier loss | pass | 0.01158671825297 | 62 | Evaluation. N=569, baseline 0.2404656508, candidate 0.2288789325. |
| Evaluation squared angular loss | pass | 0.022938753836666 | 62 | Evaluation angular loss. N=569, baseline 0.5981045178, candidate 0.575165764. |
| Weakest evaluation block, Brier loss | pass | 0.0010404345886071 | 62 | Four block gains 0.02416465, 0.001040435, 0.0144436, 0.01184341. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2459802249, candidate 0.2394213926. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02416465, 0.001040435, 0.0144436, 0.01184341. Score 0.0010404345886071. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23724 and 23725. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23724

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23723](#phase-23723) · [Earlier phase 20724](../../question_series/browse/water_compression.md#phase-20724) (mixed) · Follow [23726](#phase-23726)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17346317711503 | 62 | Clue absent 50/106, present 40/62; direction +1. |
| Evaluation rate difference | pass | 0.34532627865961 | 81 | Clue absent 48/105, present 65/81; direction +1. |
| Matched evaluation difference | pass | 0.35565691714474 | 180 | Matched 180/186 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33298059964727 | 81 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 50/106, present 40/62; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33298059964727. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23726. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23725

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23723](#phase-23723) · [Earlier phase 20725](../../question_series/browse/water_sphere.md#phase-20725) (mixed) · Follow [23727](#phase-23727)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16373587666296 | 167 | Clue absent 116/221, present 115/167; direction +1. |
| Evaluation rate difference | pass | 0.15377000494968 | 174 | Clue absent 112/209, present 120/174; direction +1. |
| Matched evaluation difference | pass | 0.15483551327784 | 383 | Matched 383/383 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1480228785129 | 174 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 116/221, present 115/167; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1480228785129. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23727. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23726

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23724](#phase-23724) · [Earlier phase 20726](../../question_series/browse/water_erasure.md#phase-20726) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00068531068921776 | 31 | Ordinary brier. N=186, baseline 0.230158254, candidate 0.2308435647. |
| Ordinary midpoint, log loss | fail | -0.001355116881715 | 31 | Ordinary log. N=186, baseline 0.6530682787, candidate 0.6544233956. |
| Sphere midpoint, Brier loss | fail | -0.00067230503769852 | 31 | Sphere brier. N=186, baseline 0.2300592455, candidate 0.2307315505. |
| Sphere midpoint, log loss | fail | -0.0013265673558643 | 31 | Sphere log. N=186, baseline 0.6528636887, candidate 0.654190256. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=186, baseline 0.230158254, candidate 0.2308435647. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=186, baseline 0.6528636887, candidate 0.654190256. Score -0.0013265673558643. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23727

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23725](#phase-23725) · [Earlier phase 20727](../../question_series/browse/water_overlap.md#phase-20727) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00072347195832267 | 50 | Ordinary brier. N=383, baseline 0.2343340644, candidate 0.2336105924. |
| Ordinary midpoint, log loss | pass | 0.0015731417619912 | 50 | Ordinary log. N=383, baseline 0.661224149, candidate 0.6596510072. |
| Sphere midpoint, Brier loss | pass | 0.00074601188779308 | 50 | Sphere brier. N=383, baseline 0.2343092259, candidate 0.233563214. |
| Sphere midpoint, log loss | pass | 0.0016235842281137 | 50 | Sphere log. N=383, baseline 0.66116956, candidate 0.6595459758. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=383, baseline 0.2343340644, candidate 0.2336105924. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=383, baseline 0.66116956, candidate 0.6595459758. Score 0.0016235842281137. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23728

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20728](../../question_series/browse/water_enrichment.md#phase-20728) · [Earlier phase 20728](../../question_series/browse/water_enrichment.md#phase-20728) (mixed) · Follow [23729](#phase-23729) / [23730](#phase-23730)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014505200885227 | 43 | Cross-fitted calibration. N=556, baseline 0.250452281, candidate 0.2359470801. |
| Evaluation Brier loss | pass | 0.012905046271917 | 62 | Evaluation. N=569, baseline 0.2477500821, candidate 0.2348450359. |
| Evaluation squared angular loss | pass | 0.02872491004606 | 62 | Evaluation angular loss. N=569, baseline 0.6126494762, candidate 0.5839245662. |
| Weakest evaluation block, Brier loss | pass | 0.0029538056593159 | 62 | Four block gains 0.002953806, 0.02432772, 0.005786153, 0.01302613. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.250452281, candidate 0.2359470801. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002953806, 0.02432772, 0.005786153, 0.01302613. Score 0.0029538056593159. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23729 and 23730. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23729

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23728](#phase-23728) · [Earlier phase 20729](../../question_series/browse/water_compression.md#phase-20729) (four_fail) · Follow [23731](#phase-23731)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23554473524041 | 62 | Clue absent 40/106, present 38/62; direction +1. |
| Evaluation rate difference | pass | 0.11851851851852 | 81 | Clue absent 42/105, present 42/81; direction +1. |
| Matched evaluation difference | pass | 0.13164174425531 | 180 | Matched 180/186 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10617283950617 | 81 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 40/106, present 38/62; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10617283950617. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23731. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23730

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23728](#phase-23728) · [Earlier phase 20730](../../question_series/browse/water_sphere.md#phase-20730) (mixed) · Follow [23732](#phase-23732)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25331237976536 | 167 | Clue absent 79/221, present 102/167; direction +1. |
| Evaluation rate difference | pass | 0.28287411318264 | 174 | Clue absent 67/209, present 105/174; direction +1. |
| Matched evaluation difference | pass | 0.2744583168186 | 383 | Matched 383/383 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27712698674586 | 174 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 79/221, present 102/167; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27712698674586. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23732. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23731

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23729](#phase-23729) · [Earlier phase 20731](../../question_series/browse/water_erasure.md#phase-20731) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0026391921358393 | 31 | Ordinary brier. N=186, baseline 0.2446284349, candidate 0.2472676271. |
| Ordinary midpoint, log loss | fail | -0.0053173673653349 | 31 | Ordinary log. N=186, baseline 0.6823446392, candidate 0.6876620066. |
| Sphere midpoint, Brier loss | fail | -0.0027231869815549 | 31 | Sphere brier. N=186, baseline 0.2446282726, candidate 0.2473514596. |
| Sphere midpoint, log loss | fail | -0.005488780106129 | 31 | Sphere log. N=186, baseline 0.6823440305, candidate 0.6878328106. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=186, baseline 0.2446284349, candidate 0.2472676271. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=186, baseline 0.6823440305, candidate 0.6878328106. Score -0.005488780106129. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23732

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23730](#phase-23730) · [Earlier phase 20732](../../question_series/browse/water_overlap.md#phase-20732) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025305732258962 | 50 | Ordinary brier. N=383, baseline 0.2340913663, candidate 0.231560793. |
| Ordinary midpoint, log loss | pass | 0.0052262156771088 | 50 | Ordinary log. N=383, baseline 0.6610929082, candidate 0.6558666926. |
| Sphere midpoint, Brier loss | pass | 0.0026176557648516 | 50 | Sphere brier. N=383, baseline 0.2340139176, candidate 0.2313962618. |
| Sphere midpoint, log loss | pass | 0.0054101758137532 | 50 | Sphere log. N=383, baseline 0.6609343028, candidate 0.655524127. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=383, baseline 0.2340913663, candidate 0.231560793. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=383, baseline 0.6609343028, candidate 0.655524127. Score 0.0054101758137532. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23733

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20733](../../question_series/browse/water_enrichment.md#phase-20733) · [Earlier phase 20733](../../question_series/browse/water_enrichment.md#phase-20733) (four_fail) · Follow [23734](#phase-23734) / [23735](#phase-23735)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.006447953281193 | 72 | Cross-fitted calibration. N=556, baseline 0.2479278688, candidate 0.2414799156. |
| Evaluation Brier loss | pass | 0.011529546984373 | 106 | Evaluation. N=569, baseline 0.2392648601, candidate 0.2277353132. |
| Evaluation squared angular loss | pass | 0.023165727737371 | 106 | Evaluation angular loss. N=569, baseline 0.5965034573, candidate 0.5733377296. |
| Weakest evaluation block, Brier loss | pass | 0.00074373254640425 | 106 | Four block gains 0.02569005, 0.0007437325, 0.01226719, 0.01243715. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2479278688, candidate 0.2414799156. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02569005, 0.0007437325, 0.01226719, 0.01243715. Score 0.00074373254640425. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23734 and 23735. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23734

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23733](#phase-23733) · [Earlier phase 20734](../../question_series/browse/water_compression.md#phase-20734) (mixed) · Follow [23736](#phase-23736)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14778389719381 | 123 | Clue absent 95/186, present 81/123; direction +1. |
| Evaluation rate difference | pass | 0.17918438041253 | 146 | Clue absent 88/174, present 100/146; direction +1. |
| Matched evaluation difference | pass | 0.18373287671233 | 320 | Matched 320/320 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17233506534404 | 146 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 95/186, present 81/123; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17233506534404. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23736. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23735

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23733](#phase-23733) · [Earlier phase 20735](../../question_series/browse/water_sphere.md#phase-20735) (mixed) · Follow [23737](#phase-23737)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19456710825639 | 106 | Clue absent 71/141, present 74/106; direction +1. |
| Evaluation rate difference | pass | 0.26553079947575 | 109 | Clue absent 72/140, present 85/109; direction +1. |
| Matched evaluation difference | pass | 0.26870826947131 | 249 | Matched 249/249 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25635648754915 | 109 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 71/141, present 74/106; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25635648754915. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23737. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23736

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23734](#phase-23734) · [Earlier phase 20736](../../question_series/browse/water_erasure.md#phase-20736) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0035166446041825 | 60 | Ordinary brier. N=320, baseline 0.2373579665, candidate 0.2338413218. |
| Ordinary midpoint, log loss | pass | 0.008044725307553 | 60 | Ordinary log. N=320, baseline 0.6675036199, candidate 0.6594588946. |
| Sphere midpoint, Brier loss | pass | 0.0038300735724761 | 60 | Sphere brier. N=320, baseline 0.237330299, candidate 0.2335002254. |
| Sphere midpoint, log loss | pass | 0.0087889547584949 | 60 | Sphere log. N=320, baseline 0.6674450282, candidate 0.6586560735. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.2373579665, candidate 0.2338413218. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=320, baseline 0.6674450282, candidate 0.6586560735. Score 0.0087889547584949. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23737

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23735](#phase-23735) · [Earlier phase 20737](../../question_series/browse/water_overlap.md#phase-20737) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0002504017890268 | 50 | Ordinary brier. N=249, baseline 0.2245221887, candidate 0.2242717869. |
| Ordinary midpoint, log loss | pass | 0.0015884529197094 | 50 | Ordinary log. N=249, baseline 0.6409940819, candidate 0.639405629. |
| Sphere midpoint, Brier loss | pass | 0.00063591443763117 | 50 | Sphere brier. N=249, baseline 0.2244150198, candidate 0.2237791053. |
| Sphere midpoint, log loss | pass | 0.0025599841554749 | 50 | Sphere log. N=249, baseline 0.640760083, candidate 0.6382000989. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=249, baseline 0.2245221887, candidate 0.2242717869. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=249, baseline 0.640760083, candidate 0.6382000989. Score 0.0025599841554749. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23738

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20738](../../question_series/browse/water_enrichment.md#phase-20738) · [Earlier phase 20738](../../question_series/browse/water_enrichment.md#phase-20738) (mixed) · Follow [23739](#phase-23739) / [23740](#phase-23740)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.012244635481685 | 72 | Cross-fitted calibration. N=556, baseline 0.255545568, candidate 0.2433009326. |
| Evaluation Brier loss | pass | 0.012509193681155 | 106 | Evaluation. N=569, baseline 0.2479333806, candidate 0.2354241869. |
| Evaluation squared angular loss | pass | 0.027971101446968 | 106 | Evaluation angular loss. N=569, baseline 0.61287013, candidate 0.5848990286. |
| Weakest evaluation block, Brier loss | pass | 0.0024777545206609 | 106 | Four block gains 0.002477755, 0.02366641, 0.005577017, 0.0128052. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.255545568, candidate 0.2433009326. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002477755, 0.02366641, 0.005577017, 0.0128052. Score 0.0024777545206609. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23739 and 23740. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23739

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23738](#phase-23738) · [Earlier phase 20739](../../question_series/browse/water_compression.md#phase-20739) (four_fail) · Follow [23741](#phase-23741)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24141096249672 | 123 | Clue absent 67/186, present 74/123; direction +1. |
| Evaluation rate difference | pass | 0.28774996063612 | 146 | Clue absent 56/174, present 89/146; direction +1. |
| Matched evaluation difference | pass | 0.27505904581956 | 320 | Matched 320/320 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28090064556763 | 146 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 67/186, present 74/123; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28090064556763. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23741. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23740

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23738](#phase-23738) · [Earlier phase 20740](../../question_series/browse/water_sphere.md#phase-20740) (mixed) · Follow [23742](#phase-23742)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25384718319283 | 106 | Clue absent 52/141, present 66/106; direction +1. |
| Evaluation rate difference | pass | 0.15353866317169 | 109 | Clue absent 53/140, present 58/109; direction +1. |
| Matched evaluation difference | pass | 0.15627587512993 | 249 | Matched 249/249 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14436435124509 | 109 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 52/141, present 66/106; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14436435124509. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23742. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23741

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23739](#phase-23739) · [Earlier phase 20741](../../question_series/browse/water_erasure.md#phase-20741) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00054232872085835 | 60 | Ordinary brier. N=320, baseline 0.2343548753, candidate 0.234897204. |
| Ordinary midpoint, log loss | fail | -0.00099243873711685 | 60 | Ordinary log. N=320, baseline 0.6616052419, candidate 0.6625976807. |
| Sphere midpoint, Brier loss | fail | -0.00049303855184321 | 60 | Sphere brier. N=320, baseline 0.2342915777, candidate 0.2347846162. |
| Sphere midpoint, log loss | fail | -0.00088643355812212 | 60 | Sphere log. N=320, baseline 0.6614756643, candidate 0.6623620979. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.2343548753, candidate 0.234897204. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=320, baseline 0.6614756643, candidate 0.6623620979. Score -0.00088643355812212. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23742

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23740](#phase-23740) · [Earlier phase 20742](../../question_series/browse/water_overlap.md#phase-20742) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013612712577073 | 50 | Ordinary brier. N=249, baseline 0.2425418074, candidate 0.2439030786. |
| Ordinary midpoint, log loss | fail | -0.0027959448263659 | 50 | Ordinary log. N=249, baseline 0.6781458372, candidate 0.680941782. |
| Sphere midpoint, Brier loss | fail | -0.0013852311085415 | 50 | Sphere brier. N=249, baseline 0.2425267337, candidate 0.2439119648. |
| Sphere midpoint, log loss | fail | -0.0028463305657326 | 50 | Sphere log. N=249, baseline 0.6781147404, candidate 0.6809610709. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=249, baseline 0.2425418074, candidate 0.2439030786. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=249, baseline 0.6781147404, candidate 0.6809610709. Score -0.0028463305657326. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23743

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20743](../../question_series/browse/water_enrichment.md#phase-20743) · [Earlier phase 20743](../../question_series/browse/water_enrichment.md#phase-20743) (four_fail) · Follow [23744](#phase-23744) / [23745](#phase-23745)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0090528852315722 | 78 | Cross-fitted calibration. N=556, baseline 0.2460080033, candidate 0.2369551181. |
| Evaluation Brier loss | pass | 0.0077598995940199 | 114 | Evaluation. N=569, baseline 0.239681042, candidate 0.2319211424. |
| Evaluation squared angular loss | pass | 0.019082703352508 | 114 | Evaluation angular loss. N=569, baseline 0.5967694007, candidate 0.5776866973. |
| Weakest evaluation block, Brier loss | fail | -0.00042125992914652 | 109 | Four block gains 0.02274877, -0.0004212599, 0.006017782, 0.007353759. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2460080033, candidate 0.2369551181. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02274877, -0.0004212599, 0.006017782, 0.007353759. Score -0.00042125992914652. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23744 and 23745. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23744

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23743](#phase-23743) · [Earlier phase 20744](../../question_series/browse/water_compression.md#phase-20744) (mixed) · Follow [23746](#phase-23746)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.050064316953949 | 115 | Clue absent 90/169, present 67/115; direction +1. |
| Evaluation rate difference | pass | 0.21543247039936 | 132 | Clue absent 75/151, present 94/132; direction +1. |
| Matched evaluation difference | pass | 0.21787867182604 | 283 | Matched 283/283 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2078567128236 | 132 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 90/169, present 67/115; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2078567128236. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23746. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23745

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23743](#phase-23743) · [Earlier phase 20745](../../question_series/browse/water_sphere.md#phase-20745) (mixed) · Follow [23747](#phase-23747)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29091716633356 | 114 | Clue absent 76/158, present 88/114; direction +1. |
| Evaluation rate difference | pass | 0.21836500573595 | 123 | Clue absent 85/163, present 91/123; direction +1. |
| Matched evaluation difference | pass | 0.22533887908452 | 286 | Matched 286/286 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21023492443513 | 123 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 76/158, present 88/114; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21023492443513. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23747. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23746

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23744](#phase-23744) · [Earlier phase 20746](../../question_series/browse/water_erasure.md#phase-20746) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.003814269877372 | 115 | Ordinary brier. N=283, baseline 0.2399136997, candidate 0.2437279696. |
| Ordinary midpoint, log loss | fail | -0.0077194320669791 | 115 | Ordinary log. N=283, baseline 0.6728586005, candidate 0.6805780326. |
| Sphere midpoint, Brier loss | fail | -0.0038165189015172 | 115 | Sphere brier. N=283, baseline 0.2399101637, candidate 0.2437266826. |
| Sphere midpoint, log loss | fail | -0.0077240566373223 | 115 | Sphere log. N=283, baseline 0.6728513886, candidate 0.6805754452. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=283, baseline 0.2399136997, candidate 0.2437279696. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=283, baseline 0.6728513886, candidate 0.6805754452. Score -0.0077240566373223. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23747

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23745](#phase-23745) · [Earlier phase 20747](../../question_series/browse/water_overlap.md#phase-20747) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.013591671369841 | 41 | Ordinary brier. N=286, baseline 0.2264789207, candidate 0.2128872494. |
| Ordinary midpoint, log loss | pass | 0.031722041293652 | 41 | Ordinary log. N=286, baseline 0.6445109683, candidate 0.612788927. |
| Sphere midpoint, Brier loss | pass | 0.014911037144079 | 41 | Sphere brier. N=286, baseline 0.2263468517, candidate 0.2114358146. |
| Sphere midpoint, log loss | pass | 0.035710425261565 | 41 | Sphere log. N=286, baseline 0.6442012458, candidate 0.6084908205. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=286, baseline 0.2264789207, candidate 0.2128872494. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=286, baseline 0.6442012458, candidate 0.6084908205. Score 0.035710425261565. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23748

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20748](../../question_series/browse/water_enrichment.md#phase-20748) · [Earlier phase 20748](../../question_series/browse/water_enrichment.md#phase-20748) (four_fail) · Follow [23749](#phase-23749) / [23750](#phase-23750)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014212710940079 | 78 | Cross-fitted calibration. N=556, baseline 0.2511353594, candidate 0.2369226484. |
| Evaluation Brier loss | pass | 0.01288685687424 | 114 | Evaluation. N=569, baseline 0.2476816922, candidate 0.2347948353. |
| Evaluation squared angular loss | pass | 0.028532309574127 | 114 | Evaluation angular loss. N=569, baseline 0.6123562685, candidate 0.5838239589. |
| Weakest evaluation block, Brier loss | pass | 0.0029033265853141 | 109 | Four block gains 0.002903327, 0.02391083, 0.006928861, 0.01263438. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2511353594, candidate 0.2369226484. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002903327, 0.02391083, 0.006928861, 0.01263438. Score 0.0029033265853141. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23749 and 23750. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23749

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23748](#phase-23748) · [Earlier phase 20749](../../question_series/browse/water_compression.md#phase-20749) (incomplete) · Follow [23751](#phase-23751)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24219192179058 | 115 | Clue absent 59/169, present 68/115; direction +1. |
| Evaluation rate difference | pass | 0.1726871362633 | 132 | Clue absent 54/151, present 70/132; direction +1. |
| Matched evaluation difference | pass | 0.16930769562349 | 283 | Matched 283/283 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16511137868754 | 132 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 59/169, present 68/115; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16511137868754. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23751. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23750

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23748](#phase-23748) · [Earlier phase 20750](../../question_series/browse/water_sphere.md#phase-20750) (mixed) · Follow [23752](#phase-23752)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25183211192538 | 114 | Clue absent 60/158, present 72/114; direction +1. |
| Evaluation rate difference | pass | 0.28859294727917 | 123 | Clue absent 55/163, present 77/123; direction +1. |
| Matched evaluation difference | pass | 0.29396440764037 | 286 | Matched 286/286 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28046286597835 | 123 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 60/158, present 72/114; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28046286597835. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23752. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23751

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23749](#phase-23749) · [Earlier phase 20751](../../question_series/browse/water_erasure.md#phase-20751) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011301434755079 | 53 | Ordinary brier. N=283, baseline 0.2397146373, candidate 0.2385844938. |
| Ordinary midpoint, log loss | pass | 0.0024621245739032 | 53 | Ordinary log. N=283, baseline 0.672375335, candidate 0.6699132104. |
| Sphere midpoint, Brier loss | pass | 0.0011638764222114 | 53 | Sphere brier. N=283, baseline 0.2396905765, candidate 0.2385267. |
| Sphere midpoint, log loss | pass | 0.0025397654179067 | 53 | Sphere log. N=283, baseline 0.6723253147, candidate 0.6697855493. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=283, baseline 0.2397146373, candidate 0.2385844938. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=283, baseline 0.6723253147, candidate 0.6697855493. Score 0.0025397654179067. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23752

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23750](#phase-23750) · [Earlier phase 20752](../../question_series/browse/water_overlap.md#phase-20752) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.013381275041022 | 41 | Ordinary brier. N=286, baseline 0.2353006275, candidate 0.2219193525. |
| Ordinary midpoint, log loss | pass | 0.027861270910985 | 41 | Ordinary log. N=286, baseline 0.6636073457, candidate 0.6357460747. |
| Sphere midpoint, Brier loss | pass | 0.014073490964498 | 41 | Sphere brier. N=286, baseline 0.2352228672, candidate 0.2211493762. |
| Sphere midpoint, log loss | pass | 0.02938650738225 | 41 | Sphere log. N=286, baseline 0.6634493023, candidate 0.6340627949. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=286, baseline 0.2353006275, candidate 0.2219193525. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=286, baseline 0.6634493023, candidate 0.6340627949. Score 0.02938650738225. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23753

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20753](../../question_series/browse/water_enrichment.md#phase-20753) · [Earlier phase 20753](../../question_series/browse/water_enrichment.md#phase-20753) (mixed) · Follow [23754](#phase-23754) / [23755](#phase-23755)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0061383317622339 | 37 | Cross-fitted calibration. N=556, baseline 0.2471821523, candidate 0.2410438205. |
| Evaluation Brier loss | pass | 0.010698853402871 | 57 | Evaluation. N=569, baseline 0.2430840593, candidate 0.2323852059. |
| Evaluation squared angular loss | pass | 0.021372527281289 | 57 | Evaluation angular loss. N=569, baseline 0.6020133589, candidate 0.5806408316. |
| Weakest evaluation block, Brier loss | fail | -0.00020540691915755 | 57 | Four block gains 0.0226771, -0.0002054069, 0.01422641, 0.01121724. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2471821523, candidate 0.2410438205. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0226771, -0.0002054069, 0.01422641, 0.01121724. Score -0.00020540691915755. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23754 and 23755. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23754

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23753](#phase-23753) · [Earlier phase 20754](../../question_series/browse/water_compression.md#phase-20754) (mixed) · Follow [23756](#phase-23756)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19031498380924 | 172 | Clue absent 123/237, present 122/172; direction +1. |
| Evaluation rate difference | pass | 0.20760233918129 | 171 | Clue absent 113/226, present 121/171; direction +1. |
| Matched evaluation difference | pass | 0.21207411228207 | 397 | Matched 397/397 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20175438596491 | 171 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 123/237, present 122/172; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20175438596491. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23756. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23755

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23753](#phase-23753) · [Earlier phase 20755](../../question_series/browse/water_sphere.md#phase-20755) (mixed) · Follow [23757](#phase-23757)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10116959064327 | 57 | Clue absent 43/90, present 33/57; direction +1. |
| Evaluation rate difference | pass | 0.22781385281385 | 84 | Clue absent 47/88, present 64/84; direction +1. |
| Matched evaluation difference | pass | 0.23472179993919 | 172 | Matched 172/172 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21590909090909 | 84 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 43/90, present 33/57; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21590909090909. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23757. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23756

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23754](#phase-23754) · [Earlier phase 20756](../../question_series/browse/water_erasure.md#phase-20756) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.015359237917936 | 74 | Ordinary brier. N=397, baseline 0.2346709637, candidate 0.2193117258. |
| Ordinary midpoint, log loss | pass | 0.034411485735243 | 74 | Ordinary log. N=397, baseline 0.661708988, candidate 0.6272975022. |
| Sphere midpoint, Brier loss | pass | 0.016359409229738 | 74 | Sphere brier. N=397, baseline 0.2346364892, candidate 0.2182770799. |
| Sphere midpoint, log loss | pass | 0.037139056907638 | 74 | Sphere log. N=397, baseline 0.6616304912, candidate 0.6244914343. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=397, baseline 0.2346709637, candidate 0.2193117258. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=397, baseline 0.6616304912, candidate 0.6244914343. Score 0.037139056907638. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23757

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23755](#phase-23755) · [Earlier phase 20757](../../question_series/browse/water_overlap.md#phase-20757) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.022849917820637 | 28 | Ordinary brier. N=172, baseline 0.2390974283, candidate 0.2162475105. |
| Ordinary midpoint, log loss | pass | 0.047828579647255 | 28 | Ordinary log. N=172, baseline 0.671279526, candidate 0.6234509464. |
| Sphere midpoint, Brier loss | pass | 0.024061087950242 | 28 | Sphere brier. N=172, baseline 0.2390790441, candidate 0.2150179562. |
| Sphere midpoint, log loss | pass | 0.050572396385976 | 28 | Sphere log. N=172, baseline 0.6712424247, candidate 0.6206700283. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=172, baseline 0.2390974283, candidate 0.2162475105. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=172, baseline 0.6712424247, candidate 0.6206700283. Score 0.050572396385976. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23758

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20758](../../question_series/browse/water_enrichment.md#phase-20758) · [Earlier phase 20758](../../question_series/browse/water_enrichment.md#phase-20758) (mixed) · Follow [23759](#phase-23759) / [23760](#phase-23760)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.013658319689891 | 37 | Cross-fitted calibration. N=556, baseline 0.2492539823, candidate 0.2355956626. |
| Evaluation Brier loss | pass | 0.011331938861591 | 57 | Evaluation. N=569, baseline 0.2477593558, candidate 0.236427417. |
| Evaluation squared angular loss | pass | 0.026725588643959 | 57 | Evaluation angular loss. N=569, baseline 0.6126336309, candidate 0.5859080423. |
| Weakest evaluation block, Brier loss | pass | 0.0021567424984106 | 57 | Four block gains 0.002156742, 0.02171911, 0.00562417, 0.0110135. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2492539823, candidate 0.2355956626. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002156742, 0.02171911, 0.00562417, 0.0110135. Score 0.0021567424984106. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23759 and 23760. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23759

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23758](#phase-23758) · [Earlier phase 20759](../../question_series/browse/water_compression.md#phase-20759) (mixed) · Follow [23761](#phase-23761)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23015405750172 | 172 | Clue absent 86/237, present 102/172; direction +1. |
| Evaluation rate difference | pass | 0.25436008901309 | 171 | Clue absent 76/226, present 101/171; direction +1. |
| Matched evaluation difference | pass | 0.25206879688752 | 397 | Matched 397/397 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.24851213579672 | 171 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 86/237, present 102/172; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.24851213579672. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23761. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23760

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23758](#phase-23758) · [Earlier phase 20760](../../question_series/browse/water_sphere.md#phase-20760) (mixed) · Follow [23762](#phase-23762)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.3 | 57 | Clue absent 33/90, present 38/57; direction +1. |
| Evaluation rate difference | pass | 0.17261904761905 | 84 | Clue absent 33/88, present 46/84; direction +1. |
| Matched evaluation difference | pass | 0.18689571298267 | 172 | Matched 172/172 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16071428571429 | 84 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 33/90, present 38/57; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16071428571429. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23762. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23761

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23759](#phase-23759) · [Earlier phase 20761](../../question_series/browse/water_erasure.md#phase-20761) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0065616327462787 | 74 | Ordinary brier. N=397, baseline 0.2362252973, candidate 0.2296636645. |
| Ordinary midpoint, log loss | pass | 0.013693855726186 | 74 | Ordinary log. N=397, baseline 0.6653869273, candidate 0.6516930715. |
| Sphere midpoint, Brier loss | pass | 0.0068234564021878 | 74 | Sphere brier. N=397, baseline 0.2361758616, candidate 0.2293524052. |
| Sphere midpoint, log loss | pass | 0.01426686017957 | 74 | Sphere log. N=397, baseline 0.6652856195, candidate 0.6510187594. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=397, baseline 0.2362252973, candidate 0.2296636645. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=397, baseline 0.6652856195, candidate 0.6510187594. Score 0.01426686017957. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23762

Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23760](#phase-23760) · [Earlier phase 20762](../../question_series/browse/water_overlap.md#phase-20762) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0050285358519883 | 28 | Ordinary brier. N=172, baseline 0.2425352567, candidate 0.2375067209. |
| Ordinary midpoint, log loss | pass | 0.010568023423482 | 28 | Ordinary log. N=172, baseline 0.6781469162, candidate 0.6675788927. |
| Sphere midpoint, Brier loss | pass | 0.0052795705973027 | 28 | Sphere brier. N=172, baseline 0.2425415838, candidate 0.2372620132. |
| Sphere midpoint, log loss | pass | 0.011130192794255 | 28 | Sphere log. N=172, baseline 0.6781598364, candidate 0.6670296436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=172, baseline 0.2425352567, candidate 0.2375067209. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=172, baseline 0.6781598364, candidate 0.6670296436. Score 0.011130192794255. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23763

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20763](../../question_series/browse/water_enrichment.md#phase-20763) · [Earlier phase 20763](../../question_series/browse/water_enrichment.md#phase-20763) (mixed) · Follow [23764](#phase-23764) / [23765](#phase-23765)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0060839161715671 | 73 | Cross-fitted calibration. N=556, baseline 0.2465950561, candidate 0.2405111399. |
| Evaluation Brier loss | pass | 0.010636828202245 | 113 | Evaluation. N=569, baseline 0.2395282578, candidate 0.2288914296. |
| Evaluation squared angular loss | pass | 0.021979005841827 | 113 | Evaluation angular loss. N=569, baseline 0.5969325654, candidate 0.5749535596. |
| Weakest evaluation block, Brier loss | fail | -0.00083722319210411 | 109 | Four block gains 0.02297931, -0.0008372232, 0.01467401, 0.01112842. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2465950561, candidate 0.2405111399. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02297931, -0.0008372232, 0.01467401, 0.01112842. Score -0.00083722319210411. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23764 and 23765. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23764

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23763](#phase-23763) · [Earlier phase 20764](../../question_series/browse/water_compression.md#phase-20764) (mixed) · Follow [23766](#phase-23766)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21087975013014 | 113 | Clue absent 83/170, present 79/113; direction +1. |
| Evaluation rate difference | pass | 0.20698129294348 | 127 | Clue absent 80/157, present 91/127; direction +1. |
| Matched evaluation difference | pass | 0.21073082776418 | 284 | Matched 284/284 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19910727719545 | 127 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 83/170, present 79/113; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19910727719545. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23766. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23765

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23763](#phase-23763) · [Earlier phase 20765](../../question_series/browse/water_sphere.md#phase-20765) (mixed) · Follow [23767](#phase-23767)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12650999341094 | 116 | Clue absent 83/157, present 76/116; direction +1. |
| Evaluation rate difference | pass | 0.22482085987261 | 128 | Clue absent 80/157, present 94/128; direction +1. |
| Matched evaluation difference | pass | 0.23160842293907 | 285 | Matched 285/285 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21700835987261 | 128 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 83/157, present 76/116; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21700835987261. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23767. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23766

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23764](#phase-23764) · [Earlier phase 20766](../../question_series/browse/water_erasure.md#phase-20766) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.023127006385496 | 50 | Ordinary brier. N=284, baseline 0.2322080937, candidate 0.2090810873. |
| Ordinary midpoint, log loss | pass | 0.051065389405263 | 50 | Ordinary log. N=284, baseline 0.6568624306, candidate 0.6057970412. |
| Sphere midpoint, Brier loss | pass | 0.025037097644154 | 50 | Sphere brier. N=284, baseline 0.2321266936, candidate 0.207089596. |
| Sphere midpoint, log loss | pass | 0.056254978916009 | 50 | Sphere log. N=284, baseline 0.6566863857, candidate 0.6004314068. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=284, baseline 0.2322080937, candidate 0.2090810873. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=284, baseline 0.6566863857, candidate 0.6004314068. Score 0.056254978916009. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23767

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23765](#phase-23765) · [Earlier phase 20767](../../question_series/browse/water_overlap.md#phase-20767) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.011569270603427 | 53 | Ordinary brier. N=285, baseline 0.2325158891, candidate 0.2209466185. |
| Ordinary midpoint, log loss | pass | 0.025528114661731 | 53 | Ordinary log. N=285, baseline 0.6576024677, candidate 0.632074353. |
| Sphere midpoint, Brier loss | pass | 0.012254900685768 | 53 | Sphere brier. N=285, baseline 0.2324862549, candidate 0.2202313542. |
| Sphere midpoint, log loss | pass | 0.027216856201463 | 53 | Sphere log. N=285, baseline 0.657539314, candidate 0.6303224578. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=285, baseline 0.2325158891, candidate 0.2209466185. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=285, baseline 0.657539314, candidate 0.6303224578. Score 0.027216856201463. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23768

Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20768](../../question_series/browse/water_enrichment.md#phase-20768) · [Earlier phase 20768](../../question_series/browse/water_enrichment.md#phase-20768) (four_fail) · Follow [23769](#phase-23769) / [23770](#phase-23770)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.016026615542282 | 73 | Cross-fitted calibration. N=556, baseline 0.253009968, candidate 0.2369833525. |
| Evaluation Brier loss | pass | 0.01260815950388 | 113 | Evaluation. N=569, baseline 0.2478025133, candidate 0.2351943538. |
| Evaluation squared angular loss | pass | 0.028180677520928 | 113 | Evaluation angular loss. N=569, baseline 0.6126829956, candidate 0.5845023181. |
| Weakest evaluation block, Brier loss | pass | 0.0032352849898592 | 109 | Four block gains 0.003235285, 0.02276174, 0.006496054, 0.0128978. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.253009968, candidate 0.2369833525. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.003235285, 0.02276174, 0.006496054, 0.0128978. Score 0.0032352849898592. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23769 and 23770. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23769

Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23768](#phase-23768) · [Earlier phase 20769](../../question_series/browse/water_compression.md#phase-20769) (mixed) · Follow [23771](#phase-23771)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24294638209266 | 113 | Clue absent 61/170, present 68/113; direction +1. |
| Evaluation rate difference | pass | 0.23085410502031 | 127 | Clue absent 54/157, present 73/127; direction +1. |
| Matched evaluation difference | pass | 0.23282438959836 | 284 | Matched 284/284 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22298008927228 | 127 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 61/170, present 68/113; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22298008927228. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23771. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23770

Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23768](#phase-23768) · [Earlier phase 20770](../../question_series/browse/water_sphere.md#phase-20770) (mixed) · Follow [23772](#phase-23772)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25126290358006 | 116 | Clue absent 58/157, present 72/116; direction +1. |
| Evaluation rate difference | pass | 0.22780652866242 | 128 | Clue absent 55/157, present 74/128; direction +1. |
| Matched evaluation difference | pass | 0.21866039426523 | 285 | Matched 285/285 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21999402866242 | 128 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 58/157, present 72/116; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21999402866242. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23772. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23771

Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23769](#phase-23769) · [Earlier phase 20771](../../question_series/browse/water_erasure.md#phase-20771) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0092561095812027 | 50 | Ordinary brier. N=284, baseline 0.2372522694, candidate 0.2279961598. |
| Ordinary midpoint, log loss | pass | 0.019547835740467 | 50 | Ordinary log. N=284, baseline 0.6674442306, candidate 0.6478963949. |
| Sphere midpoint, Brier loss | pass | 0.0096766425735234 | 50 | Sphere brier. N=284, baseline 0.2372082956, candidate 0.227531653. |
| Sphere midpoint, log loss | pass | 0.02050054924227 | 50 | Sphere log. N=284, baseline 0.66735398, candidate 0.6468534307. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=284, baseline 0.2372522694, candidate 0.2279961598. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=284, baseline 0.66735398, candidate 0.6468534307. Score 0.02050054924227. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23772

Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23770](#phase-23770) · [Earlier phase 20772](../../question_series/browse/water_overlap.md#phase-20772) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0033227907136615 | 53 | Ordinary brier. N=285, baseline 0.2382564171, candidate 0.2349336264. |
| Ordinary midpoint, log loss | pass | 0.0068902215808546 | 53 | Ordinary log. N=285, baseline 0.6695248791, candidate 0.6626346575. |
| Sphere midpoint, Brier loss | pass | 0.0034562167647629 | 53 | Sphere brier. N=285, baseline 0.2382071262, candidate 0.2347509095. |
| Sphere midpoint, log loss | pass | 0.0071768038559077 | 53 | Sphere log. N=285, baseline 0.6694243094, candidate 0.6622475055. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=285, baseline 0.2382564171, candidate 0.2349336264. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=285, baseline 0.6694243094, candidate 0.6622475055. Score 0.0071768038559077. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
