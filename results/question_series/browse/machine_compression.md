# Questions across all future actions · What the two-clue rule preserves

Every heading opens one four-test series. Score means largest within-rule rate discrepancy.

## Phase 22574

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [second action having a fixed point]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.041087962962963 | 108 | Patterns 00,01,10,11 have 58/108, 146/258, 222/384, 496/906. Largest gap between 00 and 10. |
| Evaluation pattern gap | pass | 0.0642331635540464 | 114 | Patterns 00,01,10,11 have 68/114, 163/285, 198/372, 512/903. Largest gap between 00 and 10. |
| Largest matched evaluation gap | insufficient | — | 745 | 745/1674 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | pass | 0.0730050933786078 | 114 | Patterns 00,01,10,11 have 68/114, 163/285, 198/372, 512/903. Largest gap between 00 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 43 and UAD sphere coordinates (0.496124031007752, 0.868217054263566, 0.00775193798449614).

## Phase 22579

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [second action having a fixed point]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0972222222222222 | 108 | Patterns 00,01,10,11 have 42/108, 92/258, 112/384, 232/906. Largest gap between 00 and 10. |
| Evaluation pattern gap | pass | 0.032258064516129 | 114 | Patterns 00,01,10,11 have 38/114, 88/285, 112/372, 228/903. Largest gap between 00 and 10. |
| Largest matched evaluation gap | insufficient | — | 745 | 745/1674 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | pass | 0.0410299943406904 | 114 | Patterns 00,01,10,11 have 38/114, 88/285, 112/372, 228/903. Largest gap between 00 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 43 and UAD sphere coordinates (0.496124031007752, 0.868217054263566, 0.00775193798449614).

