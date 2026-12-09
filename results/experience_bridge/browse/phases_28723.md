# Ion hydration and experience · individual phases

## Phase 28723

oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28724](#phase-28724) / [28725](#phase-28725)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.142305407011 | 99 | 82/99 versus 132/136. |
| Odd units | fail | -0.212648439658 | 51 | 38/51 versus 68/71. |
| Even units | fail | -0.0679487179487 | 48 | 44/48 versus 64/65. |
| Equal-unit matched difference | fail | -0.2 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 82/99 versus 132/136. Score -0.142305407011. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 62 units. Score -0.2. |
| Can | Can all four conditions be affirmed? | No. Follow 28724, 28725. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28724

oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28723](#phase-28723) · Follow [28726](#phase-28726)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier. Failed: Odd to even Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000647569321699 | 113 | Reference 0.054502247, candidate 0.055149816; minimum fitted bin 7. |
| Odd to even Log | pass | 0.00116906638078 | 113 | Reference 0.22783805, candidate 0.22666899; minimum fitted bin 7. |
| Even to odd Brier | pass | 0.00139841642019 | 122 | Reference 0.11641034, candidate 0.11501193; minimum fitted bin 10. |
| Even to odd Log | fail | -0.00303951896144 | 122 | Reference 0.40431712, candidate 0.40735664; minimum fitted bin 10. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier. Failed: Odd to even Brier, Even to odd Log. Fail. Reference 0.054502247, candidate 0.055149816; minimum fitted bin 7. Score -0.000647569321699. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.40431712, candidate 0.40735664; minimum fitted bin 10. Score -0.00303951896144. |
| Can | Can all four conditions be affirmed? | No. Follow 28726. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28725

oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28723](#phase-28723) · Follow [28727](#phase-28727)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00193678685874 | 113 | Reference 0.053213029, candidate 0.055149816; minimum fitted bin 7. |
| Odd to even Log | fail | -0.00580029510653 | 113 | Reference 0.22086869, candidate 0.22666899; minimum fitted bin 7. |
| Even to odd Brier | fail | -0.000538156292393 | 122 | Reference 0.11447377, candidate 0.11501193; minimum fitted bin 10. |
| Even to odd Log | fail | -0.00106683287653 | 122 | Reference 0.40628981, candidate 0.40735664; minimum fitted bin 10. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.053213029, candidate 0.055149816; minimum fitted bin 7. Score -0.00193678685874. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.40628981, candidate 0.40735664; minimum fitted bin 10. Score -0.00106683287653. |
| Can | Can all four conditions be affirmed? | No. Follow 28727. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28726

oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28724](#phase-28724)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.171717171717 | 18 | 82/99 versus 18/18. |
| 11 versus 01 | fail | -0.116161616162 | 18 | 82/99 versus 17/18. |
| 11 versus 00 | fail | -0.141717171717 | 99 | 82/99 versus 97/100. |
| Worst across both unit halves | fail | -0.254901960784 | 7 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 82/99 versus 18/18. Score -0.171717171717. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.254901960784. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28727

oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28725](#phase-28725)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000683672158342 | 113 | Reference 0.050121309, candidate 0.049437637; minimum fitted bin 54. |
| Odd to even Log | pass | 0.00326747106953 | 113 | Reference 0.21979745, candidate 0.21652998; minimum fitted bin 54. |
| Even to odd Brier | fail | -0.000297302108678 | 122 | Reference 0.11696143, candidate 0.11725873; minimum fitted bin 46. |
| Even to odd Log | fail | -0.00233333488741 | 122 | Reference 0.40591729, candidate 0.40825062; minimum fitted bin 46. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050121309, candidate 0.049437637; minimum fitted bin 54. Score 0.000683672158342. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.40591729, candidate 0.40825062; minimum fitted bin 46. Score -0.00233333488741. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28728

oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28729](#phase-28729) / [28730](#phase-28730)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.141414141414 | 99 | 14/99 versus 0/136. |
| Odd units | pass | 0.21568627451 | 51 | 11/51 versus 0/71. |
| Even units | pass | 0.0625 | 48 | 3/48 versus 0/65. |
| Equal-unit matched difference | pass | 0.2 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 14/99 versus 0/136. Score 0.141414141414. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 62 units. Score 0.2. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28729, 28730. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28729

oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28728](#phase-28728) · Follow [28731](#phase-28731)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000969624462309 | 113 | Reference 0.034998227, candidate 0.035967852; minimum fitted bin 7. |
| Odd to even Log | fail | -0.00497238184842 | 113 | Reference 0.15201499, candidate 0.15698737; minimum fitted bin 7. |
| Even to odd Brier | pass | 0.0016277252503 | 122 | Reference 0.080952933, candidate 0.079325208; minimum fitted bin 10. |
| Even to odd Log | pass | 0.0114883410555 | 122 | Reference 0.28098665, candidate 0.2694983; minimum fitted bin 10. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.034998227, candidate 0.035967852; minimum fitted bin 7. Score -0.000969624462309. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.28098665, candidate 0.2694983; minimum fitted bin 10. Score 0.0114883410555. |
| Can | Can all four conditions be affirmed? | No. Follow 28731. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28730

oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28728](#phase-28728) · Follow [28732](#phase-28732)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000245923501188 | 113 | Reference 0.036213775, candidate 0.035967852; minimum fitted bin 7. |
| Odd to even Log | pass | 0.00200332925003 | 113 | Reference 0.1589907, candidate 0.15698737; minimum fitted bin 7. |
| Even to odd Brier | pass | 0.00153683816999 | 122 | Reference 0.080862046, candidate 0.079325208; minimum fitted bin 10. |
| Even to odd Log | pass | 0.0101429750427 | 122 | Reference 0.27964128, candidate 0.2694983; minimum fitted bin 10. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.036213775, candidate 0.035967852; minimum fitted bin 7. Score 0.000245923501188. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.27964128, candidate 0.2694983; minimum fitted bin 10. Score 0.0101429750427. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28732. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28731

oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28729](#phase-28729)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.141414141414 | 18 | 14/99 versus 0/18. |
| 11 versus 01 | pass | 0.141414141414 | 18 | 14/99 versus 0/18. |
| 11 versus 00 | pass | 0.141414141414 | 99 | 14/99 versus 0/100. |
| Worst across both unit halves | pass | 0.0625 | 7 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 14/99 versus 0/18. Score 0.141414141414. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0625. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28732

oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28730](#phase-28730)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000957291645511 | 113 | Reference 0.030238264, candidate 0.029280973; minimum fitted bin 54. |
| Odd to even Log | pass | 0.00823260179673 | 113 | Reference 0.14817716, candidate 0.13994456; minimum fitted bin 54. |
| Even to odd Brier | fail | -0.000268800610176 | 122 | Reference 0.082048037, candidate 0.082316837; minimum fitted bin 46. |
| Even to odd Log | fail | -0.00201192071504 | 122 | Reference 0.29445298, candidate 0.2964649; minimum fitted bin 46. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030238264, candidate 0.029280973; minimum fitted bin 54. Score 0.000957291645511. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.29445298, candidate 0.2964649; minimum fitted bin 46. Score -0.00201192071504. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28733

oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28734](#phase-28734) / [28735](#phase-28735)

**Conclusion** · Passed: Pooled rate difference, Even units. Failed: Odd units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.000891265597148 | 99 | 3/99 versus 4/136. |
| Odd units | fail | -0.00303783485225 | 51 | 2/51 versus 3/71. |
| Even units | pass | 0.00544871794872 | 48 | 1/48 versus 1/65. |
| Equal-unit matched difference | fail | 0 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Even units. Failed: Odd units, Equal-unit matched difference. Pass. 3/99 versus 4/136. Score 0.000891265597148. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28734, 28735. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28734

oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28733](#phase-28733) · Follow [28736](#phase-28736)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000570601360429 | 113 | Reference 0.018344299, candidate 0.018914901; minimum fitted bin 7. |
| Odd to even Log | fail | -0.00566245889316 | 113 | Reference 0.10208087, candidate 0.10774333; minimum fitted bin 7. |
| Even to odd Brier | fail | -0.00127068895186 | 122 | Reference 0.039529184, candidate 0.040799873; minimum fitted bin 10. |
| Even to odd Log | fail | -0.020659824657 | 122 | Reference 0.17485523, candidate 0.19551506; minimum fitted bin 10. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018344299, candidate 0.018914901; minimum fitted bin 7. Score -0.000570601360429. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.17485523, candidate 0.19551506; minimum fitted bin 10. Score -0.020659824657. |
| Can | Can all four conditions be affirmed? | No. Follow 28736. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28735

oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28733](#phase-28733) · Follow [28737](#phase-28737)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0003403839431 | 113 | Reference 0.018574517, candidate 0.018914901; minimum fitted bin 7. |
| Odd to even Log | fail | -0.0031348167544 | 113 | Reference 0.10460851, candidate 0.10774333; minimum fitted bin 7. |
| Even to odd Brier | fail | -0.00075505695076 | 122 | Reference 0.040044816, candidate 0.040799873; minimum fitted bin 10. |
| Even to odd Log | fail | -0.00304226960055 | 122 | Reference 0.19247279, candidate 0.19551506; minimum fitted bin 10. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018574517, candidate 0.018914901; minimum fitted bin 7. Score -0.0003403839431. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.19247279, candidate 0.19551506; minimum fitted bin 10. Score -0.00304226960055. |
| Can | Can all four conditions be affirmed? | No. Follow 28737. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28736

oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28734](#phase-28734)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.030303030303 | 18 | 3/99 versus 0/18. |
| 11 versus 01 | fail | -0.0252525252525 | 18 | 3/99 versus 1/18. |
| 11 versus 00 | pass | 0.00030303030303 | 99 | 3/99 versus 3/100. |
| Worst across both unit halves | fail | -0.0700757575758 | 7 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 3/99 versus 0/18. Score 0.030303030303. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0700757575758. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28737

oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28735](#phase-28735)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.57447682253e-06 | 113 | Reference 0.01822338, candidate 0.018221806; minimum fitted bin 54. |
| Odd to even Log | pass | 1.73415201437e-05 | 113 | Reference 0.10115864, candidate 0.10114129; minimum fitted bin 54. |
| Even to odd Brier | fail | -2.3565529184e-06 | 122 | Reference 0.039603741, candidate 0.039606097; minimum fitted bin 46. |
| Even to odd Log | fail | -4.51670861155e-05 | 122 | Reference 0.17647618, candidate 0.17652135; minimum fitted bin 46. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.01822338, candidate 0.018221806; minimum fitted bin 54. Score 1.57447682253e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17647618, candidate 0.17652135; minimum fitted bin 46. Score -4.51670861155e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28738

oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28739](#phase-28739) / [28740](#phase-28740)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0319783703151 | 62 | 55/62 versus 159/173. |
| Odd units | fail | -0.054134223211 | 29 | 24/29 versus 82/93. |
| Even units | fail | -0.0231060606061 | 33 | 31/33 versus 77/80. |
| Equal-unit matched difference | fail | -0.05 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 55/62 versus 159/173. Score -0.0319783703151. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 62 units. Score -0.05. |
| Can | Can all four conditions be affirmed? | No. Follow 28739, 28740. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28739

oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28738](#phase-28738) · Follow [28741](#phase-28741)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000305768875564 | 113 | Reference 0.054502247, candidate 0.054808016; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00059364183894 | 113 | Reference 0.22783805, candidate 0.22843169; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.002140764992 | 122 | Reference 0.11641034, candidate 0.11426958; minimum fitted bin 23. |
| Even to odd Log | pass | 0.014671039916 | 122 | Reference 0.40431712, candidate 0.38964608; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.054502247, candidate 0.054808016; minimum fitted bin 29. Score -0.000305768875564. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40431712, candidate 0.38964608; minimum fitted bin 23. Score 0.014671039916. |
| Can | Can all four conditions be affirmed? | No. Follow 28741. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28740

oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28738](#phase-28738) · Follow [28742](#phase-28742)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00350579097644 | 113 | Reference 0.051302225, candidate 0.054808016; minimum fitted bin 29. |
| Odd to even Log | fail | -0.000435645889356 | 113 | Reference 0.22799605, candidate 0.22843169; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00548204885484 | 122 | Reference 0.11975163, candidate 0.11426958; minimum fitted bin 23. |
| Even to odd Log | pass | 0.0407906884399 | 122 | Reference 0.43043677, candidate 0.38964608; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051302225, candidate 0.054808016; minimum fitted bin 29. Score -0.00350579097644. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.43043677, candidate 0.38964608; minimum fitted bin 23. Score 0.0407906884399. |
| Can | Can all four conditions be affirmed? | No. Follow 28742. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28741

oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28739](#phase-28739)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0689149560117 | 55 | 55/62 versus 45/55. |
| 11 versus 01 | fail | -0.0947214076246 | 55 | 55/62 versus 54/55. |
| 11 versus 00 | fail | -0.0652841781874 | 62 | 55/62 versus 60/63. |
| Worst across both unit halves | fail | -0.140155728587 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 55/62 versus 45/55. Score 0.0689149560117. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.140155728587. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28742

oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28740](#phase-28740)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.39448832834e-05 | 113 | Reference 0.050898997, candidate 0.050845052; minimum fitted bin 29. |
| Odd to even Log | pass | 0.000207659053763 | 113 | Reference 0.22835763, candidate 0.22814997; minimum fitted bin 29. |
| Even to odd Brier | fail | -3.66650523911e-05 | 122 | Reference 0.12038599, candidate 0.12042266; minimum fitted bin 33. |
| Even to odd Log | fail | -0.000331927358694 | 122 | Reference 0.43668017, candidate 0.4370121; minimum fitted bin 33. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050898997, candidate 0.050845052; minimum fitted bin 29. Score 5.39448832834e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43668017, candidate 0.4370121; minimum fitted bin 33. Score -0.000331927358694. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28743

oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28744](#phase-28744) / [28745](#phase-28745)

**Conclusion** · Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0505314189819 | 62 | 6/62 versus 8/173. |
| Odd units | pass | 0.0626622172785 | 29 | 4/29 versus 7/93. |
| Even units | pass | 0.0481060606061 | 33 | 2/33 versus 1/80. |
| Equal-unit matched difference | fail | 0 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Pass. 6/62 versus 8/173. Score 0.0505314189819. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28744, 28745. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28744

oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28743](#phase-28743) · Follow [28746](#phase-28746)

**Conclusion** · Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000993305053417 | 113 | Reference 0.034998227, candidate 0.035991532; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00530840198925 | 113 | Reference 0.15201499, candidate 0.15732339; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.000375077092163 | 122 | Reference 0.080952933, candidate 0.080577856; minimum fitted bin 23. |
| Even to odd Log | fail | -0.000558775245637 | 122 | Reference 0.28098665, candidate 0.28154542; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Fail. Reference 0.034998227, candidate 0.035991532; minimum fitted bin 29. Score -0.000993305053417. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.28098665, candidate 0.28154542; minimum fitted bin 23. Score -0.000558775245637. |
| Can | Can all four conditions be affirmed? | No. Follow 28746. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28745

oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28743](#phase-28743) · Follow [28747](#phase-28747)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0042439749861 | 113 | Reference 0.031747557, candidate 0.035991532; minimum fitted bin 29. |
| Odd to even Log | pass | 0.00722454494988 | 113 | Reference 0.16454794, candidate 0.15732339; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00501794465509 | 122 | Reference 0.0855958, candidate 0.080577856; minimum fitted bin 23. |
| Even to odd Log | pass | 0.0629300013098 | 122 | Reference 0.34447542, candidate 0.28154542; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.031747557, candidate 0.035991532; minimum fitted bin 29. Score -0.0042439749861. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.34447542, candidate 0.28154542; minimum fitted bin 23. Score 0.0629300013098. |
| Can | Can all four conditions be affirmed? | No. Follow 28747. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28746

oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28744](#phase-28744)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0486803519062 | 55 | 6/62 versus 8/55. |
| 11 versus 01 | pass | 0.0967741935484 | 55 | 6/62 versus 0/55. |
| 11 versus 00 | pass | 0.0967741935484 | 62 | 6/62 versus 0/63. |
| Worst across both unit halves | fail | -0.0954022988506 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 6/62 versus 8/55. Score -0.0486803519062. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0954022988506. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28747

oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28745](#phase-28745)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.64010450565e-05 | 113 | Reference 0.03041351, candidate 0.030347109; minimum fitted bin 29. |
| Odd to even Log | pass | 0.000332696158179 | 113 | Reference 0.15823692, candidate 0.15790422; minimum fitted bin 29. |
| Even to odd Brier | fail | -0.000119028587047 | 122 | Reference 0.08502971, candidate 0.085148739; minimum fitted bin 33. |
| Even to odd Log | fail | -0.00153783390886 | 122 | Reference 0.33795378, candidate 0.33949161; minimum fitted bin 33. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.03041351, candidate 0.030347109; minimum fitted bin 29. Score 6.64010450565e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33795378, candidate 0.33949161; minimum fitted bin 33. Score -0.00153783390886. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28748

oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28749](#phase-28749) / [28750](#phase-28750)

**Conclusion** · Passed: Equal-unit matched difference. Failed: Pooled rate difference, Odd units, Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0185530486668 | 62 | 1/62 versus 6/173. |
| Odd units | fail | -0.00852799406748 | 29 | 1/29 versus 4/93. |
| Even units | fail | -0.025 | 33 | 0/33 versus 2/80. |
| Equal-unit matched difference | pass | 0.05 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Equal-unit matched difference. Failed: Pooled rate difference, Odd units, Even units. Fail. 1/62 versus 6/173. Score -0.0185530486668. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 62 units. Score 0.05. |
| Can | Can all four conditions be affirmed? | No. Follow 28749, 28750. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 28749

oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28748](#phase-28748) · Follow [28751](#phase-28751)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00056718068952 | 113 | Reference 0.018344299, candidate 0.01891148; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00478826236001 | 113 | Reference 0.10208087, candidate 0.10686913; minimum fitted bin 29. |
| Even to odd Brier | fail | -5.75795995873e-05 | 122 | Reference 0.039529184, candidate 0.039586764; minimum fitted bin 23. |
| Even to odd Log | fail | -0.000701594877991 | 122 | Reference 0.17485523, candidate 0.17555683; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018344299, candidate 0.01891148; minimum fitted bin 29. Score -0.00056718068952. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.17485523, candidate 0.17555683; minimum fitted bin 23. Score -0.000701594877991. |
| Can | Can all four conditions be affirmed? | No. Follow 28751. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28750

oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28748](#phase-28748) · Follow [28752](#phase-28752)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000811211151889 | 113 | Reference 0.018100269, candidate 0.01891148; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00746590059004 | 113 | Reference 0.09940323, candidate 0.10686913; minimum fitted bin 29. |
| Even to odd Brier | fail | -1.39802894032e-05 | 122 | Reference 0.039572784, candidate 0.039586764; minimum fitted bin 23. |
| Even to odd Log | pass | 0.00518627855019 | 122 | Reference 0.18074311, candidate 0.17555683; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.018100269, candidate 0.01891148; minimum fitted bin 29. Score -0.000811211151889. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.18074311, candidate 0.17555683; minimum fitted bin 23. Score 0.00518627855019. |
| Can | Can all four conditions be affirmed? | No. Follow 28752. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 28751

oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28749](#phase-28749)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0202346041056 | 55 | 1/62 versus 2/55. |
| 11 versus 01 | fail | -0.00205278592375 | 55 | 1/62 versus 1/55. |
| 11 versus 00 | fail | -0.031490015361 | 62 | 1/62 versus 3/63. |
| Worst across both unit halves | fail | -0.04 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/62 versus 2/55. Score -0.0202346041056. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.04. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28752

oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28750](#phase-28750)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.37405684145e-06 | 113 | Reference 0.018233495, candidate 0.018232121; minimum fitted bin 29. |
| Odd to even Log | pass | 1.53237262066e-05 | 113 | Reference 0.10128147, candidate 0.10126615; minimum fitted bin 29. |
| Even to odd Brier | fail | -6.08203876015e-06 | 122 | Reference 0.039563292, candidate 0.039569374; minimum fitted bin 33. |
| Even to odd Log | fail | -0.000130210410281 | 122 | Reference 0.17570862, candidate 0.17583883; minimum fitted bin 33. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018233495, candidate 0.018232121; minimum fitted bin 29. Score 1.37405684145e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17570862, candidate 0.17583883; minimum fitted bin 33. Score -0.000130210410281. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28753

oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28754](#phase-28754) / [28755](#phase-28755)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.121085436303 | 92 | 77/92 versus 137/143. |
| Odd units | fail | -0.155996645233 | 49 | 38/49 versus 68/73. |
| Even units | fail | -0.0787375415282 | 43 | 39/43 versus 69/70. |
| Equal-unit matched difference | fail | -0.0625 | 8 | 8 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 77/92 versus 137/143. Score -0.121085436303. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 62 units. Score -0.0625. |
| Can | Can all four conditions be affirmed? | No. Follow 28754, 28755. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28754

oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28753](#phase-28753) · Follow [28756](#phase-28756)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000158318556281 | 113 | Reference 0.054502247, candidate 0.054343928; minimum fitted bin 12. |
| Odd to even Log | pass | 0.00114365871226 | 113 | Reference 0.22783805, candidate 0.22669439; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00189832947773 | 122 | Reference 0.11641034, candidate 0.11451201; minimum fitted bin 14. |
| Even to odd Log | pass | 0.00893876970846 | 122 | Reference 0.40431712, candidate 0.39537835; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.054502247, candidate 0.054343928; minimum fitted bin 12. Score 0.000158318556281. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40431712, candidate 0.39537835; minimum fitted bin 14. Score 0.00893876970846. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28756. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28755

oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28753](#phase-28753) · Follow [28757](#phase-28757)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00260429045167 | 113 | Reference 0.051739638, candidate 0.054343928; minimum fitted bin 12. |
| Odd to even Log | fail | -0.00020504334129 | 113 | Reference 0.22648935, candidate 0.22669439; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00354762060137 | 122 | Reference 0.11805963, candidate 0.11451201; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0272339177639 | 122 | Reference 0.42261227, candidate 0.39537835; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051739638, candidate 0.054343928; minimum fitted bin 12. Score -0.00260429045167. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42261227, candidate 0.39537835; minimum fitted bin 14. Score 0.0272339177639. |
| Can | Can all four conditions be affirmed? | No. Follow 28757. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28756

oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28754](#phase-28754)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0830434782609 | 25 | 77/92 versus 23/25. |
| 11 versus 01 | fail | -0.163043478261 | 25 | 77/92 versus 25/25. |
| 11 versus 00 | fail | -0.120032725573 | 92 | 77/92 versus 89/93. |
| Worst across both unit halves | fail | -0.224489795918 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 77/92 versus 23/25. Score -0.0830434782609. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.224489795918. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28757

oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28755](#phase-28755)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000386144002403 | 113 | Reference 0.049055375, candidate 0.048669231; minimum fitted bin 49. |
| Odd to even Log | pass | 0.00172958068112 | 113 | Reference 0.2176908, candidate 0.21596121; minimum fitted bin 49. |
| Even to odd Brier | fail | -0.000356546665716 | 122 | Reference 0.11755369, candidate 0.11791024; minimum fitted bin 42. |
| Even to odd Log | fail | -0.00301714174976 | 122 | Reference 0.4137599, candidate 0.41677704; minimum fitted bin 42. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.049055375, candidate 0.048669231; minimum fitted bin 49. Score 0.000386144002403. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.4137599, candidate 0.41677704; minimum fitted bin 42. Score -0.00301714174976. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28758

oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28759](#phase-28759) / [28760](#phase-28760)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.134311340833 | 92 | 13/92 versus 1/143. |
| Odd units | pass | 0.190383002516 | 49 | 10/49 versus 1/73. |
| Even units | pass | 0.0697674418605 | 43 | 3/43 versus 0/70. |
| Equal-unit matched difference | pass | 0.125 | 8 | 8 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 13/92 versus 1/143. Score 0.134311340833. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 8 eligible of 62 units. Score 0.125. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28759, 28760. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28759

oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28758](#phase-28758) · Follow [28761](#phase-28761)

**Conclusion** · Passed: Odd to even Brier, Even to odd Brier, Even to odd Log. Failed: Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000288796525237 | 113 | Reference 0.034998227, candidate 0.034709431; minimum fitted bin 12. |
| Odd to even Log | fail | -0.00140766651394 | 113 | Reference 0.15201499, candidate 0.15342266; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.001833002799 | 122 | Reference 0.080952933, candidate 0.07911993; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0107159339383 | 122 | Reference 0.28098665, candidate 0.27027071; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Even to odd Brier, Even to odd Log. Failed: Odd to even Log. Pass. Reference 0.034998227, candidate 0.034709431; minimum fitted bin 12. Score 0.000288796525237. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.28098665, candidate 0.27027071; minimum fitted bin 14. Score 0.0107159339383. |
| Can | Can all four conditions be affirmed? | No. Follow 28761. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 28760

oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28758](#phase-28758) · Follow [28762](#phase-28762)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00140099931796 | 113 | Reference 0.033308431, candidate 0.034709431; minimum fitted bin 12. |
| Odd to even Log | pass | 0.000230970131703 | 113 | Reference 0.15365363, candidate 0.15342266; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00263770352879 | 122 | Reference 0.081757633, candidate 0.07911993; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0263601170577 | 122 | Reference 0.29663083, candidate 0.27027071; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.033308431, candidate 0.034709431; minimum fitted bin 12. Score -0.00140099931796. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.29663083, candidate 0.27027071; minimum fitted bin 14. Score 0.0263601170577. |
| Can | Can all four conditions be affirmed? | No. Follow 28762. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28761

oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28759](#phase-28759)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.101304347826 | 25 | 13/92 versus 1/25. |
| 11 versus 01 | pass | 0.141304347826 | 25 | 13/92 versus 0/25. |
| 11 versus 00 | pass | 0.141304347826 | 92 | 13/92 versus 0/93. |
| Worst across both unit halves | pass | 0.0697674418605 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 13/92 versus 1/25. Score 0.101304347826. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0697674418605. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28762

oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28760](#phase-28760)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000718723097069 | 113 | Reference 0.029433471, candidate 0.028714748; minimum fitted bin 49. |
| Odd to even Log | pass | 0.00527461759883 | 113 | Reference 0.14553334, candidate 0.14025872; minimum fitted bin 49. |
| Even to odd Brier | fail | -0.00033508247921 | 122 | Reference 0.082117957, candidate 0.08245304; minimum fitted bin 42. |
| Even to odd Log | fail | -0.00304309969338 | 122 | Reference 0.29809085, candidate 0.30113395; minimum fitted bin 42. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.029433471, candidate 0.028714748; minimum fitted bin 49. Score 0.000718723097069. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.29809085, candidate 0.30113395; minimum fitted bin 42. Score -0.00304309969338. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28763

oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28764](#phase-28764) / [28765](#phase-28765)

**Conclusion** · Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0132259045303 | 92 | 2/92 versus 5/143. |
| Odd units | fail | -0.0343863572826 | 49 | 1/49 versus 4/73. |
| Even units | pass | 0.00897009966777 | 43 | 1/43 versus 1/70. |
| Equal-unit matched difference | fail | -0.0625 | 8 | 8 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Fail. 2/92 versus 5/143. Score -0.0132259045303. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 62 units. Score -0.0625. |
| Can | Can all four conditions be affirmed? | No. Follow 28764, 28765. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28764

oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28763](#phase-28763) · Follow [28766](#phase-28766)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00160406949743 | 113 | Reference 0.018344299, candidate 0.019948369; minimum fitted bin 12. |
| Odd to even Log | fail | -0.00981229410249 | 113 | Reference 0.10208087, candidate 0.11189316; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.000165160783939 | 122 | Reference 0.039529184, candidate 0.039364024; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0029288950059 | 122 | Reference 0.17485523, candidate 0.17192634; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.018344299, candidate 0.019948369; minimum fitted bin 12. Score -0.00160406949743. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17485523, candidate 0.17192634; minimum fitted bin 14. Score 0.0029288950059. |
| Can | Can all four conditions be affirmed? | No. Follow 28766. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28765

oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28763](#phase-28763) · Follow [28767](#phase-28767)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00122190858467 | 113 | Reference 0.01872646, candidate 0.019948369; minimum fitted bin 12. |
| Odd to even Log | fail | -0.00873379307401 | 113 | Reference 0.10315937, candidate 0.11189316; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.000172210724 | 122 | Reference 0.039536234, candidate 0.039364024; minimum fitted bin 14. |
| Even to odd Log | pass | 0.00306763162904 | 122 | Reference 0.17499397, candidate 0.17192634; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.01872646, candidate 0.019948369; minimum fitted bin 12. Score -0.00122190858467. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.17499397, candidate 0.17192634; minimum fitted bin 14. Score 0.00306763162904. |
| Can | Can all four conditions be affirmed? | No. Follow 28767. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28766

oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28764](#phase-28764)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0182608695652 | 25 | 2/92 versus 1/25. |
| 11 versus 01 | pass | 0.0217391304348 | 25 | 2/92 versus 0/25. |
| 11 versus 00 | fail | -0.0212716222534 | 92 | 2/92 versus 4/93. |
| Worst across both unit halves | fail | -0.0795918367347 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 2/92 versus 1/25. Score -0.0182608695652. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0795918367347. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28767

oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28765](#phase-28765)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.75358833132e-05 | 113 | Reference 0.018347408, candidate 0.018329872; minimum fitted bin 49. |
| Odd to even Log | pass | 0.000191478863146 | 113 | Reference 0.102233, candidate 0.10204152; minimum fitted bin 49. |
| Even to odd Brier | pass | 1.97702275403e-06 | 122 | Reference 0.039710638, candidate 0.039708661; minimum fitted bin 42. |
| Even to odd Log | pass | 3.52657144022e-05 | 122 | Reference 0.17876575, candidate 0.17873049; minimum fitted bin 42. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.018347408, candidate 0.018329872; minimum fitted bin 49. Score 1.75358833132e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.17876575, candidate 0.17873049; minimum fitted bin 42. Score 3.52657144022e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28768

oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28769](#phase-28769) / [28770](#phase-28770)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.121085436303 | 92 | 77/92 versus 137/143. |
| Odd units | fail | -0.173340961098 | 46 | 35/46 versus 71/76. |
| Even units | fail | -0.0720311486048 | 46 | 42/46 versus 66/67. |
| Equal-unit matched difference | fail | -0.166666666667 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 77/92 versus 137/143. Score -0.121085436303. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 62 units. Score -0.166666666667. |
| Can | Can all four conditions be affirmed? | No. Follow 28769, 28770. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28769

oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28768](#phase-28768) · Follow [28771](#phase-28771)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000647742323336 | 113 | Reference 0.054502247, candidate 0.055149989; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00188187886369 | 113 | Reference 0.22783805, candidate 0.22971993; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.00143174109636 | 122 | Reference 0.11641034, candidate 0.1149786; minimum fitted bin 11. |
| Even to odd Log | pass | 0.00735256924308 | 122 | Reference 0.40431712, candidate 0.39696455; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.054502247, candidate 0.055149989; minimum fitted bin 14. Score -0.000647742323336. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40431712, candidate 0.39696455; minimum fitted bin 11. Score 0.00735256924308. |
| Can | Can all four conditions be affirmed? | No. Follow 28771. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28770

oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28768](#phase-28768) · Follow [28772](#phase-28772)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00411481662831 | 113 | Reference 0.051035173, candidate 0.055149989; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00621112875452 | 113 | Reference 0.2235088, candidate 0.22971993; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.00326345321572 | 122 | Reference 0.11824206, candidate 0.1149786; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0274849542114 | 122 | Reference 0.42444951, candidate 0.39696455; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051035173, candidate 0.055149989; minimum fitted bin 14. Score -0.00411481662831. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42444951, candidate 0.39696455; minimum fitted bin 11. Score 0.0274849542114. |
| Can | Can all four conditions be affirmed? | No. Follow 28772. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28771

oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28769](#phase-28769)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0830434782609 | 25 | 77/92 versus 23/25. |
| 11 versus 01 | fail | -0.163043478261 | 25 | 77/92 versus 25/25. |
| 11 versus 00 | fail | -0.120032725573 | 92 | 77/92 versus 89/93. |
| Worst across both unit halves | fail | -0.239130434783 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 77/92 versus 23/25. Score -0.0830434782609. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.239130434783. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28772

oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28770](#phase-28770)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000458636090546 | 113 | Reference 0.049941878, candidate 0.049483242; minimum fitted bin 47. |
| Odd to even Log | pass | 0.00197462264005 | 113 | Reference 0.22087625, candidate 0.21890163; minimum fitted bin 47. |
| Even to odd Brier | fail | -0.000301542600584 | 122 | Reference 0.11788297, candidate 0.11818451; minimum fitted bin 45. |
| Even to odd Log | fail | -0.00262958801152 | 122 | Reference 0.41583083, candidate 0.41846042; minimum fitted bin 45. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.049941878, candidate 0.049483242; minimum fitted bin 47. Score 0.000458636090546. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.41583083, candidate 0.41846042; minimum fitted bin 45. Score -0.00262958801152. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
