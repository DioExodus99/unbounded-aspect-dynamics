# Questions across all future actions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25823

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22823](../../question_series/browse/machine_enrichment.md#phase-22823) · [Earlier phase 22823](../../question_series/browse/machine_enrichment.md#phase-22823) (four_fail) · Follow [25824](#phase-25824) / [25825](#phase-25825)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24387185887038 | 240 | Cross-fitted calibration. N=1656, baseline 0.2438745964, candidate 2.737522571e-06. |
| Evaluation Brier loss | pass | 0.23897788260844 | 337 | Evaluation. N=1674, baseline 0.2389793754, candidate 1.492792714e-06. |
| Evaluation squared angular loss | pass | 0.59389810132732 | 337 | Evaluation angular loss. N=1674, baseline 0.5950911096, candidate 0.001193008268. |
| Weakest evaluation block, Brier loss | pass | 0.23422723835303 | 337 | Four block gains 0.2342272, 0.2413442, 0.2402139, 0.2399982. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2438745964, candidate 2.737522571e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2342272, 0.2413442, 0.2402139, 0.2399982. Score 0.23422723835303. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25824 and 25825. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25824

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25823](#phase-25823) · [Earlier phase 22824](../../question_series/browse/machine_compression.md#phase-22824) (mixed) · Follow [25826](#phase-25826)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 337 | Clue absent 337/337, present 0/364; direction -1. |
| Evaluation rate difference | pass | 1 | 315 | Clue absent 315/315, present 0/374; direction -1. |
| Matched evaluation difference | pass | 1 | 689 | Matched 689/689 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.9968253968254 | 315 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 337/337, present 0/364; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.9968253968254. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25826. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25825

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25823](#phase-25823) · [Earlier phase 22825](../../question_series/browse/machine_sphere.md#phase-22825) (four_pass) · Follow [25827](#phase-25827)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 370 | Clue absent 585/585, present 0/370; direction -1. |
| Evaluation rate difference | pass | 1 | 359 | Clue absent 626/626, present 0/359; direction -1. |
| Matched evaluation difference | pass | 1 | 985 | Matched 985/985 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99721448467967 | 359 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 585/585, present 0/370; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99721448467967. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25827. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25826

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25824](#phase-25824) · [Earlier phase 22826](../../question_series/browse/machine_erasure.md#phase-22826) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00041519949798771 | 64 | Ordinary brier. N=689, baseline 0.06253559715, candidate 0.06295079665. |
| Ordinary midpoint, log loss | fail | -0.0010989719874515 | 64 | Ordinary log. N=689, baseline 0.2876129878, candidate 0.2887119598. |
| Sphere midpoint, Brier loss | fail | -0.001846622711788 | 64 | Sphere brier. N=689, baseline 0.02548748244, candidate 0.02733410515. |
| Sphere midpoint, log loss | fail | -0.0066290162579807 | 64 | Sphere log. N=689, baseline 0.1737738751, candidate 0.1804028914. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=689, baseline 0.06253559715, candidate 0.06295079665. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=689, baseline 0.1737738751, candidate 0.1804028914. Score -0.0066290162579807. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25827

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25825](#phase-25825) · [Earlier phase 22827](../../question_series/browse/machine_overlap.md#phase-22827) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00026034538856343 | 79 | Ordinary brier. N=985, baseline 0.05829670923, candidate 0.05855705462. |
| Ordinary midpoint, log loss | fail | -0.00069652322542668 | 79 | Ordinary log. N=985, baseline 0.2708317518, candidate 0.271528275. |
| Sphere midpoint, Brier loss | fail | -0.0013516546395543 | 79 | Sphere brier. N=985, baseline 0.02390843565, candidate 0.02526009029. |
| Sphere midpoint, log loss | fail | -0.004936480030354 | 79 | Sphere log. N=985, baseline 0.1626114995, candidate 0.1675479796. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=985, baseline 0.05829670923, candidate 0.05855705462. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=985, baseline 0.1626114995, candidate 0.1675479796. Score -0.004936480030354. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25828

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22828](../../question_series/browse/machine_enrichment.md#phase-22828) · [Earlier phase 22828](../../question_series/browse/machine_enrichment.md#phase-22828) (four_pass) · Follow [25829](#phase-25829) / [25830](#phase-25830)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10192186883723 | 240 | Cross-fitted calibration. N=1656, baseline 0.2028825405, candidate 0.1009606716. |
| Evaluation Brier loss | pass | 0.095173368425205 | 337 | Evaluation. N=1674, baseline 0.1962029268, candidate 0.1010295584. |
| Evaluation squared angular loss | pass | 0.25082560812928 | 337 | Evaluation angular loss. N=1674, baseline 0.5022516005, candidate 0.2514259924. |
| Weakest evaluation block, Brier loss | pass | 0.087903587211496 | 337 | Four block gains 0.1029553, 0.09276667, 0.09734808, 0.08790359. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2028825405, candidate 0.1009606716. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1029553, 0.09276667, 0.09734808, 0.08790359. Score 0.087903587211496. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25829 and 25830. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25829

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25828](#phase-25828) · [Earlier phase 22829](../../question_series/browse/machine_compression.md#phase-22829) (four_fail) · Follow [25831](#phase-25831)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.67307692307692 | 337 | Clue absent 0/337, present 245/364; direction +1. |
| Evaluation rate difference | pass | 0.67112299465241 | 315 | Clue absent 0/315, present 251/374; direction +1. |
| Matched evaluation difference | pass | 0.68818681318681 | 689 | Matched 689/689 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.6679483914778 | 315 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/337, present 245/364; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.6679483914778. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25831. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25830

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25828](#phase-25828) · [Earlier phase 22830](../../question_series/browse/machine_sphere.md#phase-22830) (mixed) · Follow [25832](#phase-25832)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.62972972972973 | 370 | Clue absent 0/585, present 233/370; direction +1. |
| Evaluation rate difference | pass | 0.59888579387187 | 359 | Clue absent 0/626, present 215/359; direction +1. |
| Matched evaluation difference | pass | 0.59888579387187 | 985 | Matched 985/985 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.59610027855153 | 359 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/585, present 233/370; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.59610027855153. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25832. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25831

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25829](#phase-25829) · [Earlier phase 22831](../../question_series/browse/machine_erasure.md#phase-22831) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.005958850480951 | 49 | Ordinary brier. N=689, baseline 0.1477954389, candidate 0.1418365884. |
| Ordinary midpoint, log loss | pass | 0.011758829944172 | 49 | Ordinary log. N=689, baseline 0.4605200312, candidate 0.4487612013. |
| Sphere midpoint, Brier loss | pass | 0.0060279253946125 | 49 | Sphere brier. N=689, baseline 0.1389679927, candidate 0.1329400673. |
| Sphere midpoint, log loss | pass | 0.01079489038628 | 49 | Sphere log. N=689, baseline 0.4245123319, candidate 0.4137174415. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=689, baseline 0.1477954389, candidate 0.1418365884. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=689, baseline 0.4245123319, candidate 0.4137174415. Score 0.01079489038628. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25832

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25830](#phase-25830) · [Earlier phase 22832](../../question_series/browse/machine_overlap.md#phase-22832) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025799227075134 | 79 | Ordinary brier. N=985, baseline 0.106671225, candidate 0.1040913023. |
| Ordinary midpoint, log loss | pass | 0.0049491219788952 | 79 | Ordinary log. N=985, baseline 0.347807789, candidate 0.3428586671. |
| Sphere midpoint, Brier loss | pass | 0.0028152409555892 | 79 | Sphere brier. N=985, baseline 0.1011366272, candidate 0.0983213862. |
| Sphere midpoint, log loss | pass | 0.0042439193977826 | 79 | Sphere log. N=985, baseline 0.3140319349, candidate 0.3097880155. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=985, baseline 0.106671225, candidate 0.1040913023. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=985, baseline 0.3140319349, candidate 0.3097880155. Score 0.0042439193977826. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25833

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22833](../../question_series/browse/machine_enrichment.md#phase-22833) · [Earlier phase 22833](../../question_series/browse/machine_enrichment.md#phase-22833) (four_pass) · Follow [25834](#phase-25834) / [25835](#phase-25835)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.022558183803397 | 153 | Cross-fitted calibration. N=1656, baseline 0.2066989652, candidate 0.1841407814. |
| Evaluation Brier loss | pass | 0.03023301147658 | 206 | Evaluation. N=1674, baseline 0.2037916391, candidate 0.1735586277. |
| Evaluation squared angular loss | pass | 0.068584448155846 | 206 | Evaluation angular loss. N=1674, baseline 0.5168991352, candidate 0.4483146871. |
| Weakest evaluation block, Brier loss | pass | 0.016100778258515 | 206 | Four block gains 0.02722968, 0.01610078, 0.04489365, 0.03242718. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2066989652, candidate 0.1841407814. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02722968, 0.01610078, 0.04489365, 0.03242718. Score 0.016100778258515. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25834 and 25835. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25834

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25833](#phase-25833) · [Earlier phase 22834](../../question_series/browse/machine_compression.md#phase-22834) (four_fail) · Follow [25836](#phase-25836)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.35098285988254 | 206 | Clue absent 100/206, present 542/648; direction +1. |
| Evaluation rate difference | pass | 0.41644440493125 | 192 | Clue absent 82/192, present 593/703; direction +1. |
| Matched evaluation difference | pass | 0.41549895459179 | 895 | Matched 895/895 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.41123607159791 | 192 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 100/206, present 542/648; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.41123607159791. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25836. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25835

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25833](#phase-25833) · [Earlier phase 22835](../../question_series/browse/machine_sphere.md#phase-22835) (four_pass) · Follow [25837](#phase-25837)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33019674935843 | 301 | Clue absent 43/301, present 237/501; direction +1. |
| Evaluation rate difference | pass | 0.37229137851544 | 297 | Clue absent 33/297, present 233/482; direction +1. |
| Matched evaluation difference | pass | 0.3619493754189 | 779 | Matched 779/779 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36892437514844 | 297 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 43/301, present 237/501; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36892437514844. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25837. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25836

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25834](#phase-25834) · [Earlier phase 22836](../../question_series/browse/machine_erasure.md#phase-22836) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0022366699984728 | 38 | Ordinary brier. N=895, baseline 0.1659751135, candidate 0.1637384435. |
| Ordinary midpoint, log loss | pass | 0.0055155362391531 | 38 | Ordinary log. N=895, baseline 0.5095408746, candidate 0.5040253383. |
| Sphere midpoint, Brier loss | pass | 0.0023252401969893 | 38 | Sphere brier. N=895, baseline 0.1662434768, candidate 0.1639182366. |
| Sphere midpoint, log loss | pass | 0.0059893367901832 | 38 | Sphere log. N=895, baseline 0.509993755, candidate 0.5040044182. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=895, baseline 0.1659751135, candidate 0.1637384435. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=895, baseline 0.509993755, candidate 0.5040044182. Score 0.0059893367901832. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25837

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25835](#phase-25835) · [Earlier phase 22837](../../question_series/browse/machine_overlap.md#phase-22837) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0022360633280668 | 65 | Ordinary brier. N=779, baseline 0.2024016158, candidate 0.2001655525. |
| Ordinary midpoint, log loss | pass | 0.004703993813609 | 65 | Ordinary log. N=779, baseline 0.5903948933, candidate 0.5856908995. |
| Sphere midpoint, Brier loss | pass | 0.0022584733391443 | 65 | Sphere brier. N=779, baseline 0.2016949446, candidate 0.1994364713. |
| Sphere midpoint, log loss | pass | 0.0048086524184653 | 65 | Sphere log. N=779, baseline 0.5884315716, candidate 0.5836229192. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=779, baseline 0.2024016158, candidate 0.2001655525. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=779, baseline 0.5884315716, candidate 0.5836229192. Score 0.0048086524184653. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25838

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22838](../../question_series/browse/machine_enrichment.md#phase-22838) · [Earlier phase 22838](../../question_series/browse/machine_enrichment.md#phase-22838) (four_fail) · Follow [25839](#phase-25839) / [25840](#phase-25840)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014097176602533 | 153 | Cross-fitted calibration. N=1656, baseline 0.1930905201, candidate 0.1789933435. |
| Evaluation Brier loss | pass | 0.0178139959728 | 206 | Evaluation. N=1674, baseline 0.186876351, candidate 0.1690623551. |
| Evaluation squared angular loss | pass | 0.041903433952019 | 206 | Evaluation angular loss. N=1674, baseline 0.4786379957, candidate 0.4367345618. |
| Weakest evaluation block, Brier loss | pass | 0.010979586043384 | 206 | Four block gains 0.01594093, 0.01097959, 0.02264611, 0.02151559. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1930905201, candidate 0.1789933435. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01594093, 0.01097959, 0.02264611, 0.02151559. Score 0.010979586043384. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25839 and 25840. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25839

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25838](#phase-25838) · [Earlier phase 22839](../../question_series/browse/machine_compression.md#phase-22839) (four_fail) · Follow [25841](#phase-25841)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27415198369891 | 206 | Clue absent 80/206, present 74/648; direction -1. |
| Evaluation rate difference | pass | 0.2905701754386 | 192 | Clue absent 76/192, present 74/703; direction -1. |
| Matched evaluation difference | pass | 0.28880515144818 | 895 | Matched 895/895 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28536184210526 | 192 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 80/206, present 74/648; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28536184210526. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25841. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25840

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25838](#phase-25838) · [Earlier phase 22840](../../question_series/browse/machine_sphere.md#phase-22840) (four_pass) · Follow [25842](#phase-25842)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26271709073547 | 301 | Clue absent 171/301, present 153/501; direction -1. |
| Evaluation rate difference | pass | 0.30757785322101 | 297 | Clue absent 177/297, present 139/482; direction -1. |
| Matched evaluation difference | pass | 0.3152597821023 | 779 | Matched 779/779 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.304210849854 | 297 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 171/301, present 153/501; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.304210849854. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25842. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25841

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25839](#phase-25839) · [Earlier phase 22841](../../question_series/browse/machine_erasure.md#phase-22841) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0026549044884866 | 38 | Ordinary brier. N=895, baseline 0.1293444315, candidate 0.126689527. |
| Ordinary midpoint, log loss | pass | 0.008099576260614 | 38 | Ordinary log. N=895, baseline 0.4205615776, candidate 0.4124620014. |
| Sphere midpoint, Brier loss | pass | 0.0026710676451342 | 38 | Sphere brier. N=895, baseline 0.1295391725, candidate 0.1268681048. |
| Sphere midpoint, log loss | pass | 0.0086252204368664 | 38 | Sphere log. N=895, baseline 0.4208894151, candidate 0.4122641946. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=895, baseline 0.1293444315, candidate 0.126689527. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=895, baseline 0.4208894151, candidate 0.4122641946. Score 0.0086252204368664. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25842

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25840](#phase-25840) · [Earlier phase 22842](../../question_series/browse/machine_overlap.md#phase-22842) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00087492680102719 | 71 | Ordinary brier. N=779, baseline 0.2261321342, candidate 0.2252572074. |
| Ordinary midpoint, log loss | pass | 0.0019895427788422 | 71 | Ordinary log. N=779, baseline 0.6443274516, candidate 0.6423379088. |
| Sphere midpoint, Brier loss | pass | 0.0009476221204042 | 71 | Sphere brier. N=779, baseline 0.226084962, candidate 0.2251373399. |
| Sphere midpoint, log loss | pass | 0.0021495664183149 | 71 | Sphere log. N=779, baseline 0.6442214358, candidate 0.6420718694. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=779, baseline 0.2261321342, candidate 0.2252572074. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=779, baseline 0.6442214358, candidate 0.6420718694. Score 0.0021495664183149. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25843

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22843](../../question_series/browse/machine_enrichment.md#phase-22843) · [Earlier phase 22843](../../question_series/browse/machine_enrichment.md#phase-22843) (mixed) · Follow [25844](#phase-25844) / [25845](#phase-25845)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.23825192742808 | 200 | Cross-fitted calibration. N=1656, baseline 0.2382547641, candidate 2.836716854e-06. |
| Evaluation Brier loss | pass | 0.23199753169979 | 282 | Evaluation. N=1674, baseline 0.2319990501, candidate 1.518429825e-06. |
| Evaluation squared angular loss | pass | 0.57993898353781 | 282 | Evaluation angular loss. N=1674, baseline 0.5811173818, candidate 0.001178398232. |
| Weakest evaluation block, Brier loss | pass | 0.2271650814141 | 282 | Four block gains 0.2306051, 0.2366168, 0.2271651, 0.2335999. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2382547641, candidate 2.836716854e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2306051, 0.2366168, 0.2271651, 0.2335999. Score 0.2271650814141. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25844 and 25845. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25844

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25843](#phase-25843) · [Earlier phase 22844](../../question_series/browse/machine_compression.md#phase-22844) (mixed) · Follow [25846](#phase-25846)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 371 | Clue absent 640/640, present 0/371; direction -1. |
| Evaluation rate difference | pass | 1 | 367 | Clue absent 696/696, present 0/367; direction -1. |
| Matched evaluation difference | pass | 1 | 1063 | Matched 1063/1063 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99727520435967 | 367 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 640/640, present 0/371; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99727520435967. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25846. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25845

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25843](#phase-25843) · [Earlier phase 22845](../../question_series/browse/machine_sphere.md#phase-22845) (four_pass) · Follow [25847](#phase-25847)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 282 | Clue absent 282/282, present 0/363; direction -1. |
| Evaluation rate difference | pass | 1 | 245 | Clue absent 245/245, present 0/366; direction -1. |
| Matched evaluation difference | pass | 1 | 611 | Matched 611/611 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99591836734694 | 245 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 282/282, present 0/363; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99591836734694. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25847. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25846

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25844](#phase-25844) · [Earlier phase 22846](../../question_series/browse/machine_erasure.md#phase-22846) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00023484909693339 | 108 | Ordinary brier. N=1063, baseline 0.0568732081, candidate 0.0571080572. |
| Ordinary midpoint, log loss | fail | -0.00063108726168798 | 108 | Ordinary log. N=1063, baseline 0.2647803097, candidate 0.265411397. |
| Sphere midpoint, Brier loss | fail | -0.0013509810208942 | 108 | Sphere brier. N=1063, baseline 0.02353806724, candidate 0.02488904826. |
| Sphere midpoint, log loss | fail | -0.0049791631764212 | 108 | Sphere log. N=1063, baseline 0.1591086513, candidate 0.1640878145. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1063, baseline 0.0568732081, candidate 0.0571080572. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1063, baseline 0.1591086513, candidate 0.1640878145. Score -0.0049791631764212. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25847

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25845](#phase-25845) · [Earlier phase 22847](../../question_series/browse/machine_overlap.md#phase-22847) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00037596174364789 | 80 | Ordinary brier. N=611, baseline 0.06075855519, candidate 0.06113451693. |
| Ordinary midpoint, log loss | fail | -0.0010060728381593 | 80 | Ordinary log. N=611, baseline 0.2812943827, candidate 0.2823004555. |
| Sphere midpoint, Brier loss | fail | -0.0017230169718785 | 80 | Sphere brier. N=611, baseline 0.02510131814, candidate 0.02682433512. |
| Sphere midpoint, log loss | fail | -0.0062385384976828 | 80 | Sphere log. N=611, baseline 0.1708008305, candidate 0.177039369. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=611, baseline 0.06075855519, candidate 0.06113451693. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=611, baseline 0.1708008305, candidate 0.177039369. Score -0.0062385384976828. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25848

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22848](../../question_series/browse/machine_enrichment.md#phase-22848) · [Earlier phase 22848](../../question_series/browse/machine_enrichment.md#phase-22848) (four_fail) · Follow [25849](#phase-25849) / [25850](#phase-25850)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.099126618673771 | 200 | Cross-fitted calibration. N=1656, baseline 0.1996212921, candidate 0.1004946734. |
| Evaluation Brier loss | pass | 0.091388527145038 | 282 | Evaluation. N=1674, baseline 0.1923153311, candidate 0.1009268039. |
| Evaluation squared angular loss | pass | 0.24167878766645 | 282 | Evaluation angular loss. N=1674, baseline 0.4927087042, candidate 0.2510299165. |
| Weakest evaluation block, Brier loss | pass | 0.083505689170555 | 282 | Four block gains 0.1010653, 0.09105964, 0.09029236, 0.08350569. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1996212921, candidate 0.1004946734. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1010653, 0.09105964, 0.09029236, 0.08350569. Score 0.083505689170555. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25849 and 25850. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25849

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25848](#phase-25848) · [Earlier phase 22849](../../question_series/browse/machine_compression.md#phase-22849) (four_fail) · Follow [25851](#phase-25851)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.61455525606469 | 371 | Clue absent 0/640, present 228/371; direction +1. |
| Evaluation rate difference | pass | 0.59945504087193 | 367 | Clue absent 0/696, present 220/367; direction +1. |
| Matched evaluation difference | pass | 0.59945504087193 | 1063 | Matched 1063/1063 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.59673024523161 | 367 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/640, present 228/371; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.59673024523161. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25851. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25850

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25848](#phase-25848) · [Earlier phase 22850](../../question_series/browse/machine_sphere.md#phase-22850) (mixed) · Follow [25852](#phase-25852)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.68870523415978 | 282 | Clue absent 0/282, present 250/363; direction +1. |
| Evaluation rate difference | pass | 0.67213114754098 | 245 | Clue absent 0/245, present 246/366; direction +1. |
| Matched evaluation difference | pass | 0.67792485366624 | 611 | Matched 611/611 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.66804951488792 | 245 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/282, present 250/363; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.66804951488792. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25852. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25851

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25849](#phase-25849) · [Earlier phase 22851](../../question_series/browse/machine_erasure.md#phase-22851) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0020014621263592 | 81 | Ordinary brier. N=1063, baseline 0.1024162388, candidate 0.1004147766. |
| Ordinary midpoint, log loss | pass | 0.003708375513319 | 81 | Ordinary log. N=1063, baseline 0.3335854687, candidate 0.3298770932. |
| Sphere midpoint, Brier loss | pass | 0.0022458614419953 | 81 | Sphere brier. N=1063, baseline 0.09783223615, candidate 0.09558637471. |
| Sphere midpoint, log loss | pass | 0.0029637721680628 | 81 | Sphere log. N=1063, baseline 0.3020079589, candidate 0.2990441867. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1063, baseline 0.1024162388, candidate 0.1004147766. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1063, baseline 0.3020079589, candidate 0.2990441867. Score 0.0029637721680628. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25852

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25850](#phase-25850) · [Earlier phase 22852](../../question_series/browse/machine_overlap.md#phase-22852) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011902687144706 | 80 | Ordinary brier. N=611, baseline 0.1579977595, candidate 0.1568074908. |
| Ordinary midpoint, log loss | pass | 0.0023796280250516 | 80 | Ordinary log. N=611, baseline 0.4881095887, candidate 0.4857299607. |
| Sphere midpoint, Brier loss | pass | 0.0011220299388638 | 80 | Sphere brier. N=611, baseline 0.1484795209, candidate 0.1473574909. |
| Sphere midpoint, log loss | pass | 0.001124433029994 | 80 | Sphere log. N=611, baseline 0.4529178492, candidate 0.4517934162. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=611, baseline 0.1579977595, candidate 0.1568074908. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=611, baseline 0.4529178492, candidate 0.4517934162. Score 0.001124433029994. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25853

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22853](../../question_series/browse/machine_enrichment.md#phase-22853) · [Earlier phase 22853](../../question_series/browse/machine_enrichment.md#phase-22853) (four_fail) · Follow [25854](#phase-25854) / [25855](#phase-25855)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014458866611798 | 127 | Cross-fitted calibration. N=1656, baseline 0.1629056934, candidate 0.1484468268. |
| Evaluation Brier loss | pass | 0.019110409068381 | 180 | Evaluation. N=1674, baseline 0.1604816225, candidate 0.1413712135. |
| Evaluation squared angular loss | pass | 0.049017461082028 | 180 | Evaluation angular loss. N=1674, baseline 0.4181168705, candidate 0.3690994094. |
| Weakest evaluation block, Brier loss | pass | 0.0093355684532187 | 180 | Four block gains 0.02105528, 0.009335568, 0.02452811, 0.02144465. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1629056934, candidate 0.1484468268. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02105528, 0.009335568, 0.02452811, 0.02144465. Score 0.0093355684532187. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25854 and 25855. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25854

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25853](#phase-25853) · [Earlier phase 22854](../../question_series/browse/machine_compression.md#phase-22854) (four_fail) · Follow [25856](#phase-25856)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2627189324437 | 327 | Clue absent 33/327, present 172/473; direction +1. |
| Evaluation rate difference | pass | 0.26671896041872 | 323 | Clue absent 29/323, present 159/446; direction +1. |
| Matched evaluation difference | pass | 0.25805076390683 | 769 | Matched 769/769 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26362298518652 | 323 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 33/327, present 172/473; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26362298518652. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25856. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25855

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25853](#phase-25853) · [Earlier phase 22855](../../question_series/browse/machine_sphere.md#phase-22855) (four_pass) · Follow [25857](#phase-25857)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28681788297173 | 180 | Clue absent 110/180, present 607/676; direction +1. |
| Evaluation rate difference | pass | 0.38449875279195 | 166 | Clue absent 86/166, present 667/739; direction +1. |
| Matched evaluation difference | pass | 0.3813737066658 | 905 | Matched 905/905 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.37847465640641 | 166 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 110/180, present 607/676; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.37847465640641. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25857. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25856

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25854](#phase-25854) · [Earlier phase 22856](../../question_series/browse/machine_erasure.md#phase-22856) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0026549094182705 | 101 | Ordinary brier. N=769, baseline 0.1719867683, candidate 0.1693318589. |
| Ordinary midpoint, log loss | pass | 0.0064055354047882 | 101 | Ordinary log. N=769, baseline 0.520981528, candidate 0.5145759926. |
| Sphere midpoint, Brier loss | pass | 0.0026517347972652 | 101 | Sphere brier. N=769, baseline 0.1715569762, candidate 0.1689052414. |
| Sphere midpoint, log loss | pass | 0.0065472945468744 | 101 | Sphere log. N=769, baseline 0.5194209863, candidate 0.5128736918. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=769, baseline 0.1719867683, candidate 0.1693318589. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=769, baseline 0.5194209863, candidate 0.5128736918. Score 0.0065472945468744. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25857

Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25855](#phase-25855) · [Earlier phase 22857](../../question_series/browse/machine_overlap.md#phase-22857) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0016575140943849 | 48 | Ordinary brier. N=905, baseline 0.1263879041, candidate 0.12473039. |
| Ordinary midpoint, log loss | pass | 0.0047703289691626 | 48 | Ordinary log. N=905, baseline 0.4100776095, candidate 0.4053072806. |
| Sphere midpoint, Brier loss | pass | 0.0016281738667269 | 48 | Sphere brier. N=905, baseline 0.1268978614, candidate 0.1252696875. |
| Sphere midpoint, log loss | pass | 0.0050445002959976 | 48 | Sphere log. N=905, baseline 0.411212499, candidate 0.4061679987. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=905, baseline 0.1263879041, candidate 0.12473039. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=905, baseline 0.411212499, candidate 0.4061679987. Score 0.0050445002959976. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25858

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22858](../../question_series/browse/machine_enrichment.md#phase-22858) · [Earlier phase 22858](../../question_series/browse/machine_enrichment.md#phase-22858) (four_pass) · Follow [25859](#phase-25859) / [25860](#phase-25860)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0088214061861439 | 127 | Cross-fitted calibration. N=1656, baseline 0.1564082062, candidate 0.1475868001. |
| Evaluation Brier loss | pass | 0.0097687127311981 | 180 | Evaluation. N=1674, baseline 0.1464299702, candidate 0.1366612575. |
| Evaluation squared angular loss | pass | 0.024723562256595 | 180 | Evaluation angular loss. N=1674, baseline 0.3782810032, candidate 0.3535574409. |
| Weakest evaluation block, Brier loss | pass | 0.0041436297053467 | 180 | Four block gains 0.01025038, 0.00414363, 0.008919611, 0.01565364. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1564082062, candidate 0.1475868001. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01025038, 0.00414363, 0.008919611, 0.01565364. Score 0.0041436297053467. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25859 and 25860. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25859

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25858](#phase-25858) · [Earlier phase 22859](../../question_series/browse/machine_compression.md#phase-22859) (four_fail) · Follow [25861](#phase-25861)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25534844928914 | 327 | Clue absent 219/327, present 196/473; direction -1. |
| Evaluation rate difference | pass | 0.26268586263866 | 323 | Clue absent 221/323, present 188/446; direction -1. |
| Matched evaluation difference | pass | 0.25722519447747 | 769 | Matched 769/769 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25958988740646 | 323 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 219/327, present 196/473; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25958988740646. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25861. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25860

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25858](#phase-25858) · [Earlier phase 22860](../../question_series/browse/machine_sphere.md#phase-22860) (four_pass) · Follow [25862](#phase-25862)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1319197896121 | 180 | Clue absent 32/180, present 31/676; direction -1. |
| Evaluation rate difference | pass | 0.15894158501394 | 166 | Clue absent 32/166, present 25/739; direction -1. |
| Matched evaluation difference | pass | 0.15714771015786 | 905 | Matched 905/905 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1529174886284 | 166 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 32/180, present 31/676; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1529174886284. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25862. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25861

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25859](#phase-25859) · [Earlier phase 22861](../../question_series/browse/machine_erasure.md#phase-22861) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0028999202206632 | 101 | Ordinary brier. N=769, baseline 0.2367765597, candidate 0.2338766395. |
| Ordinary midpoint, log loss | pass | 0.0058459939470796 | 101 | Ordinary log. N=769, baseline 0.6664784755, candidate 0.6606324815. |
| Sphere midpoint, Brier loss | pass | 0.0029387947937561 | 101 | Sphere brier. N=769, baseline 0.236682331, candidate 0.2337435362. |
| Sphere midpoint, log loss | pass | 0.0059263395551579 | 101 | Sphere log. N=769, baseline 0.6662836563, candidate 0.6603573167. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=769, baseline 0.2367765597, candidate 0.2338766395. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=769, baseline 0.6662836563, candidate 0.6603573167. Score 0.0059263395551579. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25862

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25860](#phase-25860) · [Earlier phase 22862](../../question_series/browse/machine_overlap.md#phase-22862) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010542691355774 | 46 | Ordinary brier. N=905, baseline 0.05660303819, candidate 0.05765730732. |
| Ordinary midpoint, log loss | fail | -0.0048764354501654 | 46 | Ordinary log. N=905, baseline 0.219749019, candidate 0.2246254545. |
| Sphere midpoint, Brier loss | fail | -0.00082688438364937 | 46 | Sphere brier. N=905, baseline 0.05669525358, candidate 0.05752213796. |
| Sphere midpoint, log loss | fail | -0.0038080236814715 | 46 | Sphere log. N=905, baseline 0.2200361537, candidate 0.2238441774. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=905, baseline 0.05660303819, candidate 0.05765730732. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=905, baseline 0.2200361537, candidate 0.2238441774. Score -0.0038080236814715. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25863

Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22863](../../question_series/browse/machine_enrichment.md#phase-22863) · [Earlier phase 22863](../../question_series/browse/machine_enrichment.md#phase-22863) (four_pass) · Follow [25864](#phase-25864) / [25865](#phase-25865)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00030020505334505 | 70 | Cross-fitted calibration. N=1656, baseline 0.2130775726, candidate 0.2133777777. |
| Evaluation Brier loss | fail | -0.00027020303721453 | 102 | Evaluation. N=1674, baseline 0.2062291663, candidate 0.2064993693. |
| Evaluation squared angular loss | fail | -0.00043507610922633 | 102 | Evaluation angular loss. N=1674, baseline 0.5252686351, candidate 0.5257037112. |
| Weakest evaluation block, Brier loss | fail | -0.0013644943223405 | 102 | Four block gains -0.001364494, 5.056455e-05, -0.000385542, 0.0005806845. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2130775726, candidate 0.2133777777. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the two actions commuting]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001364494, 5.056455e-05, -0.000385542, 0.0005806845. Score -0.0013644943223405. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25864 and 25865. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25864

Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25863](#phase-25863) · [Earlier phase 22864](../../question_series/browse/machine_compression.md#phase-22864) (four_fail) · Follow [25866](#phase-25866)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.037047908201172 | 242 | Clue absent 607/901, present 172/242; direction +1. |
| Evaluation rate difference | fail | -0.028796711932741 | 239 | Clue absent 667/961, present 159/239; direction +1. |
| Matched evaluation difference | fail | -0.034055883428268 | 1200 | Matched 1200/1200 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.032980812351151 | 239 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 607/901, present 172/242; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.032980812351151. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25866. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25865

Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25863](#phase-25863) · [Earlier phase 22865](../../question_series/browse/machine_sphere.md#phase-22865) (four_pass) · Follow [25867](#phase-25867)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.055889509088307 | 102 | Clue absent 110/411, present 33/102; direction +1. |
| Evaluation rate difference | fail | 0.056565710190322 | 101 | Clue absent 86/373, present 29/101; direction +1. |
| Matched evaluation difference | fail | 0.058244574739589 | 474 | Matched 474/474 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.046664720091312 | 101 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 110/411, present 33/102; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.046664720091312. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25867. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25866

Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25864](#phase-25864) · [Earlier phase 22866](../../question_series/browse/machine_erasure.md#phase-22866) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00017916516586883 | 242 | Ordinary brier. N=1200, baseline 0.2148032122, candidate 0.214624047. |
| Ordinary midpoint, log loss | pass | 0.00041609404904497 | 242 | Ordinary log. N=1200, baseline 0.621059538, candidate 0.620643444. |
| Sphere midpoint, Brier loss | pass | 0.00018013228137892 | 242 | Sphere brier. N=1200, baseline 0.2148041812, candidate 0.2146240489. |
| Sphere midpoint, log loss | pass | 0.00041838970801888 | 242 | Sphere log. N=1200, baseline 0.6210618389, candidate 0.6206434492. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1200, baseline 0.2148032122, candidate 0.214624047. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1200, baseline 0.6210618389, candidate 0.6206434492. Score 0.00041838970801888. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25867

Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25865](#phase-25865) · [Earlier phase 22867](../../question_series/browse/machine_overlap.md#phase-22867) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00044636652829319 | 102 | Ordinary brier. N=474, baseline 0.1847293148, candidate 0.1851756813. |
| Ordinary midpoint, log loss | fail | -0.0011162555458928 | 102 | Ordinary log. N=474, baseline 0.5565877736, candidate 0.5577040292. |
| Sphere midpoint, Brier loss | fail | -0.00044853318625321 | 102 | Sphere brier. N=474, baseline 0.1847265611, candidate 0.1851750943. |
| Sphere midpoint, log loss | fail | -0.0011215085034456 | 102 | Sphere log. N=474, baseline 0.5565810756, candidate 0.5577025841. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=474, baseline 0.1847293148, candidate 0.1851756813. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=474, baseline 0.5565810756, candidate 0.5577025841. Score -0.0011215085034456. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25868

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22868](../../question_series/browse/machine_enrichment.md#phase-22868) · [Earlier phase 22868](../../question_series/browse/machine_enrichment.md#phase-22868) (four_fail) · Follow [25869](#phase-25869) / [25870](#phase-25870)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0024128391232749 | 70 | Cross-fitted calibration. N=1656, baseline 0.1949917097, candidate 0.1925788706. |
| Evaluation Brier loss | pass | 0.0037789495142697 | 102 | Evaluation. N=1674, baseline 0.1894044441, candidate 0.1856254946. |
| Evaluation squared angular loss | pass | 0.0079705598502481 | 102 | Evaluation angular loss. N=1674, baseline 0.4849317999, candidate 0.4769612401. |
| Weakest evaluation block, Brier loss | pass | 0.0022450896858881 | 102 | Four block gains 0.00224509, 0.00546315, 0.00411821, 0.003266906. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1949917097, candidate 0.1925788706. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the two actions commuting]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.00224509, 0.00546315, 0.00411821, 0.003266906. Score 0.0022450896858881. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25869 and 25870. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25869

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25868](#phase-25868) · [Earlier phase 22869](../../question_series/browse/machine_compression.md#phase-22869) (four_fail) · Follow [25871](#phase-25871)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11083185808239 | 242 | Clue absent 219/901, present 32/242; direction -1. |
| Evaluation rate difference | fail | 0.096077569129089 | 239 | Clue absent 221/961, present 32/239; direction -1. |
| Matched evaluation difference | fail | 0.097197549080394 | 1200 | Matched 1200/1200 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.091893468710679 | 239 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 219/901, present 32/242; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.091893468710679. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25871. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25870

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25868](#phase-25868) · [Earlier phase 22870](../../question_series/browse/machine_sphere.md#phase-22870) (four_fail) · Follow [25872](#phase-25872)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17296407614141 | 102 | Clue absent 196/411, present 31/102; direction -1. |
| Evaluation rate difference | pass | 0.25649669524593 | 101 | Clue absent 188/373, present 25/101; direction -1. |
| Matched evaluation difference | pass | 0.27037785540593 | 474 | Matched 474/474 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.24659570514692 | 101 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 196/411, present 31/102; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the two actions commuting], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.24659570514692. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25872. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25871

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25869](#phase-25869) · [Earlier phase 22871](../../question_series/browse/machine_erasure.md#phase-22871) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00010776837412643 | 84 | Ordinary brier. N=1200, baseline 0.1652790275, candidate 0.1653867959. |
| Ordinary midpoint, log loss | fail | -0.00041214120110655 | 84 | Ordinary log. N=1200, baseline 0.5116130797, candidate 0.5120252209. |
| Sphere midpoint, Brier loss | fail | -0.00013391770652268 | 84 | Sphere brier. N=1200, baseline 0.1652437967, candidate 0.1653777144. |
| Sphere midpoint, log loss | fail | -0.00050058825829635 | 84 | Sphere log. N=1200, baseline 0.5114916478, candidate 0.5119922361. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1200, baseline 0.1652790275, candidate 0.1653867959. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1200, baseline 0.5114916478, candidate 0.5119922361. Score -0.00050058825829635. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25872

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25870](#phase-25870) · [Earlier phase 22872](../../question_series/browse/machine_overlap.md#phase-22872) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0040000044517709 | 34 | Ordinary brier. N=474, baseline 0.2413654657, candidate 0.2373654612. |
| Ordinary midpoint, log loss | pass | 0.0080278183993729 | 34 | Ordinary log. N=474, baseline 0.6755165866, candidate 0.6674887682. |
| Sphere midpoint, Brier loss | pass | 0.004047088229554 | 34 | Sphere brier. N=474, baseline 0.2412985263, candidate 0.237251438. |
| Sphere midpoint, log loss | pass | 0.0081306698749198 | 34 | Sphere log. N=474, baseline 0.6753733588, candidate 0.6672426889. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=474, baseline 0.2413654657, candidate 0.2373654612. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [the two actions commuting]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=474, baseline 0.6753733588, candidate 0.6672426889. Score 0.0081306698749198. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