## Phase 22584

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0528977583378896 | 118 | Patterns 00,01,10,11 have 134/248, 70/118, 583/1064, 135/226. Largest gap between 00 and 01. |
| Evaluation pattern gap | pass | 0.0441369042280302 | 107 | Patterns 00,01,10,11 have 166/292, 65/107, 587/1042, 123/233. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1402 | 1402/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 0/15 vs 10 0/146. |
| Worst one-label flip | pass | 0.0534826986205536 | 107 | Patterns 00,01,10,11 have 166/292, 65/107, 587/1042, 123/233. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22589

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.140103881902679 | 118 | Patterns 00,01,10,11 have 102/248, 32/118, 313/1064, 31/226. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.252720522340289 | 107 | Patterns 00,01,10,11 have 112/292, 14/107, 297/1042, 43/233. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.580952380952381 | 1402 | 1402/1674 cases covered, 3/3 merged pairs compared. Largest gap at 101, 00 37/42 vs 01 6/20. |
| Worst one-label flip | fail | 0.262066316732813 | 107 | Patterns 00,01,10,11 have 112/292, 14/107, 297/1042, 43/233. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22594

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.406998094578209 | 115 | Patterns 00,01,10,11 have 32/115, 172/251, 111/392, 607/898. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.48465250965251 | 119 | Patterns 00,01,10,11 have 34/119, 197/280, 81/370, 629/905. Largest gap between 01 and 10. |
| Largest matched evaluation gap | insufficient | — | 730 | 730/1674 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.488223938223938 | 119 | Patterns 00,01,10,11 have 34/119, 197/280, 81/370, 629/905. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22599

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.353715572492638 | 115 | Patterns 00,01,10,11 have 70/115, 64/251, 181/392, 163/898. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.292436974789916 | 119 | Patterns 00,01,10,11 have 62/119, 64/280, 191/370, 149/905. Largest gap between 00 and 01. |
| Largest matched evaluation gap | insufficient | — | 730 | 730/1674 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.300840336134454 | 119 | Patterns 00,01,10,11 have 62/119, 64/280, 191/370, 149/905. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22604

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 162 | Patterns 00,01,10,11 have 204/204, 0/162, 718/718, 0/572. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 168 | Patterns 00,01,10,11 have 231/231, 0/168, 710/710, 0/565. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1094 | 1094/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 0/15 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 168 | Patterns 00,01,10,11 have 231/231, 0/168, 710/710, 0/565. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22609

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.827160493827161 | 162 | Patterns 00,01,10,11 have 0/204, 134/162, 0/718, 344/572. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.75 | 168 | Patterns 00,01,10,11 have 0/231, 126/168, 0/710, 340/565. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1094 | 1094/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/156. |
| Worst one-label flip | fail | 0.755952380952381 | 168 | Patterns 00,01,10,11 have 0/231, 126/168, 0/710, 340/565. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22614

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0413726182074806 | 52 | Patterns 00,01,10,11 have 250/440, 30/52, 467/872, 175/292. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0381923311016433 | 62 | Patterns 00,01,10,11 have 230/424, 36/62, 523/910, 152/278. Largest gap between 00 and 01. |
| Largest matched evaluation gap | pass | 0 | 1365 | 1365/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 0/10 vs 10 0/146. |
| Worst one-label flip | pass | 0.0543213633597079 | 62 | Patterns 00,01,10,11 have 230/424, 36/62, 523/910, 152/278. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22619

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap. Failed — Evaluation pattern gap, Largest matched evaluation gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0155594405594406 | 52 | Patterns 00,01,10,11 have 137/440, 17/52, 278/872, 46/292. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.224360925136945 | 62 | Patterns 00,01,10,11 have 143/424, 7/62, 266/910, 50/278. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.498556998556999 | 1365 | 1365/1674 cases covered, 3/3 merged pairs compared. Largest gap at 101, 01 2/9 vs 10 111/154. |
| Worst one-label flip | fail | 0.240489957395009 | 62 | Patterns 00,01,10,11 have 143/424, 7/62, 266/910, 50/278. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 22624

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.411632490186817 | 149 | Patterns 00,01,10,11 have 43/149, 237/343, 100/358, 542/806. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.448531060775959 | 143 | Patterns 00,01,10,11 have 33/143, 233/343, 82/346, 593/842. Largest gap between 00 and 01. |
| Largest matched evaluation gap | insufficient | — | 797 | 797/1674 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.455524067768966 | 143 | Patterns 00,01,10,11 have 33/143, 233/343, 82/346, 593/842. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22629

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.321169311444616 | 149 | Patterns 00,01,10,11 have 80/149, 74/343, 171/358, 153/806. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.315725091235295 | 143 | Patterns 00,01,10,11 have 76/143, 74/343, 177/346, 139/842. Largest gap between 00 and 01. |
| Largest matched evaluation gap | insufficient | — | 797 | 797/1674 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.322718098228302 | 143 | Patterns 00,01,10,11 have 76/143, 74/343, 177/346, 139/842. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22634

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 212 | Patterns 00,01,10,11 have 280/280, 0/212, 642/642, 0/522. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 220 | Patterns 00,01,10,11 have 266/266, 0/220, 675/675, 0/513. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1135 | 1135/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 0/10 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 220 | Patterns 00,01,10,11 have 266/266, 0/220, 675/675, 0/513. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22639

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.726415094339623 | 212 | Patterns 00,01,10,11 have 0/280, 154/212, 0/642, 324/522. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.681818181818182 | 220 | Patterns 00,01,10,11 have 0/266, 150/220, 0/675, 316/513. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1135 | 1135/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/101. |
| Worst one-label flip | fail | 0.686363636363636 | 220 | Patterns 00,01,10,11 have 0/266, 150/220, 0/675, 316/513. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22644

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [the two actions commuting] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Largest matched evaluation gap. Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.3962249749204 | 103 | Patterns 00,01,10,11 have 110/404, 607/908, 33/103, 172/241. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.472845636102836 | 109 | Patterns 00,01,10,11 have 86/380, 667/954, 29/109, 159/231. Largest gap between 00 and 01. |
| Largest matched evaluation gap | pass | 0 | 1386 | 1386/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 0/146 vs 10 0/48. |
| Worst one-label flip | fail | 0.475477215050204 | 109 | Patterns 00,01,10,11 have 86/380, 667/954, 29/109, 159/231. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22649

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [the two actions commuting] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.326220177083788 | 103 | Patterns 00,01,10,11 have 219/404, 196/908, 32/103, 31/241. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.384513957850601 | 109 | Patterns 00,01,10,11 have 221/380, 188/954, 32/109, 25/231. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.580952380952381 | 1386 | 1386/1674 cases covered, 3/3 merged pairs compared. Largest gap at 011, 00 37/42 vs 10 6/20. |
| Worst one-label flip | fail | 0.38714553679797 | 109 | Patterns 00,01,10,11 have 221/380, 188/954, 32/109, 25/231. Largest gap between 00 and 01. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22654

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [the two actions commuting] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 139 | Patterns 00,01,10,11 have 717/717, 0/595, 205/205, 0/139. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 152 | Patterns 00,01,10,11 have 753/753, 0/581, 188/188, 0/152. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1494 | 1494/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 0/146 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 152 | Patterns 00,01,10,11 have 753/753, 0/581, 188/188, 0/152. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22659

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [the two actions commuting] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.697478991596639 | 139 | Patterns 00,01,10,11 have 0/717, 415/595, 0/205, 63/139. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.703958691910499 | 152 | Patterns 00,01,10,11 have 0/753, 409/581, 0/188, 57/152. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1494 | 1494/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/15. |
| Worst one-label flip | fail | 0.705679862306368 | 152 | Patterns 00,01,10,11 have 0/753, 409/581, 0/188, 57/152. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22664

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [at least one state permitting either reply] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 143 | Patterns 00,01,10,11 have 143/143, 0/364, 779/779, 0/370. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 115 | Patterns 00,01,10,11 have 115/115, 0/374, 826/826, 0/359. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1289 | 1289/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 0/48 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 115 | Patterns 00,01,10,11 have 115/115, 0/374, 826/826, 0/359. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22669

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [at least one state permitting either reply] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.68956043956044 | 143 | Patterns 00,01,10,11 have 0/143, 251/364, 0/779, 227/370. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.676470588235294 | 115 | Patterns 00,01,10,11 have 0/115, 253/374, 0/826, 213/359. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.9 | 1289 | 1289/1674 cases covered, 3/3 merged pairs compared. Largest gap at 000, 01 18/20 vs 10 0/46. |
| Worst one-label flip | fail | 0.679144385026738 | 115 | Patterns 00,01,10,11 have 0/115, 253/374, 0/826, 213/359. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22674

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [second action having a fixed point]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0306636313465784 | 108 | Patterns 00,01,10,11 have 58/108, 146/258, 222/384, 496/906. Largest gap between 10 and 11. |
| Evaluation pattern gap | pass | 0.0396717600452745 | 114 | Patterns 00,01,10,11 have 68/114, 163/285, 198/372, 512/903. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1559 | 1559/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 0/10 vs 11 0/43. |
| Worst one-label flip | pass | 0.043180531975099 | 114 | Patterns 00,01,10,11 have 68/114, 163/285, 198/372, 512/903. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22679

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [second action having a fixed point]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.100518507110221 | 108 | Patterns 00,01,10,11 have 42/108, 92/258, 112/384, 232/906. Largest gap between 01 and 11. |
| Evaluation pattern gap | pass | 0.0562802354724019 | 114 | Patterns 00,01,10,11 have 38/114, 88/285, 112/372, 228/903. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.325570776255708 | 1559 | 1559/1674 cases covered, 3/3 merged pairs compared. Largest gap at 011, 01 39/45 vs 11 79/146. |
| Worst one-label flip | pass | 0.0597890074022265 | 114 | Patterns 00,01,10,11 have 38/114, 88/285, 112/372, 228/903. Largest gap between 01 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22684

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0494128019162952 | 118 | Patterns 00,01,10,11 have 134/248, 70/118, 583/1064, 135/226. Largest gap between 10 and 11. |
| Evaluation pattern gap | pass | 0.0795796398058642 | 107 | Patterns 00,01,10,11 have 166/292, 65/107, 587/1042, 123/233. Largest gap between 01 and 11. |
| Largest matched evaluation gap | pass | 0 | 1345 | 1345/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 0/146 vs 11 0/43. |
| Worst one-label flip | pass | 0.0889254341983876 | 107 | Patterns 00,01,10,11 have 166/292, 65/107, 587/1042, 123/233. Largest gap between 01 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22689

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.157004790737907 | 118 | Patterns 00,01,10,11 have 102/248, 32/118, 313/1064, 31/226. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.154187669291621 | 107 | Patterns 00,01,10,11 have 112/292, 14/107, 297/1042, 43/233. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.482905982905983 | 1345 | 1345/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 10 55/78 vs 11 2/9. |
| Worst one-label flip | fail | 0.163533463684144 | 107 | Patterns 00,01,10,11 have 112/292, 14/107, 297/1042, 43/233. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22694

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Largest matched evaluation gap. Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.402095698837304 | 115 | Patterns 00,01,10,11 have 32/115, 172/251, 111/392, 607/898. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.48465250965251 | 119 | Patterns 00,01,10,11 have 34/119, 197/280, 81/370, 629/905. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1550 | 1550/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 0/48 vs 11 0/43. |
| Worst one-label flip | fail | 0.488223938223938 | 119 | Patterns 00,01,10,11 have 34/119, 197/280, 81/370, 629/905. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22699

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.280220217262852 | 115 | Patterns 00,01,10,11 have 70/115, 64/251, 181/392, 163/898. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.351575332238316 | 119 | Patterns 00,01,10,11 have 62/119, 64/280, 191/370, 149/905. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.325570776255708 | 1550 | 1550/1674 cases covered, 3/3 merged pairs compared. Largest gap at 101, 01 39/45 vs 11 79/146. |
| Worst one-label flip | fail | 0.354278034941018 | 119 | Patterns 00,01,10,11 have 62/119, 64/280, 191/370, 149/905. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22704

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 162 | Patterns 00,01,10,11 have 204/204, 0/162, 718/718, 0/572. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 1 | 168 | Patterns 00,01,10,11 have 231/231, 0/168, 710/710, 0/565. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 1 | 1426 | 1426/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 93/93 vs 11 0/43. |
| Worst one-label flip | fail | 1 | 168 | Patterns 00,01,10,11 have 231/231, 0/168, 710/710, 0/565. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22709

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.827160493827161 | 162 | Patterns 00,01,10,11 have 0/204, 134/162, 0/718, 344/572. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.75 | 168 | Patterns 00,01,10,11 have 0/231, 126/168, 0/710, 340/565. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1426 | 1426/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/156. |
| Worst one-label flip | fail | 0.755952380952381 | 168 | Patterns 00,01,10,11 have 0/231, 126/168, 0/710, 340/565. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22714

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0637646097775544 | 52 | Patterns 00,01,10,11 have 250/440, 30/52, 467/872, 175/292. Largest gap between 10 and 11. |
| Evaluation pattern gap | pass | 0.033882571362265 | 62 | Patterns 00,01,10,11 have 230/424, 36/62, 523/910, 152/278. Largest gap between 01 and 11. |
| Largest matched evaluation gap | pass | 0 | 1238 | 1238/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 0/146 vs 11 0/43. |
| Worst one-label flip | pass | 0.0500116036203295 | 62 | Patterns 00,01,10,11 have 230/424, 36/62, 523/910, 152/278. Largest gap between 01 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22719

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.169388830347734 | 52 | Patterns 00,01,10,11 have 137/440, 17/52, 278/872, 46/292. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.179404466501241 | 62 | Patterns 00,01,10,11 have 143/424, 7/62, 266/910, 50/278. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.580952380952381 | 1238 | 1238/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 10 37/42 vs 11 6/20. |
| Worst one-label flip | fail | 0.195533498759305 | 62 | Patterns 00,01,10,11 have 143/424, 7/62, 266/910, 50/278. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22724

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Largest matched evaluation gap. Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.411632490186817 | 149 | Patterns 00,01,10,11 have 43/149, 237/343, 100/358, 542/806. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.467281314788626 | 143 | Patterns 00,01,10,11 have 33/143, 233/343, 82/346, 593/842. Largest gap between 10 and 11. |
| Largest matched evaluation gap | pass | 0 | 1527 | 1527/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 0/48 vs 11 0/43. |
| Worst one-label flip | fail | 0.470171488199031 | 143 | Patterns 00,01,10,11 have 33/143, 233/343, 82/346, 593/842. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22729

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.287827328555388 | 149 | Patterns 00,01,10,11 have 80/149, 74/343, 171/358, 153/806. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.346477558249695 | 143 | Patterns 00,01,10,11 have 76/143, 74/343, 177/346, 139/842. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.179683330368262 | 1527 | 1527/1674 cases covered, 3/3 merged pairs compared. Largest gap at 101, 10 111/154 vs 11 79/146. |
| Worst one-label flip | fail | 0.349367731660099 | 143 | Patterns 00,01,10,11 have 76/143, 74/343, 177/346, 139/842. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22734

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 212 | Patterns 00,01,10,11 have 280/280, 0/212, 642/642, 0/522. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 1 | 220 | Patterns 00,01,10,11 have 266/266, 0/220, 675/675, 0/513. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 1 | 1401 | 1401/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 93/93 vs 11 0/43. |
| Worst one-label flip | fail | 1 | 220 | Patterns 00,01,10,11 have 266/266, 0/220, 675/675, 0/513. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22739

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.726415094339623 | 212 | Patterns 00,01,10,11 have 0/280, 154/212, 0/642, 324/522. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.681818181818182 | 220 | Patterns 00,01,10,11 have 0/266, 150/220, 0/675, 316/513. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1401 | 1401/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/101. |
| Worst one-label flip | fail | 0.686363636363636 | 220 | Patterns 00,01,10,11 have 0/266, 150/220, 0/675, 316/513. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22744

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [the two actions commuting] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Largest matched evaluation gap. Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.393304596543528 | 103 | Patterns 00,01,10,11 have 110/404, 607/908, 33/103, 172/241. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.43310637970496 | 109 | Patterns 00,01,10,11 have 86/380, 667/954, 29/109, 159/231. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1263 | 1263/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 0/48 vs 11 0/43. |
| Worst one-label flip | fail | 0.442280691631566 | 109 | Patterns 00,01,10,11 have 86/380, 667/954, 29/109, 159/231. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22749

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [the two actions commuting] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.182048906256295 | 103 | Patterns 00,01,10,11 have 219/404, 196/908, 32/103, 31/241. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.185352873426268 | 109 | Patterns 00,01,10,11 have 221/380, 188/954, 32/109, 25/231. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.566666666666667 | 1263 | 1263/1674 cases covered, 3/3 merged pairs compared. Largest gap at 011, 01 39/45 vs 10 6/20. |
| Worst one-label flip | fail | 0.194527185352873 | 109 | Patterns 00,01,10,11 have 221/380, 188/954, 32/109, 25/231. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22754

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [the two actions commuting] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 139 | Patterns 00,01,10,11 have 717/717, 0/595, 205/205, 0/139. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 1 | 152 | Patterns 00,01,10,11 have 753/753, 0/581, 188/188, 0/152. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 1 | 889 | 889/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 93/93 vs 11 0/43. |
| Worst one-label flip | fail | 1 | 152 | Patterns 00,01,10,11 have 753/753, 0/581, 188/188, 0/152. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22759

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [the two actions commuting] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.697478991596639 | 139 | Patterns 00,01,10,11 have 0/717, 415/595, 0/205, 63/139. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.703958691910499 | 152 | Patterns 00,01,10,11 have 0/753, 409/581, 0/188, 57/152. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 889 | 889/1674 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/15. |
| Worst one-label flip | fail | 0.705679862306368 | 152 | Patterns 00,01,10,11 have 0/753, 409/581, 0/188, 57/152. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22764

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 143 | Patterns 00,01,10,11 have 143/143, 0/364, 779/779, 0/370. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 1 | 115 | Patterns 00,01,10,11 have 115/115, 0/374, 826/826, 0/359. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 1 | 1537 | 1537/1674 cases covered, 3/3 merged pairs compared. Largest gap at 111, 10 93/93 vs 11 0/43. |
| Worst one-label flip | fail | 1 | 115 | Patterns 00,01,10,11 have 115/115, 0/374, 826/826, 0/359. Largest gap between 10 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22769

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.68956043956044 | 143 | Patterns 00,01,10,11 have 0/143, 251/364, 0/779, 227/370. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.676470588235294 | 115 | Patterns 00,01,10,11 have 0/115, 253/374, 0/826, 213/359. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1537 | 1537/1674 cases covered, 3/3 merged pairs compared. Largest gap at 000, 10 0/46 vs 11 18/19. |
| Worst one-label flip | fail | 0.679144385026738 | 115 | Patterns 00,01,10,11 have 0/115, 253/374, 0/826, 213/359. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22774

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [second action having a fixed point]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0122335271317829 | 108 | Patterns 00,01,10,11 have 58/108, 146/258, 222/384, 496/906. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0396717600452745 | 114 | Patterns 00,01,10,11 have 68/114, 163/285, 198/372, 512/903. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1502 | 1502/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/15 vs 10 0/10. |
| Worst one-label flip | pass | 0.043180531975099 | 114 | Patterns 00,01,10,11 have 68/114, 163/285, 198/372, 512/903. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22779

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [second action having a fixed point]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.132818248712288 | 108 | Patterns 00,01,10,11 have 42/108, 92/258, 112/384, 232/906. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.0808416389811739 | 114 | Patterns 00,01,10,11 have 38/114, 88/285, 112/372, 228/903. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.406272530641673 | 1502 | 1502/1674 cases covered, 2/2 merged pairs compared. Largest gap at 011, 00 18/19 vs 11 79/146. |
| Worst one-label flip | pass | 0.0896135688057353 | 114 | Patterns 00,01,10,11 have 38/114, 88/285, 112/372, 228/903. Largest gap between 00 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22784

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0570225520982015 | 118 | Patterns 00,01,10,11 have 134/248, 70/118, 583/1064, 135/226. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.0441369042280302 | 107 | Patterns 00,01,10,11 have 166/292, 65/107, 587/1042, 123/233. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1479 | 1479/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/15 vs 10 0/146. |
| Worst one-label flip | pass | 0.0534826986205536 | 107 | Patterns 00,01,10,11 have 166/292, 65/107, 587/1042, 123/233. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22789

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.274122180987725 | 118 | Patterns 00,01,10,11 have 102/248, 32/118, 313/1064, 31/226. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.19901228761244 | 107 | Patterns 00,01,10,11 have 112/292, 14/107, 297/1042, 43/233. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.677777777777778 | 1479 | 1479/1674 cases covered, 2/2 merged pairs compared. Largest gap at 001, 00 18/20 vs 11 2/9. |
| Worst one-label flip | fail | 0.203304133106003 | 107 | Patterns 00,01,10,11 have 112/292, 14/107, 297/1042, 43/233. Largest gap between 00 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22794

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Largest matched evaluation gap. Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.402095698837304 | 115 | Patterns 00,01,10,11 have 32/115, 172/251, 111/392, 607/898. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.48465250965251 | 119 | Patterns 00,01,10,11 have 34/119, 197/280, 81/370, 629/905. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1453 | 1453/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/15 vs 10 0/48. |
| Worst one-label flip | fail | 0.488223938223938 | 119 | Patterns 00,01,10,11 have 34/119, 197/280, 81/370, 629/905. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22799

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.427181175559214 | 115 | Patterns 00,01,10,11 have 70/115, 64/251, 181/392, 163/898. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.356367519383444 | 119 | Patterns 00,01,10,11 have 62/119, 64/280, 191/370, 149/905. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.339856490541422 | 1453 | 1453/1674 cases covered, 2/2 merged pairs compared. Largest gap at 101, 00 37/42 vs 11 79/146. |
| Worst one-label flip | fail | 0.364770880727982 | 119 | Patterns 00,01,10,11 have 62/119, 64/280, 191/370, 149/905. Largest gap between 00 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22804

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 162 | Patterns 00,01,10,11 have 204/204, 0/162, 718/718, 0/572. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 168 | Patterns 00,01,10,11 have 231/231, 0/168, 710/710, 0/565. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1556 | 1556/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/15 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 168 | Patterns 00,01,10,11 have 231/231, 0/168, 710/710, 0/565. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22809

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.827160493827161 | 162 | Patterns 00,01,10,11 have 0/204, 134/162, 0/718, 344/572. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.75 | 168 | Patterns 00,01,10,11 have 0/231, 126/168, 0/710, 340/565. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1556 | 1556/1674 cases covered, 2/2 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/156. |
| Worst one-label flip | fail | 0.755952380952381 | 168 | Patterns 00,01,10,11 have 0/231, 126/168, 0/710, 340/565. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22814

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** The rule preserved the underlying pattern rates within ten percentage points on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0413726182074806 | 52 | Patterns 00,01,10,11 have 250/440, 30/52, 467/872, 175/292. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.00591988656504786 | 62 | Patterns 00,01,10,11 have 230/424, 36/62, 523/910, 152/278. Largest gap between 01 and 10. |
| Largest matched evaluation gap | pass | 0 | 1503 | 1503/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/10 vs 10 0/146. |
| Worst one-label flip | pass | 0.0220489188231124 | 62 | Patterns 00,01,10,11 have 230/424, 36/62, 523/910, 152/278. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22819

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [the two actions commuting]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.153829389788294 | 52 | Patterns 00,01,10,11 have 137/440, 17/52, 278/872, 46/292. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.179404466501241 | 62 | Patterns 00,01,10,11 have 143/424, 7/62, 266/910, 50/278. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.6 | 1503 | 1503/1674 cases covered, 2/2 merged pairs compared. Largest gap at 001, 00 18/20 vs 11 6/20. |
| Worst one-label flip | fail | 0.195533498759305 | 62 | Patterns 00,01,10,11 have 143/424, 7/62, 266/910, 50/278. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22824

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Largest matched evaluation gap. Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.411632490186817 | 149 | Patterns 00,01,10,11 have 43/149, 237/343, 100/358, 542/806. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.473506303672574 | 143 | Patterns 00,01,10,11 have 33/143, 233/343, 82/346, 593/842. Largest gap between 00 and 11. |
| Largest matched evaluation gap | pass | 0 | 1395 | 1395/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/10 vs 10 0/48. |
| Worst one-label flip | fail | 0.480499310665581 | 143 | Patterns 00,01,10,11 have 33/143, 233/343, 82/346, 593/842. Largest gap between 00 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22829

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.347086448948324 | 149 | Patterns 00,01,10,11 have 80/149, 74/343, 171/358, 153/806. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.366385396076607 | 143 | Patterns 00,01,10,11 have 76/143, 74/343, 177/346, 139/842. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.179166666666667 | 1395 | 1395/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 3/10 vs 10 23/48. |
| Worst one-label flip | fail | 0.373378403069614 | 143 | Patterns 00,01,10,11 have 76/143, 74/343, 177/346, 139/842. Largest gap between 00 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22834

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 212 | Patterns 00,01,10,11 have 280/280, 0/212, 642/642, 0/522. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 220 | Patterns 00,01,10,11 have 266/266, 0/220, 675/675, 0/513. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1503 | 1503/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/10 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 220 | Patterns 00,01,10,11 have 266/266, 0/220, 675/675, 0/513. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22839

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.726415094339623 | 212 | Patterns 00,01,10,11 have 0/280, 154/212, 0/642, 324/522. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.681818181818182 | 220 | Patterns 00,01,10,11 have 0/266, 150/220, 0/675, 316/513. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1503 | 1503/1674 cases covered, 2/2 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/101. |
| Worst one-label flip | fail | 0.686363636363636 | 220 | Patterns 00,01,10,11 have 0/266, 150/220, 0/675, 316/513. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22844

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [the two actions commuting] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Largest matched evaluation gap. Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.441415718335319 | 103 | Patterns 00,01,10,11 have 110/404, 607/908, 33/103, 172/241. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.461995898838004 | 109 | Patterns 00,01,10,11 have 86/380, 667/954, 29/109, 159/231. Largest gap between 00 and 11. |
| Largest matched evaluation gap | pass | 0 | 1403 | 1403/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/146 vs 10 0/48. |
| Worst one-label flip | fail | 0.466324903167008 | 109 | Patterns 00,01,10,11 have 86/380, 667/954, 29/109, 159/231. Largest gap between 00 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22849

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [the two actions commuting] and [at least one state permitting either reply]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.413448502526601 | 103 | Patterns 00,01,10,11 have 219/404, 196/908, 32/103, 31/241. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.473353839143313 | 109 | Patterns 00,01,10,11 have 221/380, 188/954, 32/109, 25/231. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.566666666666667 | 1403 | 1403/1674 cases covered, 2/2 merged pairs compared. Largest gap at 011, 01 39/45 vs 10 6/20. |
| Worst one-label flip | fail | 0.477682843472317 | 109 | Patterns 00,01,10,11 have 221/380, 188/954, 32/109, 25/231. Largest gap between 00 and 11. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22854

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 139 | Patterns 00,01,10,11 have 717/717, 0/595, 205/205, 0/139. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 152 | Patterns 00,01,10,11 have 753/753, 0/581, 188/188, 0/152. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1515 | 1515/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/146 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 152 | Patterns 00,01,10,11 have 753/753, 0/581, 188/188, 0/152. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22859

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.697478991596639 | 139 | Patterns 00,01,10,11 have 0/717, 415/595, 0/205, 63/139. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.703958691910499 | 152 | Patterns 00,01,10,11 have 0/753, 409/581, 0/188, 57/152. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.947368421052632 | 1515 | 1515/1674 cases covered, 2/2 merged pairs compared. Largest gap at 001, 01 18/19 vs 10 0/15. |
| Worst one-label flip | fail | 0.705679862306368 | 152 | Patterns 00,01,10,11 have 0/753, 409/581, 0/188, 57/152. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22864

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 1 | 143 | Patterns 00,01,10,11 have 143/143, 0/364, 779/779, 0/370. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 1 | 115 | Patterns 00,01,10,11 have 115/115, 0/374, 826/826, 0/359. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 1 | 1615 | 1615/1674 cases covered, 2/2 merged pairs compared. Largest gap at 111, 01 0/48 vs 10 93/93. |
| Worst one-label flip | fail | 1 | 115 | Patterns 00,01,10,11 have 115/115, 0/374, 826/826, 0/359. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22869

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.68956043956044 | 143 | Patterns 00,01,10,11 have 0/143, 251/364, 0/779, 227/370. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.676470588235294 | 115 | Patterns 00,01,10,11 have 0/115, 253/374, 0/826, 213/359. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.9 | 1615 | 1615/1674 cases covered, 2/2 merged pairs compared. Largest gap at 000, 01 18/20 vs 10 0/46. |
| Worst one-label flip | fail | 0.679144385026738 | 115 | Patterns 00,01,10,11 have 0/115, 253/374, 0/826, 213/359. Largest gap between 01 and 10. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).
