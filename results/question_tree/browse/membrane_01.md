# Membrane network and sham pulses · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24973

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21973](../../question_series/browse/membrane_enrichment.md#phase-21973) · [Earlier phase 21973](../../question_series/browse/membrane_enrichment.md#phase-21973) (four_pass) · Follow [24974](#phase-24974) / [24975](#phase-24975)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00073344559954727 | 19 | Cross-fitted calibration. N=399, baseline 0.2339927817, candidate 0.2332593361. |
| Evaluation Brier loss | fail | -0.0017052737545268 | 31 | Evaluation. N=369, baseline 0.2404609612, candidate 0.242166235. |
| Evaluation squared angular loss | fail | -0.0018062172939559 | 31 | Evaluation angular loss. N=369, baseline 0.5916006057, candidate 0.593406823. |
| Weakest evaluation block, Brier loss | fail | -0.0078455719382124 | 31 | Four block gains -0.0003277397, -0.004447768, 0.006988739, -0.007845572. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2339927817, candidate 0.2332593361. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an 18 ms pulse interval]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0003277397, -0.004447768, 0.006988739, -0.007845572. Score -0.0078455719382124. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24974 and 24975. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24974

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24973](#phase-24973) · [Earlier phase 21974](../../question_series/browse/membrane_compression.md#phase-21974) (four_fail) · Follow [24976](#phase-24976)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15412186379928 | 31 | Clue absent 28/63, present 9/31; direction -1. |
| Evaluation rate difference | fail | -0.038694638694639 | 33 | Clue absent 29/65, present 16/33; direction -1. |
| Matched evaluation difference | fail | -0.061417748917749 | 94 | Matched 94/98 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.068997668997669 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 28/63, present 9/31; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.068997668997669. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24976. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24975

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24973](#phase-24973) · [Earlier phase 21975](../../question_series/browse/membrane_sphere.md#phase-21975) (mixed) · Follow [24977](#phase-24977)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.06061929722384 | 101 | Clue absent 77/204, present 32/101; direction -1. |
| Evaluation rate difference | fail | 0.042796092796093 | 91 | Clue absent 71/180, present 32/91; direction -1. |
| Matched evaluation difference | fail | 0.043859813552737 | 271 | Matched 271/271 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.031807081807082 | 91 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 77/204, present 32/101; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.031807081807082. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24977. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24976

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24974](#phase-24974) · [Earlier phase 21976](../../question_series/browse/membrane_erasure.md#phase-21976) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00184865226341 | 11 | Ordinary brier. N=98, baseline 0.2549624892, candidate 0.2568111415. |
| Ordinary midpoint, log loss | fail | -0.003941385660295 | 11 | Ordinary log. N=98, baseline 0.7037911701, candidate 0.7077325558. |
| Sphere midpoint, Brier loss | fail | -0.0019003235997228 | 11 | Sphere brier. N=98, baseline 0.2550434766, candidate 0.2569438002. |
| Sphere midpoint, log loss | fail | -0.0040651764850279 | 11 | Sphere log. N=98, baseline 0.7039696888, candidate 0.7080348653. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=98, baseline 0.2549624892, candidate 0.2568111415. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=98, baseline 0.7039696888, candidate 0.7080348653. Score -0.0040651764850279. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24977

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24975](#phase-24975) · [Earlier phase 21977](../../question_series/browse/membrane_overlap.md#phase-21977) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0017876693539615 | 71 | Ordinary brier. N=271, baseline 0.2357360132, candidate 0.2375236825. |
| Ordinary midpoint, log loss | fail | -0.0038541670798791 | 71 | Ordinary log. N=271, baseline 0.6643561779, candidate 0.6682103449. |
| Sphere midpoint, Brier loss | fail | -0.0017785459795047 | 71 | Sphere brier. N=271, baseline 0.235738294, candidate 0.23751684. |
| Sphere midpoint, log loss | fail | -0.0038355841458535 | 71 | Sphere log. N=271, baseline 0.6643611875, candidate 0.6681967717. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=271, baseline 0.2357360132, candidate 0.2375236825. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a ring topology]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=271, baseline 0.6643611875, candidate 0.6681967717. Score -0.0038355841458535. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24978

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21978](../../question_series/browse/membrane_enrichment.md#phase-21978) · [Earlier phase 21978](../../question_series/browse/membrane_enrichment.md#phase-21978) (mixed) · Follow [24979](#phase-24979) / [24980](#phase-24980)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00094511659868557 | 19 | Cross-fitted calibration. N=399, baseline 0.1983812147, candidate 0.1974360981. |
| Evaluation Brier loss | fail | -0.00088985348828752 | 31 | Evaluation. N=369, baseline 0.2181456851, candidate 0.2190355386. |
| Evaluation squared angular loss | fail | -0.0013555471589323 | 31 | Evaluation angular loss. N=369, baseline 0.5352218772, candidate 0.5365774244. |
| Weakest evaluation block, Brier loss | fail | -0.0065932055875278 | 31 | Four block gains 0.001305741, -0.002333179, 0.004947235, -0.006593206. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1983812147, candidate 0.1974360981. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an 18 ms pulse interval]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.001305741, -0.002333179, 0.004947235, -0.006593206. Score -0.0065932055875278. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24979 and 24980. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24979

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24978](#phase-24978) · [Earlier phase 21979](../../question_series/browse/membrane_compression.md#phase-21979) (four_fail) · Follow [24981](#phase-24981)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12442396313364 | 31 | Clue absent 18/63, present 5/31; direction -1. |
| Evaluation rate difference | fail | -0.040559440559441 | 33 | Clue absent 21/65, present 12/33; direction -1. |
| Matched evaluation difference | fail | -0.067595598845599 | 94 | Matched 94/98 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.070862470862471 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 18/63, present 5/31; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.070862470862471. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24981. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24980

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24978](#phase-24978) · [Earlier phase 21980](../../question_series/browse/membrane_sphere.md#phase-21980) (mixed) · Follow [24982](#phase-24982)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.056493884682586 | 101 | Clue absent 60/204, present 24/101; direction -1. |
| Evaluation rate difference | fail | 0.047496947496947 | 91 | Clue absent 58/180, present 25/91; direction -1. |
| Matched evaluation difference | fail | 0.037494349910905 | 271 | Matched 271/271 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.036507936507937 | 91 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 60/204, present 24/101; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an 18 ms pulse interval], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.036507936507937. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24982. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24981

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24979](#phase-24979) · [Earlier phase 21981](../../question_series/browse/membrane_erasure.md#phase-21981) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0027092849385694 | 11 | Ordinary brier. N=98, baseline 0.2329608255, candidate 0.2356701104. |
| Ordinary midpoint, log loss | fail | -0.0084207693886693 | 11 | Ordinary log. N=98, baseline 0.6639247482, candidate 0.6723455176. |
| Sphere midpoint, Brier loss | fail | -0.0030262908752873 | 11 | Sphere brier. N=98, baseline 0.2331110585, candidate 0.2361373494. |
| Sphere midpoint, log loss | fail | -0.0095421563144173 | 11 | Sphere log. N=98, baseline 0.6643702017, candidate 0.673912358. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=98, baseline 0.2329608255, candidate 0.2356701104. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=98, baseline 0.6643702017, candidate 0.673912358. Score -0.0095421563144173. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24982

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24980](#phase-24980) · [Earlier phase 21982](../../question_series/browse/membrane_overlap.md#phase-21982) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014135864551558 | 85 | Ordinary brier. N=271, baseline 0.2129479741, candidate 0.2115343876. |
| Ordinary midpoint, log loss | pass | 0.0035719990968515 | 85 | Ordinary log. N=271, baseline 0.6172540094, candidate 0.6136820103. |
| Sphere midpoint, Brier loss | pass | 0.0014173953025633 | 85 | Sphere brier. N=271, baseline 0.2129525613, candidate 0.211535166. |
| Sphere midpoint, log loss | pass | 0.003584603911238 | 85 | Sphere log. N=271, baseline 0.6172656184, candidate 0.6136810145. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=271, baseline 0.2129479741, candidate 0.2115343876. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [receiver-localized potassium]. Third clue [an 18 ms pulse interval]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=271, baseline 0.6172656184, candidate 0.6136810145. Score 0.003584603911238. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24983

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21983](../../question_series/browse/membrane_enrichment.md#phase-21983) · [Earlier phase 21983](../../question_series/browse/membrane_enrichment.md#phase-21983) (four_fail) · Follow [24984](#phase-24984) / [24985](#phase-24985)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0031427024988217 | 19 | Cross-fitted calibration. N=399, baseline 0.2262780078, candidate 0.2231353053. |
| Evaluation Brier loss | pass | 0.0044752855155701 | 31 | Evaluation. N=369, baseline 0.2458334203, candidate 0.2413581348. |
| Evaluation squared angular loss | pass | 0.010194344013947 | 31 | Evaluation angular loss. N=369, baseline 0.5964694694, candidate 0.5862751253. |
| Weakest evaluation block, Brier loss | fail | -0.0093558468712104 | 31 | Four block gains 0.004194093, 0.01589833, 0.004916954, -0.009355847. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2262780078, candidate 0.2231353053. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.004194093, 0.01589833, 0.004916954, -0.009355847. Score -0.0093558468712104. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24984 and 24985. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24984

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24983](#phase-24983) · [Earlier phase 21984](../../question_series/browse/membrane_compression.md#phase-21984) (mixed) · Follow [24986](#phase-24986)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2258064516129 | 31 | Clue absent 2/31, present 9/31; direction +1. |
| Evaluation rate difference | pass | 0.24242424242424 | 33 | Clue absent 8/33, present 16/33; direction +1. |
| Matched evaluation difference | pass | 0.22427983539095 | 64 | Matched 64/66 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21212121212121 | 33 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 2/31, present 9/31; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21212121212121. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24986. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24985

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24983](#phase-24983) · [Earlier phase 21985](../../question_series/browse/membrane_sphere.md#phase-21985) (mixed) · Follow [24987](#phase-24987)

**Conclusion** · Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13412228796844 | 168 | Clue absent 56/168, present 79/169; direction +1. |
| Evaluation rate difference | fail | 0.095111537120948 | 151 | Clue absent 55/152, present 69/151; direction +1. |
| Matched evaluation difference | pass | 0.10026332841829 | 303 | Matched 303/303 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.088489020564657 | 151 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 56/168, present 79/169; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.088489020564657. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24987. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24986

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24984](#phase-24984) · [Earlier phase 21986](../../question_series/browse/membrane_erasure.md#phase-21986) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0063658920678771 | 9 | Ordinary brier. N=66, baseline 0.2530419676, candidate 0.2594078597. |
| Ordinary midpoint, log loss | fail | -0.01762562885679 | 9 | Ordinary log. N=66, baseline 0.7167380303, candidate 0.7343636592. |
| Sphere midpoint, Brier loss | fail | -0.0058502750552604 | 9 | Sphere brier. N=66, baseline 0.254163438, candidate 0.260013713. |
| Sphere midpoint, log loss | fail | -0.016292657618003 | 9 | Sphere log. N=66, baseline 0.7207491105, candidate 0.7370417681. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=66, baseline 0.2530419676, candidate 0.2594078597. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [receiver-localized potassium]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=66, baseline 0.7207491105, candidate 0.7370417681. Score -0.016292657618003. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24987

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24985](#phase-24985) · [Earlier phase 21987](../../question_series/browse/membrane_overlap.md#phase-21987) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0019999702178774 | 38 | Ordinary brier. N=303, baseline 0.239774401, candidate 0.2417743712. |
| Ordinary midpoint, log loss | fail | -0.0039992889765887 | 38 | Ordinary log. N=303, baseline 0.6724519319, candidate 0.6764512209. |
| Sphere midpoint, Brier loss | fail | -0.0019889127777586 | 38 | Sphere brier. N=303, baseline 0.2397760138, candidate 0.2417649266. |
| Sphere midpoint, log loss | fail | -0.0039758500829071 | 38 | Sphere log. N=303, baseline 0.6724550082, candidate 0.6764308583. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=303, baseline 0.239774401, candidate 0.2417743712. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=303, baseline 0.6724550082, candidate 0.6764308583. Score -0.0039758500829071. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24988

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21988](../../question_series/browse/membrane_enrichment.md#phase-21988) · [Earlier phase 21988](../../question_series/browse/membrane_enrichment.md#phase-21988) (four_fail) · Follow [24989](#phase-24989) / [24990](#phase-24990)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0014013947154489 | 7 | Cross-fitted calibration. N=399, baseline 0.1928750117, candidate 0.191473617. |
| Evaluation Brier loss | pass | 0.002239372047613 | 18 | Evaluation. N=369, baseline 0.2218774457, candidate 0.2196380736. |
| Evaluation squared angular loss | pass | 0.0033836618736589 | 18 | Evaluation angular loss. N=369, baseline 0.5396216016, candidate 0.5362379397. |
| Weakest evaluation block, Brier loss | fail | -0.0015835588145046 | 18 | Four block gains -0.001583559, 0.0006739784, 0.0033278, 0.006406052. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1928750117, candidate 0.191473617. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001583559, 0.0006739784, 0.0033278, 0.006406052. Score -0.0015835588145046. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24989 and 24990. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24989

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24988](#phase-24988) · [Earlier phase 21989](../../question_series/browse/membrane_compression.md#phase-21989) (mixed) · Follow [24991](#phase-24991)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0025252525252525 | 18 | Clue absent 5/44, present 2/18; direction -1. |
| Evaluation rate difference | pass | 0.2032967032967 | 14 | Clue absent 18/52, present 2/14; direction -1. |
| Matched evaluation difference | pass | 0.20766488413547 | 51 | Matched 51/66 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13186813186813 | 14 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 5/44, present 2/18; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13186813186813. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24991. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 24990

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24988](#phase-24988) · [Earlier phase 21990](../../question_series/browse/membrane_sphere.md#phase-21990) (mixed) · Follow [24992](#phase-24992)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13120567375887 | 94 | Clue absent 81/243, present 19/94; direction -1. |
| Evaluation rate difference | pass | 0.11449942462601 | 66 | Clue absent 81/237, present 15/66; direction -1. |
| Matched evaluation difference | pass | 0.10671373204772 | 303 | Matched 303/303 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.099347909474492 | 66 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 81/243, present 19/94; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.099347909474492. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24992. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24991

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24989](#phase-24989) · [Earlier phase 21991](../../question_series/browse/membrane_erasure.md#phase-21991) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.002756854450369 | 18 | Ordinary brier. N=66, baseline 0.2444315509, candidate 0.2416746965. |
| Ordinary midpoint, log loss | pass | 0.0096457452851344 | 18 | Ordinary log. N=66, baseline 0.7303209378, candidate 0.7206751925. |
| Sphere midpoint, Brier loss | pass | 0.0024010460461432 | 18 | Sphere brier. N=66, baseline 0.2444336527, candidate 0.2420326067. |
| Sphere midpoint, log loss | pass | 0.0079883918931999 | 18 | Sphere log. N=66, baseline 0.7303307688, candidate 0.7223423769. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=66, baseline 0.2444315509, candidate 0.2416746965. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=66, baseline 0.7303307688, candidate 0.7223423769. Score 0.0079883918931999. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24992

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24990](#phase-24990) · [Earlier phase 21992](../../question_series/browse/membrane_overlap.md#phase-21992) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0017744601771603 | 46 | Ordinary brier. N=303, baseline 0.2148741147, candidate 0.2130996545. |
| Ordinary midpoint, log loss | pass | 0.0050087688108784 | 46 | Ordinary log. N=303, baseline 0.6206188795, candidate 0.6156101107. |
| Sphere midpoint, Brier loss | pass | 0.0019300590188635 | 46 | Sphere brier. N=303, baseline 0.2148655913, candidate 0.2129355322. |
| Sphere midpoint, log loss | pass | 0.0055518354241041 | 46 | Sphere log. N=303, baseline 0.6205941418, candidate 0.6150423064. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=303, baseline 0.2148741147, candidate 0.2130996545. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=303, baseline 0.6205941418, candidate 0.6150423064. Score 0.0055518354241041. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24993

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21993](../../question_series/browse/membrane_enrichment.md#phase-21993) · [Earlier phase 21993](../../question_series/browse/membrane_enrichment.md#phase-21993) (mixed) · Follow [24994](#phase-24994) / [24995](#phase-24995)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0021935112677459 | 11 | Cross-fitted calibration. N=399, baseline 0.2342747086, candidate 0.2320811973. |
| Evaluation Brier loss | pass | 0.0048926257755751 | 16 | Evaluation. N=369, baseline 0.2419789315, candidate 0.2370863057. |
| Evaluation squared angular loss | pass | 0.012809291814479 | 16 | Evaluation angular loss. N=369, baseline 0.5940644577, candidate 0.5812551659. |
| Weakest evaluation block, Brier loss | fail | -0.0045902207358109 | 16 | Four block gains 0.003735866, 0.01432255, 0.004061259, -0.004590221. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2342747086, candidate 0.2320811973. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003735866, 0.01432255, 0.004061259, -0.004590221. Score -0.0045902207358109. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24994 and 24995. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24994

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24993](#phase-24993) · [Earlier phase 21994](../../question_series/browse/membrane_compression.md#phase-21994) (mixed) · Follow [24996](#phase-24996)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29637096774194 | 16 | Clue absent 3/16, present 15/31; direction +1. |
| Evaluation rate difference | pass | 0.25183823529412 | 17 | Clue absent 7/32, present 8/17; direction +1. |
| Matched evaluation difference | pass | 0.26519097222222 | 47 | Matched 47/49 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19301470588235 | 17 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 3/16, present 15/31; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19301470588235. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 24996. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24995

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24993](#phase-24993) · [Earlier phase 21995](../../question_series/browse/membrane_sphere.md#phase-21995) (mixed) · Follow [24997](#phase-24997)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13140621463446 | 169 | Clue absent 55/183, present 73/169; direction +1. |
| Evaluation rate difference | fail | 0.095064772415952 | 153 | Clue absent 56/153, present 77/167; direction +1. |
| Matched evaluation difference | fail | 0.094202513013406 | 320 | Matched 320/320 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.088528824703534 | 153 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 55/183, present 73/169; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.088528824703534. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24997. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24996

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24994](#phase-24994) · [Earlier phase 21996](../../question_series/browse/membrane_erasure.md#phase-21996) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00080016828874185 | 6 | Ordinary brier. N=49, baseline 0.2023455986, candidate 0.2031457669. |
| Ordinary midpoint, log loss | pass | 0.00012284245900374 | 6 | Ordinary log. N=49, baseline 0.5936722612, candidate 0.5935494187. |
| Sphere midpoint, Brier loss | fail | -5.132585653525e-05 | 6 | Sphere brier. N=49, baseline 0.2019522536, candidate 0.2020035794. |
| Sphere midpoint, log loss | pass | 0.0025032162772672 | 6 | Sphere log. N=49, baseline 0.5927209391, candidate 0.5902177228. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=49, baseline 0.2023455986, candidate 0.2031457669. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=49, baseline 0.5927209391, candidate 0.5902177228. Score 0.0025032162772672. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 24997

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24995](#phase-24995) · [Earlier phase 21997](../../question_series/browse/membrane_overlap.md#phase-21997) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00052600174764991 | 53 | Ordinary brier. N=320, baseline 0.2432165346, candidate 0.2437425364. |
| Ordinary midpoint, log loss | fail | -0.0012421972564589 | 53 | Ordinary log. N=320, baseline 0.6795962885, candidate 0.6808384857. |
| Sphere midpoint, Brier loss | fail | -0.00057265686620625 | 53 | Sphere brier. N=320, baseline 0.2432446419, candidate 0.2438172988. |
| Sphere midpoint, log loss | fail | -0.0013558851789286 | 53 | Sphere log. N=320, baseline 0.6796568843, candidate 0.6810127695. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.2432165346, candidate 0.2437425364. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=320, baseline 0.6796568843, candidate 0.6810127695. Score -0.0013558851789286. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24998

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21998](../../question_series/browse/membrane_enrichment.md#phase-21998) · [Earlier phase 21998](../../question_series/browse/membrane_enrichment.md#phase-21998) (mixed) · Follow [24999](#phase-24999) / [25000](#phase-25000)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 2.8573526484083e-05 | 9 | Cross-fitted calibration. N=399, baseline 0.1981781238, candidate 0.1981495503. |
| Evaluation Brier loss | pass | 0.0036218912353393 | 13 | Evaluation. N=369, baseline 0.218167863, candidate 0.2145459717. |
| Evaluation squared angular loss | pass | 0.0055211358653244 | 13 | Evaluation angular loss. N=369, baseline 0.5355972746, candidate 0.5300761388. |
| Weakest evaluation block, Brier loss | fail | -0.0039973626986904 | 13 | Four block gains -0.003997363, 0.003733456, 0.005933753, 0.00792772. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1981781238, candidate 0.1981495503. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003997363, 0.003733456, 0.005933753, 0.00792772. Score -0.0039973626986904. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24999 and 25000. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24999

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24998](#phase-24998) · [Earlier phase 21999](../../question_series/browse/membrane_compression.md#phase-21999) (mixed) · Follow [25001](#phase-25001)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.092760180995475 | 13 | Clue absent 11/34, present 3/13; direction -1. |
| Evaluation rate difference | fail | -0.0095693779904306 | 11 | Clue absent 10/38, present 3/11; direction -1. |
| Matched evaluation difference | fail | -0.050925925925926 | 34 | Matched 34/49 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.10047846889952 | 11 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 11/34, present 3/13; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.10047846889952. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25001. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25000

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24998](#phase-24998) · [Earlier phase 22000](../../question_series/browse/membrane_sphere.md#phase-22000) (four_pass) · Follow [25002](#phase-25002)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11462450592885 | 99 | Clue absent 75/253, present 18/99; direction -1. |
| Evaluation rate difference | pass | 0.15168312258214 | 69 | Clue absent 89/251, present 14/69; direction -1. |
| Matched evaluation difference | pass | 0.1521287300401 | 320 | Matched 320/320 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13719036895895 | 69 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 75/253, present 18/99; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13719036895895. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25002. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25001

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24999](#phase-24999) · [Earlier phase 22001](../../question_series/browse/membrane_erasure.md#phase-22001) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0020177919720038 | 13 | Ordinary brier. N=49, baseline 0.197015979, candidate 0.1949981871. |
| Ordinary midpoint, log loss | pass | 0.0051556635855194 | 13 | Ordinary log. N=49, baseline 0.5835515546, candidate 0.578395891. |
| Sphere midpoint, Brier loss | pass | 0.0020942474263466 | 13 | Sphere brier. N=49, baseline 0.1970093739, candidate 0.1949151265. |
| Sphere midpoint, log loss | pass | 0.0053519926379112 | 13 | Sphere log. N=49, baseline 0.5835361567, candidate 0.578184164. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=49, baseline 0.197015979, candidate 0.1949981871. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an 18 ms pulse interval]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=49, baseline 0.5835361567, candidate 0.578184164. Score 0.0053519926379112. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25002

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25000](#phase-25000) · [Earlier phase 22002](../../question_series/browse/membrane_overlap.md#phase-22002) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0030563348949899 | 49 | Ordinary brier. N=320, baseline 0.2187249655, candidate 0.2156686306. |
| Ordinary midpoint, log loss | pass | 0.0090041412712468 | 49 | Ordinary log. N=320, baseline 0.6291119599, candidate 0.6201078186. |
| Sphere midpoint, Brier loss | pass | 0.0033307622096154 | 49 | Sphere brier. N=320, baseline 0.2187296324, candidate 0.2153988702. |
| Sphere midpoint, log loss | pass | 0.010034465103752 | 49 | Sphere log. N=320, baseline 0.6291188273, candidate 0.6190843622. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [a ring topology]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.2187249655, candidate 0.2156686306. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=320, baseline 0.6291188273, candidate 0.6190843622. Score 0.010034465103752. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25003

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22003](../../question_series/browse/membrane_enrichment.md#phase-22003) · [Earlier phase 22003](../../question_series/browse/membrane_enrichment.md#phase-22003) (four_fail) · Follow [25004](#phase-25004) / [25005](#phase-25005)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0030088449824255 | 15 | Cross-fitted calibration. N=399, baseline 0.2335936732, candidate 0.2305848283. |
| Evaluation Brier loss | pass | 0.0039294943416693 | 27 | Evaluation. N=369, baseline 0.2408427596, candidate 0.2369132653. |
| Evaluation squared angular loss | pass | 0.0094571521739247 | 27 | Evaluation angular loss. N=369, baseline 0.592249443, candidate 0.5827922908. |
| Weakest evaluation block, Brier loss | fail | -0.009418468904772 | 27 | Four block gains 0.003039898, 0.01458736, 0.00538714, -0.009418469. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2335936732, candidate 0.2305848283. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003039898, 0.01458736, 0.00538714, -0.009418469. Score -0.009418468904772. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25004 and 25005. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25004

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25003](#phase-25003) · [Earlier phase 22004](../../question_series/browse/membrane_compression.md#phase-22004) (four_fail) · Follow [25006](#phase-25006)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19312169312169 | 27 | Clue absent 6/28, present 11/27; direction +1. |
| Evaluation rate difference | pass | 0.27619047619048 | 20 | Clue absent 4/20, present 10/21; direction +1. |
| Matched evaluation difference | pass | 0.26988636363636 | 39 | Matched 39/41 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22619047619048 | 20 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 6/28, present 11/27; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22619047619048. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25006. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25005

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25003](#phase-25003) · [Earlier phase 22005](../../question_series/browse/membrane_sphere.md#phase-22005) (mixed) · Follow [25007](#phase-25007)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14099313795085 | 171 | Clue absent 52/171, present 77/173; direction +1. |
| Evaluation rate difference | pass | 0.10254694181075 | 163 | Clue absent 59/165, present 75/163; direction +1. |
| Matched evaluation difference | pass | 0.1057561175442 | 328 | Matched 328/328 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.096411972485592 | 163 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 52/171, present 77/173; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [mean added potassium of at least 0.4 mM], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.096411972485592. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25007. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25006

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25004](#phase-25004) · [Earlier phase 22006](../../question_series/browse/membrane_erasure.md#phase-22006) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.003552945980682 | 5 | Ordinary brier. N=41, baseline 0.214808805, candidate 0.218361751. |
| Ordinary midpoint, log loss | fail | -0.0083680134217617 | 5 | Ordinary log. N=41, baseline 0.6187724302, candidate 0.6271404436. |
| Sphere midpoint, Brier loss | fail | -0.0035095275966671 | 5 | Sphere brier. N=41, baseline 0.214817771, candidate 0.2183272986. |
| Sphere midpoint, log loss | fail | -0.0082844323239858 | 5 | Sphere log. N=41, baseline 0.6187623733, candidate 0.6270468056. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=41, baseline 0.214808805, candidate 0.218361751. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=41, baseline 0.6187623733, candidate 0.6270468056. Score -0.0082844323239858. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25007

Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25005](#phase-25005) · [Earlier phase 22007](../../question_series/browse/membrane_overlap.md#phase-22007) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss. Failed — Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.2974897184936e-05 | 55 | Ordinary brier. N=328, baseline 0.2403852633, candidate 0.2403722884. |
| Ordinary midpoint, log loss | pass | 1.479741280197e-05 | 55 | Ordinary log. N=328, baseline 0.6737173037, candidate 0.6737025063. |
| Sphere midpoint, Brier loss | fail | -5.7911113890419e-07 | 55 | Sphere brier. N=328, baseline 0.2404042974, candidate 0.2404048766. |
| Sphere midpoint, log loss | fail | -1.7965386142071e-05 | 55 | Sphere log. N=328, baseline 0.6737578872, candidate 0.6737758526. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss. Failed — Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=328, baseline 0.2403852633, candidate 0.2403722884. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [mean added potassium of at least 0.4 mM]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=328, baseline 0.6737578872, candidate 0.6737758526. Score -1.7965386142071e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 25008

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22008](../../question_series/browse/membrane_enrichment.md#phase-22008) · [Earlier phase 22008](../../question_series/browse/membrane_enrichment.md#phase-22008) (four_fail) · Follow [25009](#phase-25009) / [25010](#phase-25010)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 4.8628581477389e-05 | 9 | Cross-fitted calibration. N=399, baseline 0.1979335475, candidate 0.1978849189. |
| Evaluation Brier loss | fail | -0.0038543123675079 | 13 | Evaluation. N=369, baseline 0.2159564097, candidate 0.2198107221. |
| Evaluation squared angular loss | fail | -0.0049304048933805 | 13 | Evaluation angular loss. N=369, baseline 0.5318440781, candidate 0.536774483. |
| Weakest evaluation block, Brier loss | fail | -0.0071575638449127 | 13 | Four block gains 0.0004980675, -0.002226285, -0.007157564, -0.006461818. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1979335475, candidate 0.1978849189. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a ring topology]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0004980675, -0.002226285, -0.007157564, -0.006461818. Score -0.0071575638449127. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25009 and 25010. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25009

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25008](#phase-25008) · [Earlier phase 22009](../../question_series/browse/membrane_compression.md#phase-22009) (four_fail) · Follow [25011](#phase-25011)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.04029304029304 | 13 | Clue absent 8/42, present 3/13; direction +1. |
| Evaluation rate difference | pass | 0.10606060606061 | 11 | Clue absent 5/30, present 3/11; direction +1. |
| Matched evaluation difference | pass | 0.17748917748918 | 27 | Matched 27/41 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.015151515151515 | 11 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 8/42, present 3/13; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.015151515151515. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25011. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 25010

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25008](#phase-25008) · [Earlier phase 22010](../../question_series/browse/membrane_sphere.md#phase-22010) (four_pass) · Follow [25012](#phase-25012)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12372769332452 | 89 | Clue absent 63/255, present 33/89; direction +1. |
| Evaluation rate difference | fail | -0.033551929235931 | 79 | Clue absent 84/249, present 24/79; direction +1. |
| Matched evaluation difference | fail | -0.034240088927744 | 328 | Matched 328/328 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.046210157084032 | 79 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 63/255, present 33/89; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a ring topology], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.046210157084032. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25012. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25011

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25009](#phase-25009) · [Earlier phase 22011](../../question_series/browse/membrane_erasure.md#phase-22011) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0009141894989155 | 13 | Ordinary brier. N=41, baseline 0.156274193, candidate 0.1571883825. |
| Ordinary midpoint, log loss | fail | -0.0027265986143028 | 13 | Ordinary log. N=41, baseline 0.4912618707, candidate 0.4939884694. |
| Sphere midpoint, Brier loss | fail | -0.00090422107099533 | 13 | Sphere brier. N=41, baseline 0.1562828924, candidate 0.1571871134. |
| Sphere midpoint, log loss | fail | -0.0026982374882979 | 13 | Sphere log. N=41, baseline 0.4912864392, candidate 0.4939846766. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=41, baseline 0.156274193, candidate 0.1571883825. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [mean added potassium of at least 0.4 mM]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=41, baseline 0.4912864392, candidate 0.4939846766. Score -0.0026982374882979. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25012

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25010](#phase-25010) · [Earlier phase 22012](../../question_series/browse/membrane_overlap.md#phase-22012) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00025793674348737 | 31 | Ordinary brier. N=328, baseline 0.2248610699, candidate 0.2251190066. |
| Ordinary midpoint, log loss | fail | -0.00083353637620509 | 31 | Ordinary log. N=328, baseline 0.6434725765, candidate 0.6443061129. |
| Sphere midpoint, Brier loss | fail | -0.00031120304979704 | 31 | Sphere brier. N=328, baseline 0.2248691512, candidate 0.2251803542. |
| Sphere midpoint, log loss | fail | -0.00098256940481967 | 31 | Sphere log. N=328, baseline 0.6434960434, candidate 0.6444786128. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [coupling of at least one model unit] and [receiver-localized potassium]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=328, baseline 0.2248610699, candidate 0.2251190066. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an 18 ms pulse interval]. Third clue [a ring topology]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=328, baseline 0.6434960434, candidate 0.6444786128. Score -0.00098256940481967. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25013

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22013](../../question_series/browse/membrane_enrichment.md#phase-22013) · [Earlier phase 22013](../../question_series/browse/membrane_enrichment.md#phase-22013) (four_pass) · Follow [25014](#phase-25014) / [25015](#phase-25015)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0025461528490967 | 19 | Cross-fitted calibration. N=399, baseline 0.2330835936, candidate 0.2305374407. |
| Evaluation Brier loss | fail | -0.0025079576838464 | 31 | Evaluation. N=369, baseline 0.2411536997, candidate 0.2436616574. |
| Evaluation squared angular loss | pass | 0.00012380653643473 | 31 | Evaluation angular loss. N=369, baseline 0.5924605867, candidate 0.5923367802. |
| Weakest evaluation block, Brier loss | fail | -0.0093802693330965 | 31 | Four block gains 0.004261581, -0.009380269, -0.002748585, 4.993141e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.2330835936, candidate 0.2305374407. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [coupling of at least one model unit]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.004261581, -0.009380269, -0.002748585, 4.993141e-05. Score -0.0093802693330965. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25014 and 25015. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 25014

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25013](#phase-25013) · [Earlier phase 22014](../../question_series/browse/membrane_compression.md#phase-22014) (four_fail) · Follow [25016](#phase-25016)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25513196480938 | 31 | Clue absent 18/33, present 9/31; direction -1. |
| Evaluation rate difference | fail | -0.097751710654936 | 31 | Clue absent 12/31, present 16/33; direction -1. |
| Matched evaluation difference | fail | -0.11904761904762 | 60 | Matched 60/64 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.13000977517107 | 31 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 18/33, present 9/31; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.13000977517107. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25016. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25015

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25013](#phase-25013) · [Earlier phase 22015](../../question_series/browse/membrane_sphere.md#phase-22015) (mixed) · Follow [25017](#phase-25017)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10878136200717 | 155 | Clue absent 73/180, present 46/155; direction -1. |
| Evaluation rate difference | pass | 0.11774891774892 | 140 | Clue absent 64/140, present 56/165; direction -1. |
| Matched evaluation difference | pass | 0.11491271766439 | 305 | Matched 305/305 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11060606060606 | 140 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 73/180, present 46/155; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [coupling of at least one model unit], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11060606060606. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25017. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25016

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25014](#phase-25014) · [Earlier phase 22016](../../question_series/browse/membrane_erasure.md#phase-22016) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0020572366808801 | 9 | Ordinary brier. N=64, baseline 0.2562581189, candidate 0.2583153556. |
| Ordinary midpoint, log loss | fail | -0.0042844224534266 | 9 | Ordinary log. N=64, baseline 0.7063791061, candidate 0.7106635285. |
| Sphere midpoint, Brier loss | fail | -0.0022144137230551 | 9 | Sphere brier. N=64, baseline 0.2564056359, candidate 0.2586200496. |
| Sphere midpoint, log loss | fail | -0.0046285120024173 | 9 | Sphere log. N=64, baseline 0.7067014158, candidate 0.7113299278. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=64, baseline 0.2562581189, candidate 0.2583153556. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=64, baseline 0.7067014158, candidate 0.7113299278. Score -0.0046285120024173. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25017

Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25015](#phase-25015) · [Earlier phase 22017](../../question_series/browse/membrane_overlap.md#phase-22017) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013041455125598 | 36 | Ordinary brier. N=305, baseline 0.2379581472, candidate 0.2392622927. |
| Ordinary midpoint, log loss | fail | -0.0029794624415325 | 36 | Ordinary log. N=305, baseline 0.668785254, candidate 0.6717647165. |
| Sphere midpoint, Brier loss | fail | -0.0013314744948806 | 36 | Sphere brier. N=305, baseline 0.2379739197, candidate 0.2393053942. |
| Sphere midpoint, log loss | fail | -0.0030422689543066 | 36 | Sphere log. N=305, baseline 0.6688193857, candidate 0.6718616546. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · at least one receiver spike under stimulation · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=305, baseline 0.2379581472, candidate 0.2392622927. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a ring topology]. Third clue [coupling of at least one model unit]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=305, baseline 0.6688193857, candidate 0.6718616546. Score -0.0030422689543066. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25018

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22018](../../question_series/browse/membrane_enrichment.md#phase-22018) · [Earlier phase 22018](../../question_series/browse/membrane_enrichment.md#phase-22018) (four_fail) · Follow [25019](#phase-25019) / [25020](#phase-25020)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00096798729592906 | 10 | Cross-fitted calibration. N=399, baseline 0.1991935839, candidate 0.1982255966. |
| Evaluation Brier loss | pass | 0.0040599723286124 | 18 | Evaluation. N=369, baseline 0.2171768203, candidate 0.2131168479. |
| Evaluation squared angular loss | pass | 0.0065435419193411 | 18 | Evaluation angular loss. N=369, baseline 0.5335807558, candidate 0.5270372139. |
| Weakest evaluation block, Brier loss | fail | -0.0037637980081938 | 18 | Four block gains -0.003763798, 0.005146782, 0.005446498, 0.008252634. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=399, baseline 0.1991935839, candidate 0.1982255966. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [receiver-localized potassium]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.003763798, 0.005146782, 0.005446498, 0.008252634. Score -0.0037637980081938. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25019 and 25020. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25019

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25018](#phase-25018) · [Earlier phase 22019](../../question_series/browse/membrane_compression.md#phase-22019) (mixed) · Follow [25021](#phase-25021)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17149758454106 | 18 | Clue absent 13/46, present 2/18; direction -1. |
| Evaluation rate difference | pass | 0.34 | 14 | Clue absent 17/50, present 0/14; direction -1. |
| Matched evaluation difference | pass | 0.28671328671329 | 59 | Matched 59/64 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26857142857143 | 14 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 13/46, present 2/18; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26857142857143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25021. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25020

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25018](#phase-25018) · [Earlier phase 22020](../../question_series/browse/membrane_sphere.md#phase-22020) (mixed) · Follow [25022](#phase-25022)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10077690474088 | 94 | Clue absent 73/241, present 19/94; direction -1. |
| Evaluation rate difference | fail | 0.085520476733866 | 66 | Clue absent 82/239, present 17/66; direction -1. |
| Matched evaluation difference | fail | 0.090497695485567 | 305 | Matched 305/305 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.070368961582351 | 66 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 73/241, present 19/94; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [receiver-localized potassium], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.070368961582351. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25022. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25021

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25019](#phase-25019) · [Earlier phase 22021](../../question_series/browse/membrane_erasure.md#phase-22021) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.018432048246247 | 9 | Ordinary brier. N=64, baseline 0.1874512193, candidate 0.2058832676. |
| Ordinary midpoint, log loss | fail | -0.049835175650379 | 9 | Ordinary log. N=64, baseline 0.5569228102, candidate 0.6067579859. |
| Sphere midpoint, Brier loss | fail | -0.018289805847587 | 9 | Sphere brier. N=64, baseline 0.1872492116, candidate 0.2055390175. |
| Sphere midpoint, log loss | fail | -0.049250935119723 | 9 | Sphere log. N=64, baseline 0.5562153019, candidate 0.605466237. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=64, baseline 0.1874512193, candidate 0.2058832676. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=64, baseline 0.5562153019, candidate 0.605466237. Score -0.049250935119723. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25022

Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25020](#phase-25020) · [Earlier phase 22022](../../question_series/browse/membrane_overlap.md#phase-22022) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00079176975517242 | 46 | Ordinary brier. N=305, baseline 0.2203062015, candidate 0.2195144318. |
| Ordinary midpoint, log loss | pass | 0.0018059217278124 | 46 | Ordinary log. N=305, baseline 0.6328319676, candidate 0.6310260458. |
| Sphere midpoint, Brier loss | pass | 0.00076630432243768 | 46 | Sphere brier. N=305, baseline 0.2203216421, candidate 0.2195553378. |
| Sphere midpoint, log loss | pass | 0.0017477743261705 | 46 | Sphere log. N=305, baseline 0.6328716057, candidate 0.6311238313. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Simulated membrane-network configurations with paired stimulation and sham. |
| **What** | What specific proposition does this phase test? | Membrane network and sham pulses · more receiver spikes under stimulation than under sham · both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The modeled membrane networks. Source `results/ion_action/membrane.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=305, baseline 0.2203062015, candidate 0.2195144318. |
| **When** | When were the measurements or evaluation partitions defined? | Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [coupling of at least one model unit]. Third clue [receiver-localized potassium]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=305, baseline 0.6328716057, candidate 0.6311238313. Score 0.0017477743261705. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
