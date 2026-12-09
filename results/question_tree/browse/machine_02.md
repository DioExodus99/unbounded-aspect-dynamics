# Questions across all future actions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25623

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22623](../../question_series/browse/machine_enrichment.md#phase-22623) · [Earlier phase 22623](../../question_series/browse/machine_enrichment.md#phase-22623) (mixed) · Follow [25624](#phase-25624) / [25625](#phase-25625)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.23529574192695 | 178 | Cross-fitted calibration. N=1656, baseline 0.235298567, candidate 2.82506694e-06. |
| Evaluation Brier loss | pass | 0.22661943220634 | 264 | Evaluation. N=1674, baseline 0.2266209459, candidate 1.513743381e-06. |
| Evaluation squared angular loss | pass | 0.569088967682 | 264 | Evaluation angular loss. N=1674, baseline 0.5702760588, candidate 0.001187091079. |
| Weakest evaluation block, Brier loss | pass | 0.22176098725636 | 264 | Four block gains 0.221761, 0.2332881, 0.2249174, 0.2264423. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.235298567, candidate 2.82506694e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.221761, 0.2332881, 0.2249174, 0.2264423. Score 0.22176098725636. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25624 and 25625. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25624

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25623](#phase-25623) · [Earlier phase 22624](../../question_series/browse/machine_compression.md#phase-22624) (incomplete) · Follow [25626](#phase-25626)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 264 | Clue absent 542/542, present 0/264; direction -1. |
| Evaluation rate difference | pass | 1 | 249 | Clue absent 593/593, present 0/249; direction -1. |
| Matched evaluation difference | pass | 1 | 842 | Matched 842/842 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99598393574297 | 249 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 542/542, present 0/264; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99598393574297. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25626. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25625

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25623](#phase-25623) · [Earlier phase 22625](../../question_series/browse/machine_sphere.md#phase-22625) (four_pass) · Follow [25627](#phase-25627)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 380 | Clue absent 380/380, present 0/470; direction -1. |
| Evaluation rate difference | pass | 1 | 348 | Clue absent 348/348, present 0/484; direction -1. |
| Matched evaluation difference | pass | 1 | 832 | Matched 832/832 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99712643678161 | 348 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 380/380, present 0/470; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99712643678161. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25627. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25626

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25624](#phase-25624) · [Earlier phase 22626](../../question_series/browse/machine_erasure.md#phase-22626) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00028384110744353 | 59 | Ordinary brier. N=842, baseline 0.05261863365, candidate 0.05290247476. |
| Ordinary midpoint, log loss | fail | -0.00076288240358993 | 59 | Ordinary log. N=842, baseline 0.2480059906, candidate 0.248768873. |
| Sphere midpoint, Brier loss | fail | -0.0013815214810097 | 59 | Sphere brier. N=842, baseline 0.02278520082, candidate 0.0241667223. |
| Sphere midpoint, log loss | fail | -0.0049802733022775 | 59 | Sphere log. N=842, baseline 0.151354945, candidate 0.1563352183. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=842, baseline 0.05261863365, candidate 0.05290247476. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=842, baseline 0.151354945, candidate 0.1563352183. Score -0.0049802733022775. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25627

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25625](#phase-25625) · [Earlier phase 22627](../../question_series/browse/machine_overlap.md#phase-22627) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0003250097861915 | 77 | Ordinary brier. N=832, baseline 0.06132827077, candidate 0.06165328056. |
| Ordinary midpoint, log loss | fail | -0.00086047427637181 | 77 | Ordinary log. N=832, baseline 0.2833162925, candidate 0.2841767668. |
| Sphere midpoint, Brier loss | fail | -0.0015865715251793 | 77 | Sphere brier. N=832, baseline 0.02474457935, candidate 0.02633115087. |
| Sphere midpoint, log loss | fail | -0.0057413661664147 | 77 | Sphere log. N=832, baseline 0.1699482987, candidate 0.1756896648. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=832, baseline 0.06132827077, candidate 0.06165328056. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=832, baseline 0.1699482987, candidate 0.1756896648. Score -0.0057413661664147. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25628

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22628](../../question_series/browse/machine_enrichment.md#phase-22628) · [Earlier phase 22628](../../question_series/browse/machine_enrichment.md#phase-22628) (four_fail) · Follow [25629](#phase-25629) / [25630](#phase-25630)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.096431917267368 | 178 | Cross-fitted calibration. N=1656, baseline 0.1964800832, candidate 0.1000481659. |
| Evaluation Brier loss | pass | 0.088083828003945 | 264 | Evaluation. N=1674, baseline 0.1882658489, candidate 0.1001820209. |
| Evaluation squared angular loss | pass | 0.2340437912122 | 264 | Evaluation angular loss. N=1674, baseline 0.4833599183, candidate 0.2493161271. |
| Weakest evaluation block, Brier loss | pass | 0.080655692182275 | 264 | Four block gains 0.09619423, 0.08790895, 0.08789462, 0.08065569. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1964800832, candidate 0.1000481659. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.09619423, 0.08790895, 0.08789462, 0.08065569. Score 0.080655692182275. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25629 and 25630. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25629

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25628](#phase-25628) · [Earlier phase 22629](../../question_series/browse/machine_compression.md#phase-22629) (incomplete) · Follow [25631](#phase-25631)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.57954545454545 | 264 | Clue absent 0/542, present 153/264; direction +1. |
| Evaluation rate difference | pass | 0.55823293172691 | 249 | Clue absent 0/593, present 139/249; direction +1. |
| Matched evaluation difference | pass | 0.55823293172691 | 842 | Matched 842/842 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.55421686746988 | 249 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/542, present 153/264; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.55421686746988. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25631. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25630

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25628](#phase-25628) · [Earlier phase 22630](../../question_series/browse/machine_sphere.md#phase-22630) (four_pass) · Follow [25632](#phase-25632)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.69148936170213 | 380 | Clue absent 0/380, present 325/470; direction +1. |
| Evaluation rate difference | pass | 0.67561983471074 | 348 | Clue absent 0/348, present 327/484; direction +1. |
| Matched evaluation difference | pass | 0.68534614837055 | 832 | Matched 832/832 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.67274627149235 | 348 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/380, present 325/470; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.67274627149235. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25632. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25631

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25629](#phase-25629) · [Earlier phase 22631](../../question_series/browse/machine_erasure.md#phase-22631) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0030727440225226 | 54 | Ordinary brier. N=842, baseline 0.08826278795, candidate 0.08519004393. |
| Ordinary midpoint, log loss | pass | 0.0058901777052194 | 54 | Ordinary log. N=842, baseline 0.2918832132, candidate 0.2859930355. |
| Sphere midpoint, Brier loss | pass | 0.003324809461071 | 54 | Sphere brier. N=842, baseline 0.08523267978, candidate 0.08190787032. |
| Sphere midpoint, log loss | pass | 0.0051672515055131 | 54 | Sphere log. N=842, baseline 0.2647727381, candidate 0.2596054866. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=842, baseline 0.08826278795, candidate 0.08519004393. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=842, baseline 0.2647727381, candidate 0.2596054866. Score 0.0051672515055131. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25632

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25630](#phase-25630) · [Earlier phase 22632](../../question_series/browse/machine_overlap.md#phase-22632) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0058277575099773 | 56 | Ordinary brier. N=832, baseline 0.1541066675, candidate 0.14827891. |
| Ordinary midpoint, log loss | pass | 0.011589855842266 | 56 | Ordinary log. N=832, baseline 0.4788647646, candidate 0.4672749087. |
| Sphere midpoint, Brier loss | pass | 0.0058833021130515 | 56 | Sphere brier. N=832, baseline 0.1442771409, candidate 0.1383938388. |
| Sphere midpoint, log loss | pass | 0.010758345331866 | 56 | Sphere log. N=832, baseline 0.4419112536, candidate 0.4311529082. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=832, baseline 0.1541066675, candidate 0.14827891. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=832, baseline 0.4419112536, candidate 0.4311529082. Score 0.010758345331866. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25633

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22633](../../question_series/browse/machine_enrichment.md#phase-22633) · [Earlier phase 22633](../../question_series/browse/machine_enrichment.md#phase-22633) (four_fail) · Follow [25634](#phase-25634) / [25635](#phase-25635)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.010164785400223 | 178 | Cross-fitted calibration. N=1656, baseline 0.1041756035, candidate 0.09401081805. |
| Evaluation Brier loss | pass | 0.014411520262046 | 249 | Evaluation. N=1674, baseline 0.106522244, candidate 0.09211072379. |
| Evaluation squared angular loss | pass | 0.035661141172997 | 249 | Evaluation angular loss. N=1674, baseline 0.2786854524, candidate 0.2430243112. |
| Weakest evaluation block, Brier loss | pass | 0.0064508117518131 | 249 | Four block gains 0.01134456, 0.006450812, 0.02069901, 0.01892016. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1041756035, candidate 0.09401081805. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01134456, 0.006450812, 0.02069901, 0.01892016. Score 0.0064508117518131. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25634 and 25635. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25634

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25633](#phase-25633) · [Earlier phase 22634](../../question_series/browse/machine_compression.md#phase-22634) (four_fail) · Follow [25636](#phase-25636)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 258 | Clue absent 0/258, present 0/264; direction +1. |
| Evaluation rate difference | fail | 0 | 249 | Clue absent 0/264, present 0/249; direction +1. |
| Matched evaluation difference | fail | 0 | 513 | Matched 513/513 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0037878787878788 | 249 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/258, present 0/264; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0037878787878788. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25636. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25635

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25633](#phase-25633) · [Earlier phase 22635](../../question_series/browse/machine_sphere.md#phase-22635) (four_pass) · Follow [25637](#phase-25637)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.30592879994554 | 249 | Clue absent 143/249, present 779/885; direction +1. |
| Evaluation rate difference | pass | 0.37136752136752 | 225 | Clue absent 115/225, present 826/936; direction +1. |
| Matched evaluation difference | pass | 0.37141420262077 | 1161 | Matched 1161/1161 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36692307692308 | 225 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 143/249, present 779/885; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36692307692308. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25637. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25636

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25634](#phase-25634) · [Earlier phase 22636](../../question_series/browse/machine_erasure.md#phase-22636) (mixed)

**Conclusion** · Supported — Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.0596861373153e-07 | 117 | Ordinary brier. N=513, baseline 2.052618456e-06, candidate 2.55858707e-06. |
| Ordinary midpoint, log loss | fail | -3.05027547019e-05 | 117 | Ordinary log. N=513, baseline 0.001433681872, candidate 0.001464184627. |
| Sphere midpoint, Brier loss | fail | -2.6323135154941e-07 | 117 | Sphere brier. N=513, baseline 1.937459905e-06, candidate 2.200691257e-06. |
| Sphere midpoint, log loss | pass | 3.6898558500847e-06 | 117 | Sphere log. N=513, baseline 0.001392865054, candidate 0.001389175198. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=513, baseline 2.052618456e-06, candidate 2.55858707e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=513, baseline 0.001392865054, candidate 0.001389175198. Score 3.6898558500847e-06. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 1. Equivalent UAD sphere point (0, 0.24615384615385, -0.96923076923077).

## Phase 25637

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25635](#phase-25635) · [Earlier phase 22637](../../question_series/browse/machine_overlap.md#phase-22637) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012483888862821 | 45 | Ordinary brier. N=1161, baseline 0.1395318739, candidate 0.1382834851. |
| Ordinary midpoint, log loss | pass | 0.0033266174764638 | 45 | Ordinary log. N=1161, baseline 0.4444430136, candidate 0.4411163961. |
| Sphere midpoint, Brier loss | pass | 0.0012315833329844 | 45 | Sphere brier. N=1161, baseline 0.1399434959, candidate 0.1387119126. |
| Sphere midpoint, log loss | pass | 0.0034608849337598 | 45 | Sphere log. N=1161, baseline 0.4452880306, candidate 0.4418271457. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1161, baseline 0.1395318739, candidate 0.1382834851. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1161, baseline 0.4452880306, candidate 0.4418271457. Score 0.0034608849337598. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25638

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22638](../../question_series/browse/machine_enrichment.md#phase-22638) · [Earlier phase 22638](../../question_series/browse/machine_enrichment.md#phase-22638) (four_pass) · Follow [25639](#phase-25639) / [25640](#phase-25640)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0063574912002187 | 178 | Cross-fitted calibration. N=1656, baseline 0.1551444197, candidate 0.1487869285. |
| Evaluation Brier loss | pass | 0.0081324040130198 | 249 | Evaluation. N=1674, baseline 0.1505585545, candidate 0.1424261505. |
| Evaluation squared angular loss | pass | 0.024065485298746 | 249 | Evaluation angular loss. N=1674, baseline 0.3937376247, candidate 0.3696721394. |
| Weakest evaluation block, Brier loss | pass | 0.0052779123638695 | 249 | Four block gains 0.005382952, 0.005277912, 0.01172622, 0.01000625. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1551444197, candidate 0.1487869285. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.005382952, 0.005277912, 0.01172622, 0.01000625. Score 0.0052779123638695. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25639 and 25640. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25639

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25638](#phase-25638) · [Earlier phase 22639](../../question_series/browse/machine_compression.md#phase-22639) (four_fail) · Follow [25641](#phase-25641)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.083245243128964 | 258 | Clue absent 171/258, present 153/264; direction -1. |
| Evaluation rate difference | pass | 0.11222161372764 | 249 | Clue absent 177/264, present 139/249; direction -1. |
| Matched evaluation difference | pass | 0.12576395487981 | 513 | Matched 513/513 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10820554947061 | 249 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 171/258, present 153/264; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10820554947061. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25641. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25640

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25638](#phase-25638) · [Earlier phase 22640](../../question_series/browse/machine_sphere.md#phase-22640) (four_pass) · Follow [25642](#phase-25642)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23766932135321 | 249 | Clue absent 80/249, present 74/885; direction -1. |
| Evaluation rate difference | pass | 0.25871794871795 | 225 | Clue absent 76/225, present 74/936; direction -1. |
| Matched evaluation difference | pass | 0.25879157033711 | 1161 | Matched 1161/1161 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2542735042735 | 225 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 80/249, present 74/885; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2542735042735. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25642. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25641

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25639](#phase-25639) · [Earlier phase 22641](../../question_series/browse/machine_erasure.md#phase-22641) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0098956905705843 | 117 | Ordinary brier. N=513, baseline 0.2346797446, candidate 0.2247840541. |
| Ordinary midpoint, log loss | pass | 0.020415715843519 | 117 | Ordinary log. N=513, baseline 0.6620312605, candidate 0.6416155446. |
| Sphere midpoint, Brier loss | pass | 0.0099034034965866 | 117 | Sphere brier. N=513, baseline 0.2346793189, candidate 0.2247759154. |
| Sphere midpoint, log loss | pass | 0.02043461488723 | 117 | Sphere log. N=513, baseline 0.6620300107, candidate 0.6415953959. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=513, baseline 0.2346797446, candidate 0.2247840541. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=513, baseline 0.6620300107, candidate 0.6415953959. Score 0.02043461488723. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25642

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25640](#phase-25640) · [Earlier phase 22642](../../question_series/browse/machine_overlap.md#phase-22642) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014934437464275 | 45 | Ordinary brier. N=1161, baseline 0.1051161701, candidate 0.1036227263. |
| Ordinary midpoint, log loss | pass | 0.0051968865730005 | 45 | Ordinary log. N=1161, baseline 0.3570968263, candidate 0.3518999397. |
| Sphere midpoint, Brier loss | pass | 0.0014431736822123 | 45 | Sphere brier. N=1161, baseline 0.1053553877, candidate 0.103912214. |
| Sphere midpoint, log loss | pass | 0.005351422032303 | 45 | Sphere log. N=1161, baseline 0.3576297301, candidate 0.3522783081. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1161, baseline 0.1051161701, candidate 0.1036227263. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1161, baseline 0.3576297301, candidate 0.3522783081. Score 0.005351422032303. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25643

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22643](../../question_series/browse/machine_enrichment.md#phase-22643) · [Earlier phase 22643](../../question_series/browse/machine_enrichment.md#phase-22643) (mixed) · Follow [25644](#phase-25644) / [25645](#phase-25645)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24352040529585 | 45 | Cross-fitted calibration. N=1656, baseline 0.2435269213, candidate 6.516002852e-06. |
| Evaluation Brier loss | pass | 0.24379305411762 | 69 | Evaluation. N=1674, baseline 0.2437964716, candidate 3.417443544e-06. |
| Evaluation squared angular loss | pass | 0.60175010210542 | 69 | Evaluation angular loss. N=1674, baseline 0.6029404373, candidate 0.00119033517. |
| Weakest evaluation block, Brier loss | pass | 0.24145036541622 | 69 | Four block gains 0.24416, 0.2470062, 0.2414504, 0.2426162. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2435269213, candidate 6.516002852e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.24416, 0.2470062, 0.2414504, 0.2426162. Score 0.24145036541622. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25644 and 25645. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25644

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25643](#phase-25643) · [Earlier phase 22644](../../question_series/browse/machine_compression.md#phase-22644) (mixed) · Follow [25646](#phase-25646)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 69 | Clue absent 172/172, present 0/69; direction -1. |
| Evaluation rate difference | pass | 1 | 72 | Clue absent 159/159, present 0/72; direction -1. |
| Matched evaluation difference | pass | 1 | 231 | Matched 231/231 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.98611111111111 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 172/172, present 0/69; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.98611111111111. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25646. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25645

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25643](#phase-25643) · [Earlier phase 22645](../../question_series/browse/machine_sphere.md#phase-22645) (four_pass) · Follow [25647](#phase-25647)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 665 | Clue absent 750/750, present 0/665; direction -1. |
| Evaluation rate difference | pass | 1 | 661 | Clue absent 782/782, present 0/661; direction -1. |
| Matched evaluation difference | pass | 1 | 1443 | Matched 1443/1443 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99848714069592 | 661 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 750/750, present 0/665; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99848714069592. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25647. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25646

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25644](#phase-25644) · [Earlier phase 22646](../../question_series/browse/machine_erasure.md#phase-22646) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00097372382950076 | 23 | Ordinary brier. N=231, baseline 0.05486927063, candidate 0.05584299446. |
| Ordinary midpoint, log loss | fail | -0.0026148951444757 | 23 | Ordinary log. N=231, baseline 0.2469499281, candidate 0.2495648232. |
| Sphere midpoint, Brier loss | fail | -0.0031062245183294 | 23 | Sphere brier. N=231, baseline 0.02843860856, candidate 0.03154483307. |
| Sphere midpoint, log loss | fail | -0.010332212620274 | 23 | Sphere log. N=231, baseline 0.164624266, candidate 0.1749564786. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=231, baseline 0.05486927063, candidate 0.05584299446. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=231, baseline 0.164624266, candidate 0.1749564786. Score -0.010332212620274. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25647

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25645](#phase-25645) · [Earlier phase 22647](../../question_series/browse/machine_overlap.md#phase-22647) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00017206490347838 | 202 | Ordinary brier. N=1443, baseline 0.06227206418, candidate 0.06244412908. |
| Ordinary midpoint, log loss | fail | -0.00045801453284444 | 202 | Ordinary log. N=1443, baseline 0.2866741009, candidate 0.2871321154. |
| Sphere midpoint, Brier loss | fail | -0.0011740356017753 | 202 | Sphere brier. N=1443, baseline 0.02421197617, candidate 0.02538601177. |
| Sphere midpoint, log loss | fail | -0.0043961485555537 | 202 | Sphere log. N=1443, baseline 0.1687452642, candidate 0.1731414127. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1443, baseline 0.06227206418, candidate 0.06244412908. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1443, baseline 0.1687452642, candidate 0.1731414127. Score -0.0043961485555537. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25648

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22648](../../question_series/browse/machine_enrichment.md#phase-22648) · [Earlier phase 22648](../../question_series/browse/machine_enrichment.md#phase-22648) (four_fail) · Follow [25649](#phase-25649) / [25650](#phase-25650)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10186135436942 | 45 | Cross-fitted calibration. N=1656, baseline 0.2015396259, candidate 0.09967827157. |
| Evaluation Brier loss | pass | 0.09851404158835 | 69 | Evaluation. N=1674, baseline 0.1964078315, candidate 0.09789378994. |
| Evaluation squared angular loss | pass | 0.25595266904017 | 69 | Evaluation angular loss. N=1674, baseline 0.5014820878, candidate 0.2455294188. |
| Weakest evaluation block, Brier loss | pass | 0.09070001450714 | 69 | Four block gains 0.1091218, 0.0962107, 0.0983972, 0.09070001. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2015396259, candidate 0.09967827157. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1091218, 0.0962107, 0.0983972, 0.09070001. Score 0.09070001450714. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25649 and 25650. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25649

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25648](#phase-25648) · [Earlier phase 22649](../../question_series/browse/machine_compression.md#phase-22649) (four_fail) · Follow [25651](#phase-25651)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.44927536231884 | 69 | Clue absent 0/172, present 31/69; direction +1. |
| Evaluation rate difference | pass | 0.34722222222222 | 72 | Clue absent 0/159, present 25/72; direction +1. |
| Matched evaluation difference | pass | 0.34722222222222 | 231 | Matched 231/231 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33333333333333 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/172, present 31/69; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25651. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25650

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25648](#phase-25648) · [Earlier phase 22650](../../question_series/browse/machine_sphere.md#phase-22650) (four_pass) · Follow [25652](#phase-25652)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.67218045112782 | 665 | Clue absent 0/750, present 447/665; direction +1. |
| Evaluation rate difference | pass | 0.66717095310136 | 661 | Clue absent 0/782, present 441/661; direction +1. |
| Matched evaluation difference | pass | 0.66717095310136 | 1443 | Matched 1443/1443 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.66565809379728 | 661 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/750, present 447/665; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.66565809379728. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25652. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25651

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25649](#phase-25649) · [Earlier phase 22651](../../question_series/browse/machine_erasure.md#phase-22651) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0031188164997543 | 10 | Ordinary brier. N=231, baseline 0.07471101215, candidate 0.07782982865. |
| Ordinary midpoint, log loss | fail | -0.00811611734948 | 10 | Ordinary log. N=231, baseline 0.2510322544, candidate 0.2591483717. |
| Sphere midpoint, Brier loss | fail | -0.0030107459357458 | 10 | Sphere brier. N=231, baseline 0.07360031302, candidate 0.07661105896. |
| Sphere midpoint, log loss | fail | -0.0096695269609945 | 10 | Sphere log. N=231, baseline 0.2361341227, candidate 0.2458036496. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=231, baseline 0.07471101215, candidate 0.07782982865. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=231, baseline 0.2361341227, candidate 0.2458036496. Score -0.0096695269609945. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25652

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25650](#phase-25650) · [Earlier phase 22652](../../question_series/browse/machine_overlap.md#phase-22652) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0022622054690642 | 139 | Ordinary brier. N=1443, baseline 0.1290458905, candidate 0.1267836851. |
| Ordinary midpoint, log loss | pass | 0.0044827017729042 | 139 | Ordinary log. N=1443, baseline 0.4128129549, candidate 0.4083302532. |
| Sphere midpoint, Brier loss | pass | 0.0026167938840912 | 139 | Sphere brier. N=1443, baseline 0.1203006298, candidate 0.1176838359. |
| Sphere midpoint, log loss | pass | 0.0042214229939121 | 139 | Sphere log. N=1443, baseline 0.3729488451, candidate 0.3687274221. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1443, baseline 0.1290458905, candidate 0.1267836851. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1443, baseline 0.3729488451, candidate 0.3687274221. Score 0.0042214229939121. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25653

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22653](../../question_series/browse/machine_enrichment.md#phase-22653) · [Earlier phase 22653](../../question_series/browse/machine_enrichment.md#phase-22653) (four_fail) · Follow [25654](#phase-25654) / [25655](#phase-25655)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028757068269105 | 45 | Cross-fitted calibration. N=1656, baseline 0.2186627317, candidate 0.1899056634. |
| Evaluation Brier loss | pass | 0.037241261369745 | 69 | Evaluation. N=1674, baseline 0.2146856731, candidate 0.1774444117. |
| Evaluation squared angular loss | pass | 0.076672769042857 | 69 | Evaluation angular loss. N=1674, baseline 0.5352078561, candidate 0.4585350871. |
| Weakest evaluation block, Brier loss | pass | 0.02006651645721 | 69 | Four block gains 0.03387662, 0.02006652, 0.05055992, 0.04408993. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2186627317, candidate 0.1899056634. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03387662, 0.02006652, 0.05055992, 0.04408993. Score 0.02006651645721. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25654 and 25655. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25654

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25653](#phase-25653) · [Earlier phase 22654](../../question_series/browse/machine_compression.md#phase-22654) (four_fail) · Follow [25656](#phase-25656)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 69 | Clue absent 0/70, present 0/69; direction +1. |
| Evaluation rate difference | fail | 0 | 72 | Clue absent 0/80, present 0/72; direction +1. |
| Matched evaluation difference | fail | 0 | 152 | Matched 152/152 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0125 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/70, present 0/69; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0125. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25656. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25655

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25653](#phase-25653) · [Earlier phase 22655](../../question_series/browse/machine_sphere.md#phase-22655) (four_pass) · Follow [25657](#phase-25657)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.39406517501483 | 437 | Clue absent 143/437, present 779/1080; direction +1. |
| Evaluation rate difference | pass | 0.46096477064784 | 409 | Clue absent 115/409, present 826/1113; direction +1. |
| Matched evaluation difference | pass | 0.45884721973736 | 1522 | Matched 1522/1522 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.45851978287278 | 409 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 143/437, present 779/1080; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.45851978287278. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25657. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25656

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25654](#phase-25654) · [Earlier phase 22656](../../question_series/browse/machine_erasure.md#phase-22656) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.330706069246e-07 | 48 | Ordinary brier. N=152, baseline 2.841665449e-05, candidate 2.778358388e-05. |
| Ordinary midpoint, log loss | pass | 0.00016896119576459 | 48 | Ordinary log. N=152, baseline 0.005344927245, candidate 0.00517596605. |
| Sphere midpoint, Brier loss | pass | 9.4503265572224e-07 | 48 | Sphere brier. N=152, baseline 2.685462353e-05, candidate 2.590959087e-05. |
| Sphere midpoint, log loss | pass | 0.00017244798018182 | 48 | Sphere log. N=152, baseline 0.005195574, candidate 0.00502312602. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=152, baseline 2.841665449e-05, candidate 2.778358388e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [first action merging states]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=152, baseline 0.005195574, candidate 0.00502312602. Score 0.00017244798018182. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25657

Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25655](#phase-25655) · [Earlier phase 22657](../../question_series/browse/machine_overlap.md#phase-22657) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00015795287613921 | 90 | Ordinary brier. N=1522, baseline 0.2080222281, candidate 0.2078642752. |
| Ordinary midpoint, log loss | pass | 0.00035097479130997 | 90 | Ordinary log. N=1522, baseline 0.6069953276, candidate 0.6066443529. |
| Sphere midpoint, Brier loss | pass | 0.00017259411969636 | 90 | Sphere brier. N=1522, baseline 0.2077515684, candidate 0.2075789743. |
| Sphere midpoint, log loss | pass | 0.00038427511635086 | 90 | Sphere log. N=1522, baseline 0.6064197354, candidate 0.6060354603. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1522, baseline 0.2080222281, candidate 0.2078642752. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1522, baseline 0.6064197354, candidate 0.6060354603. Score 0.00038427511635086. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25658

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22658](../../question_series/browse/machine_enrichment.md#phase-22658) · [Earlier phase 22658](../../question_series/browse/machine_enrichment.md#phase-22658) (four_pass) · Follow [25659](#phase-25659) / [25660](#phase-25660)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.018017451290627 | 45 | Cross-fitted calibration. N=1656, baseline 0.2031662144, candidate 0.1851487631. |
| Evaluation Brier loss | pass | 0.024196184590779 | 69 | Evaluation. N=1674, baseline 0.2005332099, candidate 0.1763370253. |
| Evaluation squared angular loss | pass | 0.054499769890767 | 69 | Evaluation angular loss. N=1674, baseline 0.5104002525, candidate 0.4559004826. |
| Weakest evaluation block, Brier loss | pass | 0.012573718263399 | 69 | Four block gains 0.0228435, 0.01257372, 0.02867984, 0.03243025. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2031662144, candidate 0.1851487631. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0228435, 0.01257372, 0.02867984, 0.03243025. Score 0.012573718263399. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25659 and 25660. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25659

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25658](#phase-25658) · [Earlier phase 22659](../../question_series/browse/machine_compression.md#phase-22659) (four_fail) · Follow [25661](#phase-25661)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0078674948240166 | 69 | Clue absent 32/70, present 31/69; direction -1. |
| Evaluation rate difference | fail | 0.052777777777778 | 72 | Clue absent 32/80, present 25/72; direction -1. |
| Matched evaluation difference | fail | 0.052202380952381 | 152 | Matched 152/152 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.038888888888889 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 32/70, present 31/69; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.038888888888889. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25661. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25660

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25658](#phase-25658) · [Earlier phase 22660](../../question_series/browse/machine_sphere.md#phase-22660) (four_fail) · Follow [25662](#phase-25662)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31966268327824 | 437 | Clue absent 219/437, present 196/1080; direction -1. |
| Evaluation rate difference | pass | 0.37142945013038 | 409 | Clue absent 221/409, present 188/1113; direction -1. |
| Matched evaluation difference | pass | 0.36908874078424 | 1522 | Matched 1522/1522 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36898446235532 | 409 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 219/437, present 196/1080; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36898446235532. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25662. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25661

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25659](#phase-25659) · [Earlier phase 22661](../../question_series/browse/machine_erasure.md#phase-22661) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.011721060427206 | 22 | Ordinary brier. N=152, baseline 0.2404900769, candidate 0.2522111374. |
| Ordinary midpoint, log loss | fail | -0.023760845653306 | 22 | Ordinary log. N=152, baseline 0.6740777288, candidate 0.6978385744. |
| Sphere midpoint, Brier loss | fail | -0.012387723069432 | 22 | Sphere brier. N=152, baseline 0.2404900234, candidate 0.2528777464. |
| Sphere midpoint, log loss | fail | -0.025162484119303 | 22 | Sphere log. N=152, baseline 0.6740776207, candidate 0.6992401048. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=152, baseline 0.2404900769, candidate 0.2522111374. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=152, baseline 0.6740776207, candidate 0.6992401048. Score -0.025162484119303. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25662

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25660](#phase-25660) · [Earlier phase 22662](../../question_series/browse/machine_overlap.md#phase-22662) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00045301585588942 | 90 | Ordinary brier. N=1522, baseline 0.1782159499, candidate 0.1777629341. |
| Ordinary midpoint, log loss | pass | 0.0011141114833076 | 90 | Ordinary log. N=1522, baseline 0.5380443279, candidate 0.5369302164. |
| Sphere midpoint, Brier loss | pass | 0.00048952373352348 | 90 | Sphere brier. N=1522, baseline 0.1783416402, candidate 0.1778521165. |
| Sphere midpoint, log loss | pass | 0.0012140926263624 | 90 | Sphere log. N=1522, baseline 0.5382053671, candidate 0.5369912744. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [the two actions commuting] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1522, baseline 0.1782159499, candidate 0.1777629341. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1522, baseline 0.5382053671, candidate 0.5369912744. Score 0.0012140926263624. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25663

Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22663](../../question_series/browse/machine_enrichment.md#phase-22663) · [Earlier phase 22663](../../question_series/browse/machine_enrichment.md#phase-22663) (four_fail) · Follow [25664](#phase-25664) / [25665](#phase-25665)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00012815983635353 | 70 | Cross-fitted calibration. N=1656, baseline 0.157745805, candidate 0.1578739648. |
| Evaluation Brier loss | fail | -6.5853487184159e-05 | 106 | Evaluation. N=1674, baseline 0.159876311, candidate 0.1599421645. |
| Evaluation squared angular loss | fail | -0.00046587049015279 | 106 | Evaluation angular loss. N=1674, baseline 0.4050493446, candidate 0.4055152151. |
| Weakest evaluation block, Brier loss | fail | -0.00018694372100947 | 106 | Four block gains -2.660478e-05, -6.513589e-05, 1.76358e-05, -0.0001869437. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.157745805, candidate 0.1578739648. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [second action having a fixed point]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -2.660478e-05, -6.513589e-05, 1.76358e-05, -0.0001869437. Score -0.00018694372100947. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25664 and 25665. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25664

Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25663](#phase-25663) · [Earlier phase 22664](../../question_series/browse/machine_compression.md#phase-22664) (four_fail) · Follow [25666](#phase-25666)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 106 | Clue absent 0/106, present 0/264; direction +1. |
| Evaluation rate difference | fail | 0 | 110 | Clue absent 0/110, present 0/249; direction +1. |
| Matched evaluation difference | fail | 0 | 359 | Matched 359/359 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0090909090909091 | 110 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/106, present 0/264; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [second action having a fixed point], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0090909090909091. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25666. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25665

Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25663](#phase-25663) · [Earlier phase 22665](../../question_series/browse/machine_sphere.md#phase-22665) (four_pass) · Follow [25667](#phase-25667)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.012055267702936 | 386 | Clue absent 280/386, present 642/900; direction -1. |
| Evaluation rate difference | fail | -0.011403031744953 | 376 | Clue absent 266/376, present 675/939; direction -1. |
| Matched evaluation difference | fail | -0.015367080146536 | 1315 | Matched 1315/1315 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.014062606213038 | 376 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 280/386, present 642/900; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [second action having a fixed point], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.014062606213038. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25667. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25666

Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25664](#phase-25664) · [Earlier phase 22666](../../question_series/browse/machine_erasure.md#phase-22666) (mixed)

**Conclusion** · Supported — Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.4548934739763e-07 | 79 | Ordinary brier. N=359, baseline 4.590727361e-06, candidate 5.136216709e-06. |
| Ordinary midpoint, log loss | fail | -1.0751465191959e-05 | 79 | Ordinary log. N=359, baseline 0.002046390369, candidate 0.002057141834. |
| Sphere midpoint, Brier loss | fail | -2.6082146728442e-07 | 79 | Sphere brier. N=359, baseline 4.123958032e-06, candidate 4.384779499e-06. |
| Sphere midpoint, log loss | pass | 1.2529936109819e-05 | 79 | Sphere log. N=359, baseline 0.00196181559, candidate 0.001949285654. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=359, baseline 4.590727361e-06, candidate 5.136216709e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [first action merging states]. Third clue [second action having a fixed point]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=359, baseline 0.00196181559, candidate 0.001949285654. Score 1.2529936109819e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 1. Equivalent UAD sphere point (0, 0.24615384615385, -0.96923076923077).

## Phase 25667

Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25665](#phase-25665) · [Earlier phase 22667](../../question_series/browse/machine_overlap.md#phase-22667) (incomplete)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00011907646718967 | 275 | Ordinary brier. N=1315, baseline 0.2035565418, candidate 0.2036756183. |
| Ordinary midpoint, log loss | fail | -0.00029802292496872 | 275 | Ordinary log. N=1315, baseline 0.5971581292, candidate 0.5974561522. |
| Sphere midpoint, Brier loss | fail | -0.00012028895531518 | 275 | Sphere brier. N=1315, baseline 0.2035565992, candidate 0.2036768882. |
| Sphere midpoint, log loss | fail | -0.00030111473491268 | 275 | Sphere log. N=1315, baseline 0.5971582722, candidate 0.5974593869. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1315, baseline 0.2035565418, candidate 0.2036756183. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the two actions commuting]. Third clue [second action having a fixed point]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1315, baseline 0.5971582722, candidate 0.5974593869. Score -0.00030111473491268. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25668

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22668](../../question_series/browse/machine_enrichment.md#phase-22668) · [Earlier phase 22668](../../question_series/browse/machine_enrichment.md#phase-22668) (four_pass) · Follow [25669](#phase-25669) / [25670](#phase-25670)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0023967685758999 | 50 | Cross-fitted calibration. N=1656, baseline 0.1754955396, candidate 0.173098771. |
| Evaluation Brier loss | pass | 0.0015042361895436 | 79 | Evaluation. N=1674, baseline 0.1738960392, candidate 0.172391803. |
| Evaluation squared angular loss | pass | 0.00390662593792 | 79 | Evaluation angular loss. N=1674, baseline 0.4481072643, candidate 0.4442006383. |
| Weakest evaluation block, Brier loss | fail | -0.00095446269882873 | 79 | Four block gains 0.002953928, -0.0009544627, 0.003518991, 0.0005233136. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1754955396, candidate 0.173098771. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [first action merging states]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002953928, -0.0009544627, 0.003518991, 0.0005233136. Score -0.00095446269882873. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25669 and 25670. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25669

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25668](#phase-25668) · [Earlier phase 22669](../../question_series/browse/machine_compression.md#phase-22669) (four_fail) · Follow [25671](#phase-25671)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24998912523381 | 79 | Clue absent 64/79, present 163/291; direction -1. |
| Evaluation rate difference | pass | 0.23122926488563 | 83 | Clue absent 64/83, present 149/276; direction -1. |
| Matched evaluation difference | pass | 0.24562599952775 | 359 | Matched 359/359 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21918107211455 | 83 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 64/79, present 163/291; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [first action merging states], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21918107211455. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25671. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25670

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25668](#phase-25668) · [Earlier phase 22670](../../question_series/browse/machine_sphere.md#phase-22670) (four_fail) · Follow [25672](#phase-25672)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.062721257843209 | 287 | Clue absent 70/287, present 181/999; direction -1. |
| Evaluation rate difference | fail | 0.0050113404543784 | 316 | Clue absent 62/316, present 191/999; direction -1. |
| Matched evaluation difference | fail | 0.013550532814773 | 1315 | Matched 1315/1315 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0018467834923531 | 316 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 70/287, present 181/999; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [first action merging states], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0018467834923531. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25672. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25671

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25669](#phase-25669) · [Earlier phase 22671](../../question_series/browse/machine_erasure.md#phase-22671) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.01017178078131 | 23 | Ordinary brier. N=359, baseline 0.2343369049, candidate 0.2241651241. |
| Ordinary midpoint, log loss | pass | 0.022077651773386 | 23 | Ordinary log. N=359, baseline 0.6604640748, candidate 0.6383864231. |
| Sphere midpoint, Brier loss | pass | 0.010649515186383 | 23 | Sphere brier. N=359, baseline 0.2342109575, candidate 0.2235614423. |
| Sphere midpoint, log loss | pass | 0.02334544203031 | 23 | Sphere log. N=359, baseline 0.6601534074, candidate 0.6368079654. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=359, baseline 0.2343369049, candidate 0.2241651241. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [first action merging states]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=359, baseline 0.6601534074, candidate 0.6368079654. Score 0.02334544203031. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25672

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25670](#phase-25670) · [Earlier phase 22672](../../question_series/browse/machine_overlap.md#phase-22672) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012011005125643 | 275 | Ordinary brier. N=1315, baseline 0.1555178015, candidate 0.154316701. |
| Ordinary midpoint, log loss | pass | 0.0040042273822337 | 275 | Ordinary log. N=1315, baseline 0.4900924896, candidate 0.4860882622. |
| Sphere midpoint, Brier loss | pass | 0.001224286189988 | 275 | Sphere brier. N=1315, baseline 0.1555123354, candidate 0.1542880492. |
| Sphere midpoint, log loss | pass | 0.0040980207661286 | 275 | Sphere log. N=1315, baseline 0.4900766286, candidate 0.4859786078. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [at least one state permitting either reply] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1315, baseline 0.1555178015, candidate 0.154316701. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the two actions commuting]. Third clue [first action merging states]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1315, baseline 0.4900766286, candidate 0.4859786078. Score 0.0040980207661286. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
