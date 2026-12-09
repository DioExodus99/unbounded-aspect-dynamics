# Ion hydration and experience · individual phases

## Phase 28773

oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28774](#phase-28774) / [28775](#phase-28775)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.116448768623 | 92 | 12/92 versus 2/143. |
| Odd units | pass | 0.169336384439 | 46 | 9/46 versus 2/76. |
| Even units | pass | 0.0652173913043 | 46 | 3/46 versus 0/67. |
| Equal-unit matched difference | pass | 0.166666666667 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 12/92 versus 2/143. Score 0.116448768623. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 9 eligible of 62 units. Score 0.166666666667. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28774, 28775. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28774

oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28773](#phase-28773) · Follow [28776](#phase-28776)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000678126226227 | 113 | Reference 0.034998227, candidate 0.035676354; minimum fitted bin 14. |
| Odd to even Log | fail | -0.0050336940727 | 113 | Reference 0.15201499, candidate 0.15704868; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.000755261463767 | 122 | Reference 0.080952933, candidate 0.080197671; minimum fitted bin 11. |
| Even to odd Log | pass | 0.00158485646317 | 122 | Reference 0.28098665, candidate 0.27940179; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.034998227, candidate 0.035676354; minimum fitted bin 14. Score -0.000678126226227. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.28098665, candidate 0.27940179; minimum fitted bin 11. Score 0.00158485646317. |
| Can | Can all four conditions be affirmed? | No. Follow 28776. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28775

oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28773](#phase-28773) · Follow [28777](#phase-28777)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.004421461432 | 113 | Reference 0.031254892, candidate 0.035676354; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00626206022155 | 113 | Reference 0.15078662, candidate 0.15704868; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.00254643708398 | 122 | Reference 0.082744108, candidate 0.080197671; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0355639547279 | 122 | Reference 0.31496574, candidate 0.27940179; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.031254892, candidate 0.035676354; minimum fitted bin 14. Score -0.004421461432. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.31496574, candidate 0.27940179; minimum fitted bin 11. Score 0.0355639547279. |
| Can | Can all four conditions be affirmed? | No. Follow 28777. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28776

oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28774](#phase-28774)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0504347826087 | 25 | 12/92 versus 2/25. |
| 11 versus 01 | pass | 0.130434782609 | 25 | 12/92 versus 0/25. |
| 11 versus 00 | pass | 0.130434782609 | 92 | 12/92 versus 0/93. |
| Worst across both unit halves | pass | 0.0418060200669 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 12/92 versus 2/25. Score 0.0504347826087. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0418060200669. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28777

oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28775](#phase-28775)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00052817434561 | 113 | Reference 0.029974942, candidate 0.029446768; minimum fitted bin 47. |
| Odd to even Log | pass | 0.00334537556198 | 113 | Reference 0.15058522, candidate 0.14723984; minimum fitted bin 47. |
| Even to odd Brier | fail | -0.000279813170686 | 122 | Reference 0.082963201, candidate 0.083243014; minimum fitted bin 45. |
| Even to odd Log | fail | -0.0032078335243 | 122 | Reference 0.3094072, candidate 0.31261504; minimum fitted bin 45. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.029974942, candidate 0.029446768; minimum fitted bin 47. Score 0.00052817434561. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.3094072, candidate 0.31261504; minimum fitted bin 45. Score -0.0032078335243. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28778

oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28779](#phase-28779) / [28780](#phase-28780)

**Conclusion** · Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.00463666768015 | 92 | 3/92 versus 4/143. |
| Odd units | pass | 0.00400457665904 | 46 | 2/46 versus 3/76. |
| Even units | pass | 0.00681375730045 | 46 | 1/46 versus 1/67. |
| Equal-unit matched difference | fail | 0 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Pass. 3/92 versus 4/143. Score 0.00463666768015. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28779, 28780. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28779

oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28778](#phase-28778) · Follow [28781](#phase-28781)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000482865405241 | 113 | Reference 0.018344299, candidate 0.018827165; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00368594346686 | 113 | Reference 0.10208087, candidate 0.10576681; minimum fitted bin 14. |
| Even to odd Brier | fail | -1.58231193489e-05 | 122 | Reference 0.039529184, candidate 0.039545007; minimum fitted bin 11. |
| Even to odd Log | pass | 0.000344136573466 | 122 | Reference 0.17485523, candidate 0.1745111; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.018344299, candidate 0.018827165; minimum fitted bin 14. Score -0.000482865405241. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17485523, candidate 0.1745111; minimum fitted bin 11. Score 0.000344136573466. |
| Can | Can all four conditions be affirmed? | No. Follow 28781. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 28780

oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28778](#phase-28778) · Follow [28782](#phase-28782)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000455239315162 | 113 | Reference 0.018371925, candidate 0.018827165; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00338595128432 | 113 | Reference 0.10238086, candidate 0.10576681; minimum fitted bin 14. |
| Even to odd Brier | fail | -1.54350182925e-05 | 122 | Reference 0.039529572, candidate 0.039545007; minimum fitted bin 11. |
| Even to odd Log | pass | 0.000351773863435 | 122 | Reference 0.17486287, candidate 0.1745111; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.018371925, candidate 0.018827165; minimum fitted bin 14. Score -0.000455239315162. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.17486287, candidate 0.1745111; minimum fitted bin 11. Score 0.000351773863435. |
| Can | Can all four conditions be affirmed? | No. Follow 28782. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 28781

oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28779](#phase-28779)

**Conclusion** · Passed: 11 versus 10, 11 versus 01. Failed: 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0326086956522 | 25 | 3/92 versus 0/25. |
| 11 versus 01 | pass | 0.0326086956522 | 25 | 3/92 versus 0/25. |
| 11 versus 00 | fail | -0.010402057036 | 92 | 3/92 versus 4/93. |
| Worst across both unit halves | fail | -0.0190217391304 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01. Failed: 11 versus 00, Worst across both unit halves. Pass. 3/92 versus 0/25. Score 0.0326086956522. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0190217391304. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28782

oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28780](#phase-28780)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.58448297588e-06 | 113 | Reference 0.018216563, candidate 0.018214978; minimum fitted bin 47. |
| Odd to even Log | pass | 1.72687633634e-05 | 113 | Reference 0.10107891, candidate 0.10106164; minimum fitted bin 47. |
| Even to odd Brier | fail | -3.16350760506e-06 | 122 | Reference 0.039593073, candidate 0.039596236; minimum fitted bin 45. |
| Even to odd Log | fail | -5.99162542679e-05 | 122 | Reference 0.17626944, candidate 0.17632936; minimum fitted bin 45. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018216563, candidate 0.018214978; minimum fitted bin 47. Score 1.58448297588e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17626944, candidate 0.17632936; minimum fitted bin 45. Score -5.99162542679e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28783

oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28784](#phase-28784) / [28785](#phase-28785)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0441553321506 | 57 | 50/57 versus 164/178. |
| Odd units | fail | -0.069395711501 | 27 | 22/27 versus 84/95. |
| Even units | fail | -0.0305220883534 | 30 | 28/30 versus 80/83. |
| Equal-unit matched difference | fail | -0.166666666667 | 6 | 6 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 50/57 versus 164/178. Score -0.0441553321506. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 6 eligible of 62 units. Score -0.166666666667. |
| Can | Can all four conditions be affirmed? | No. Follow 28784, 28785. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28784

oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28783](#phase-28783) · Follow [28786](#phase-28786)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00116701610246 | 113 | Reference 0.054502247, candidate 0.055669263; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00477793628444 | 113 | Reference 0.22783805, candidate 0.23261599; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.000909347083362 | 122 | Reference 0.11641034, candidate 0.115501; minimum fitted bin 26. |
| Even to odd Log | pass | 0.00125464994073 | 122 | Reference 0.40431712, candidate 0.40306247; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.054502247, candidate 0.055669263; minimum fitted bin 29. Score -0.00116701610246. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40431712, candidate 0.40306247; minimum fitted bin 26. Score 0.00125464994073. |
| Can | Can all four conditions be affirmed? | No. Follow 28786. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28785

oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28783](#phase-28783) · Follow [28787](#phase-28787)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00432099471987 | 113 | Reference 0.051348268, candidate 0.055669263; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00434767660241 | 113 | Reference 0.22826831, candidate 0.23261599; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00527648496966 | 122 | Reference 0.12077748, candidate 0.115501; minimum fitted bin 26. |
| Even to odd Log | pass | 0.0380776320247 | 122 | Reference 0.4411401, candidate 0.40306247; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051348268, candidate 0.055669263; minimum fitted bin 29. Score -0.00432099471987. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4411401, candidate 0.40306247; minimum fitted bin 26. Score 0.0380776320247. |
| Can | Can all four conditions be affirmed? | No. Follow 28787. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28786

oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28784](#phase-28784)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0438596491228 | 57 | 50/57 versus 50/60. |
| 11 versus 01 | fail | -0.0894736842105 | 57 | 50/57 versus 58/60. |
| 11 versus 00 | fail | -0.0883242589232 | 57 | 50/57 versus 56/58. |
| Worst across both unit halves | fail | -0.151851851852 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 50/57 versus 50/60. Score 0.0438596491228. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.151851851852. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28787

oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28785](#phase-28785)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.98438442393e-05 | 113 | Reference 0.050744095, candidate 0.050694251; minimum fitted bin 29. |
| Odd to even Log | pass | 0.000192463363528 | 113 | Reference 0.22772737, candidate 0.22753491; minimum fitted bin 29. |
| Even to odd Brier | fail | -5.90580849675e-05 | 122 | Reference 0.12023374, candidate 0.12029279; minimum fitted bin 30. |
| Even to odd Log | fail | -0.000513997195936 | 122 | Reference 0.43558356, candidate 0.43609756; minimum fitted bin 30. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050744095, candidate 0.050694251; minimum fitted bin 29. Score 4.98438442393e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43558356, candidate 0.43609756; minimum fitted bin 30. Score -0.000513997195936. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28788

oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28789](#phase-28789) / [28790](#phase-28790)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.06031933767 | 57 | 6/57 versus 8/178. |
| Odd units | pass | 0.0744639376218 | 27 | 4/27 versus 7/95. |
| Even units | pass | 0.0546184738956 | 30 | 2/30 versus 1/83. |
| Equal-unit matched difference | pass | 0.166666666667 | 6 | 6 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 6/57 versus 8/178. Score 0.06031933767. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 6 eligible of 62 units. Score 0.166666666667. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28789, 28790. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28789

oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28788](#phase-28788) · Follow [28791](#phase-28791)

**Conclusion** · Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0015054457687 | 113 | Reference 0.034998227, candidate 0.036503673; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00687268113914 | 113 | Reference 0.15201499, candidate 0.15888767; minimum fitted bin 29. |
| Even to odd Brier | pass | 8.11935453142e-05 | 122 | Reference 0.080952933, candidate 0.080871739; minimum fitted bin 26. |
| Even to odd Log | fail | -0.00360184090319 | 122 | Reference 0.28098665, candidate 0.28458849; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Fail. Reference 0.034998227, candidate 0.036503673; minimum fitted bin 29. Score -0.0015054457687. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.28098665, candidate 0.28458849; minimum fitted bin 26. Score -0.00360184090319. |
| Can | Can all four conditions be affirmed? | No. Follow 28791. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28790

oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28788](#phase-28788) · Follow [28792](#phase-28792)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00533626359305 | 113 | Reference 0.03116741, candidate 0.036503673; minimum fitted bin 29. |
| Odd to even Log | pass | 0.00234088772088 | 113 | Reference 0.16122856, candidate 0.15888767; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00469320482439 | 122 | Reference 0.085564944, candidate 0.080871739; minimum fitted bin 26. |
| Even to odd Log | pass | 0.0594283735103 | 122 | Reference 0.34401686, candidate 0.28458849; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.03116741, candidate 0.036503673; minimum fitted bin 29. Score -0.00533626359305. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.34401686, candidate 0.28458849; minimum fitted bin 26. Score 0.0594283735103. |
| Can | Can all four conditions be affirmed? | No. Follow 28792. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28791

oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28789](#phase-28789)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0280701754386 | 57 | 6/57 versus 8/60. |
| 11 versus 01 | pass | 0.105263157895 | 57 | 6/57 versus 0/60. |
| 11 versus 00 | pass | 0.105263157895 | 57 | 6/57 versus 0/58. |
| Worst across both unit halves | fail | -0.0706018518519 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 6/57 versus 8/60. Score -0.0280701754386. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0706018518519. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28792

oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28790](#phase-28790)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.06323559898e-05 | 113 | Reference 0.030284027, candidate 0.030223394; minimum fitted bin 29. |
| Odd to even Log | pass | 0.000306194313099 | 113 | Reference 0.15754321, candidate 0.15723701; minimum fitted bin 29. |
| Even to odd Brier | fail | -0.000150925815746 | 122 | Reference 0.084851468, candidate 0.085002394; minimum fitted bin 30. |
| Even to odd Log | fail | -0.00184492412234 | 122 | Reference 0.33629221, candidate 0.33813713; minimum fitted bin 30. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030284027, candidate 0.030223394; minimum fitted bin 29. Score 6.06323559898e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33629221, candidate 0.33813713; minimum fitted bin 30. Score -0.00184492412234. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28793

oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28794](#phase-28794) / [28795](#phase-28795)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0161640055194 | 57 | 1/57 versus 6/178. |
| Odd units | fail | -0.00506822612086 | 27 | 1/27 versus 4/95. |
| Even units | fail | -0.0240963855422 | 30 | 0/30 versus 2/83. |
| Equal-unit matched difference | fail | 0 | 6 | 6 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/57 versus 6/178. Score -0.0161640055194. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 6 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28794, 28795. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28794

oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28793](#phase-28793) · Follow [28796](#phase-28796)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000841382888501 | 113 | Reference 0.018344299, candidate 0.019185682; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00720116815848 | 113 | Reference 0.10208087, candidate 0.10928204; minimum fitted bin 29. |
| Even to odd Brier | fail | -0.000571508979296 | 122 | Reference 0.039529184, candidate 0.040100693; minimum fitted bin 26. |
| Even to odd Log | fail | -0.0104482044714 | 122 | Reference 0.17485523, candidate 0.18530344; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018344299, candidate 0.019185682; minimum fitted bin 29. Score -0.000841382888501. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.17485523, candidate 0.18530344; minimum fitted bin 26. Score -0.0104482044714. |
| Can | Can all four conditions be affirmed? | No. Follow 28796. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28795

oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28793](#phase-28793) · Follow [28797](#phase-28797)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00089663506866 | 113 | Reference 0.018289047, candidate 0.019185682; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00780115252357 | 113 | Reference 0.10148088, candidate 0.10928204; minimum fitted bin 29. |
| Even to odd Brier | fail | -0.000572091130881 | 122 | Reference 0.039528602, candidate 0.040100693; minimum fitted bin 26. |
| Even to odd Log | fail | -0.0104596604063 | 122 | Reference 0.17484378, candidate 0.18530344; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018289047, candidate 0.019185682; minimum fitted bin 29. Score -0.00089663506866. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17484378, candidate 0.18530344; minimum fitted bin 26. Score -0.0104596604063. |
| Can | Can all four conditions be affirmed? | No. Follow 28797. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28796

oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28794](#phase-28794)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0157894736842 | 57 | 1/57 versus 2/60. |
| 11 versus 01 | fail | -0.0157894736842 | 57 | 1/57 versus 2/60. |
| 11 versus 00 | fail | -0.0169388989716 | 57 | 1/57 versus 2/58. |
| Worst across both unit halves | fail | -0.0357142857143 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/57 versus 2/60. Score -0.0157894736842. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0357142857143. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28797

oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28795](#phase-28795)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.33629942824e-06 | 113 | Reference 0.018231731, candidate 0.018230395; minimum fitted bin 29. |
| Odd to even Log | pass | 1.49101490939e-05 | 113 | Reference 0.10126172, candidate 0.10124681; minimum fitted bin 29. |
| Even to odd Brier | fail | -4.53886136276e-06 | 122 | Reference 0.039579657, candidate 0.039584196; minimum fitted bin 30. |
| Even to odd Log | fail | -9.66745300303e-05 | 122 | Reference 0.17601308, candidate 0.17610975; minimum fitted bin 30. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018231731, candidate 0.018230395; minimum fitted bin 29. Score 1.33629942824e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17601308, candidate 0.17610975; minimum fitted bin 30. Score -9.66745300303e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28798

oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28799](#phase-28799) / [28800](#phase-28800)

**Conclusion** · Passed: Equal-unit matched difference. Failed: Pooled rate difference, Odd units, Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0297157622739 | 63 | 56/63 versus 158/172. |
| Odd units | fail | -0.0471014492754 | 30 | 25/30 versus 81/92. |
| Even units | fail | -0.0231060606061 | 33 | 31/33 versus 77/80. |
| Equal-unit matched difference | pass | 0.214285714286 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Equal-unit matched difference. Failed: Pooled rate difference, Odd units, Even units. Fail. 56/63 versus 158/172. Score -0.0297157622739. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 7 eligible of 62 units. Score 0.214285714286. |
| Can | Can all four conditions be affirmed? | No. Follow 28799, 28800. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 28799

oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28798](#phase-28798) · Follow [28801](#phase-28801)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000750324426701 | 113 | Reference 0.053213029, candidate 0.053963354; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00255592520927 | 113 | Reference 0.22086869, candidate 0.22342462; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00224653511281 | 122 | Reference 0.11447377, candidate 0.11222724; minimum fitted bin 26. |
| Even to odd Log | pass | 0.0207904301338 | 122 | Reference 0.40628981, candidate 0.38549938; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.053213029, candidate 0.053963354; minimum fitted bin 30. Score -0.000750324426701. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40628981, candidate 0.38549938; minimum fitted bin 26. Score 0.0207904301338. |
| Can | Can all four conditions be affirmed? | No. Follow 28801. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28800

oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28798](#phase-28798) · Follow [28802](#phase-28802)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00266112899053 | 113 | Reference 0.051302225, candidate 0.053963354; minimum fitted bin 30. |
| Odd to even Log | pass | 0.00457143222762 | 113 | Reference 0.22799605, candidate 0.22342462; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00752439168823 | 122 | Reference 0.11975163, candidate 0.11222724; minimum fitted bin 26. |
| Even to odd Log | pass | 0.0449373925728 | 122 | Reference 0.43043677, candidate 0.38549938; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.051302225, candidate 0.053963354; minimum fitted bin 30. Score -0.00266112899053. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.43043677, candidate 0.38549938; minimum fitted bin 26. Score 0.0449373925728. |
| Can | Can all four conditions be affirmed? | No. Follow 28802. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28801

oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28799](#phase-28799)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0925925925926 | 54 | 56/63 versus 43/54. |
| 11 versus 01 | fail | -0.0925925925926 | 54 | 56/63 versus 53/54. |
| 11 versus 00 | fail | -0.0798611111111 | 63 | 56/63 versus 62/64. |
| Worst across both unit halves | fail | -0.133333333333 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 56/63 versus 43/54. Score 0.0925925925926. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.133333333333. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28802

oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28800](#phase-28800)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.26730856511e-05 | 113 | Reference 0.050792086, candidate 0.050759413; minimum fitted bin 31. |
| Odd to even Log | pass | 0.000128682845412 | 113 | Reference 0.22808061, candidate 0.22795193; minimum fitted bin 31. |
| Even to odd Brier | fail | -5.71199215211e-05 | 122 | Reference 0.12026869, candidate 0.12032581; minimum fitted bin 30. |
| Even to odd Log | fail | -0.000498090506031 | 122 | Reference 0.43592156, candidate 0.43641965; minimum fitted bin 30. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050792086, candidate 0.050759413; minimum fitted bin 31. Score 3.26730856511e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43592156, candidate 0.43641965; minimum fitted bin 30. Score -0.000498090506031. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28803

oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28804](#phase-28804) / [28805](#phase-28805)

**Conclusion** · Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0487264673311 | 63 | 6/63 versus 8/172. |
| Odd units | pass | 0.0572463768116 | 30 | 4/30 versus 7/92. |
| Even units | pass | 0.0481060606061 | 33 | 2/33 versus 1/80. |
| Equal-unit matched difference | fail | -0.285714285714 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Pass. 6/63 versus 8/172. Score 0.0487264673311. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 7 eligible of 62 units. Score -0.285714285714. |
| Can | Can all four conditions be affirmed? | No. Follow 28804, 28805. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28804

oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28803](#phase-28803) · Follow [28806](#phase-28806)

**Conclusion** · Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00233076699666 | 113 | Reference 0.036213775, candidate 0.038544542; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00810765964487 | 113 | Reference 0.1589907, candidate 0.16709836; minimum fitted bin 30. |
| Even to odd Brier | pass | 3.36874293806e-06 | 122 | Reference 0.080862046, candidate 0.080858677; minimum fitted bin 26. |
| Even to odd Log | fail | -0.00439444472072 | 122 | Reference 0.27964128, candidate 0.28403572; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Fail. Reference 0.036213775, candidate 0.038544542; minimum fitted bin 30. Score -0.00233076699666. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.27964128, candidate 0.28403572; minimum fitted bin 26. Score -0.00439444472072. |
| Can | Can all four conditions be affirmed? | No. Follow 28806. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28805

oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28803](#phase-28803) · Follow [28807](#phase-28807)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00679698489285 | 113 | Reference 0.031747557, candidate 0.038544542; minimum fitted bin 30. |
| Odd to even Log | fail | -0.0025504238042 | 113 | Reference 0.16454794, candidate 0.16709836; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00473712338618 | 122 | Reference 0.0855958, candidate 0.080858677; minimum fitted bin 26. |
| Even to odd Log | pass | 0.0604396978475 | 122 | Reference 0.34447542, candidate 0.28403572; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.031747557, candidate 0.038544542; minimum fitted bin 30. Score -0.00679698489285. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.34447542, candidate 0.28403572; minimum fitted bin 26. Score 0.0604396978475. |
| Can | Can all four conditions be affirmed? | No. Follow 28807. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28806

oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28804](#phase-28804)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0529100529101 | 54 | 6/63 versus 8/54. |
| 11 versus 01 | pass | 0.0952380952381 | 54 | 6/63 versus 0/54. |
| 11 versus 00 | pass | 0.0952380952381 | 63 | 6/63 versus 0/64. |
| Worst across both unit halves | fail | -0.116666666667 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 6/63 versus 8/54. Score -0.0529100529101. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.116666666667. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28807

oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28805](#phase-28805)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.78526158516e-05 | 113 | Reference 0.030386362, candidate 0.03033851; minimum fitted bin 31. |
| Odd to even Log | pass | 0.00024584044967 | 113 | Reference 0.15828334, candidate 0.1580375; minimum fitted bin 31. |
| Even to odd Brier | fail | -0.000146289802679 | 122 | Reference 0.084892617, candidate 0.085038906; minimum fitted bin 30. |
| Even to odd Log | fail | -0.00180360972672 | 122 | Reference 0.33682835, candidate 0.33863196; minimum fitted bin 30. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030386362, candidate 0.03033851; minimum fitted bin 31. Score 4.78526158516e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33682835, candidate 0.33863196; minimum fitted bin 30. Score -0.00180360972672. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28808

oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28809](#phase-28809) / [28810](#phase-28810)

**Conclusion** · Passed: Equal-unit matched difference. Failed: Pooled rate difference, Odd units, Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0190107050572 | 63 | 1/63 versus 6/172. |
| Odd units | fail | -0.0101449275362 | 30 | 1/30 versus 4/92. |
| Even units | fail | -0.025 | 33 | 0/33 versus 2/80. |
| Equal-unit matched difference | pass | 0.0714285714286 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Equal-unit matched difference. Failed: Pooled rate difference, Odd units, Even units. Fail. 1/63 versus 6/172. Score -0.0190107050572. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 7 eligible of 62 units. Score 0.0714285714286. |
| Can | Can all four conditions be affirmed? | No. Follow 28809, 28810. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 28809

oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28808](#phase-28808) · Follow [28811](#phase-28811)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0006074097706 | 113 | Reference 0.018574517, candidate 0.019181927; minimum fitted bin 30. |
| Odd to even Log | fail | -0.0048069693351 | 113 | Reference 0.10460851, candidate 0.10941548; minimum fitted bin 30. |
| Even to odd Brier | fail | -0.000525139266926 | 122 | Reference 0.040044816, candidate 0.040569956; minimum fitted bin 26. |
| Even to odd Log | pass | 0.00430601964284 | 122 | Reference 0.19247279, candidate 0.18816677; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.018574517, candidate 0.019181927; minimum fitted bin 30. Score -0.0006074097706. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19247279, candidate 0.18816677; minimum fitted bin 26. Score 0.00430601964284. |
| Can | Can all four conditions be affirmed? | No. Follow 28811. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 28810

oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28808](#phase-28808) · Follow [28812](#phase-28812)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0010816576503 | 113 | Reference 0.018100269, candidate 0.019181927; minimum fitted bin 30. |
| Odd to even Log | fail | -0.0100122497039 | 113 | Reference 0.09940323, candidate 0.10941548; minimum fitted bin 30. |
| Even to odd Brier | fail | -0.000997171957841 | 122 | Reference 0.039572784, candidate 0.040569956; minimum fitted bin 26. |
| Even to odd Log | fail | -0.00742366198548 | 122 | Reference 0.18074311, candidate 0.18816677; minimum fitted bin 26. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018100269, candidate 0.019181927; minimum fitted bin 30. Score -0.0010816576503. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.18074311, candidate 0.18816677; minimum fitted bin 26. Score -0.00742366198548. |
| Can | Can all four conditions be affirmed? | No. Follow 28812. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28811

oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28809](#phase-28809)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0396825396825 | 54 | 1/63 versus 3/54. |
| 11 versus 01 | fail | -0.0026455026455 | 54 | 1/63 versus 1/54. |
| 11 versus 00 | fail | -0.015376984127 | 63 | 1/63 versus 2/64. |
| Worst across both unit halves | fail | -0.0769230769231 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/63 versus 3/54. Score -0.0396825396825. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28812

oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28810](#phase-28810)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 8.25740827017e-07 | 113 | Reference 0.018204317, candidate 0.018203491; minimum fitted bin 31. |
| Odd to even Log | pass | 9.29502996813e-06 | 113 | Reference 0.10095297, candidate 0.10094368; minimum fitted bin 31. |
| Even to odd Brier | fail | -4.59378400439e-06 | 122 | Reference 0.039574642, candidate 0.039579236; minimum fitted bin 30. |
| Even to odd Log | fail | -9.7297025041e-05 | 122 | Reference 0.17589877, candidate 0.17599607; minimum fitted bin 30. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018204317, candidate 0.018203491; minimum fitted bin 31. Score 8.25740827017e-07. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17589877, candidate 0.17599607; minimum fitted bin 30. Score -9.7297025041e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28813

oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28814](#phase-28814) / [28815](#phase-28815)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.134150148275 | 86 | 71/86 versus 143/149. |
| Odd units | fail | -0.185897435897 | 44 | 33/44 versus 73/78. |
| Even units | fail | -0.0811535881958 | 42 | 38/42 versus 70/71. |
| Equal-unit matched difference | fail | -0.2 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 71/86 versus 143/149. Score -0.134150148275. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 62 units. Score -0.2. |
| Can | Can all four conditions be affirmed? | No. Follow 28814, 28815. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28814

oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28813](#phase-28813) · Follow [28816](#phase-28816)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00100522438608 | 113 | Reference 0.053213029, candidate 0.054218254; minimum fitted bin 15. |
| Odd to even Log | fail | -0.00275066276054 | 113 | Reference 0.22086869, candidate 0.22361935; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00136161675555 | 122 | Reference 0.11447377, candidate 0.11311215; minimum fitted bin 16. |
| Even to odd Log | pass | 0.0112604360312 | 122 | Reference 0.40628981, candidate 0.39502937; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.053213029, candidate 0.054218254; minimum fitted bin 15. Score -0.00100522438608. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40628981, candidate 0.39502937; minimum fitted bin 16. Score 0.0112604360312. |
| Can | Can all four conditions be affirmed? | No. Follow 28816. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28815

oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28813](#phase-28813) · Follow [28817](#phase-28817)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00247861585698 | 113 | Reference 0.051739638, candidate 0.054218254; minimum fitted bin 15. |
| Odd to even Log | pass | 0.00286999667322 | 113 | Reference 0.22648935, candidate 0.22361935; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00494748059176 | 122 | Reference 0.11805963, candidate 0.11311215; minimum fitted bin 16. |
| Even to odd Log | pass | 0.0275828980017 | 122 | Reference 0.42261227, candidate 0.39502937; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.051739638, candidate 0.054218254; minimum fitted bin 15. Score -0.00247861585698. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42261227, candidate 0.39502937; minimum fitted bin 16. Score 0.0275828980017. |
| Can | Can all four conditions be affirmed? | No. Follow 28817. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28816

oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28814](#phase-28814)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0776444111028 | 31 | 71/86 versus 28/31. |
| 11 versus 01 | fail | -0.174418604651 | 31 | 71/86 versus 31/31. |
| 11 versus 00 | fail | -0.13993584603 | 86 | 71/86 versus 84/87. |
| Worst across both unit halves | fail | -0.25 | 14 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 71/86 versus 28/31. Score -0.0776444111028. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.25. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28817

oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28815](#phase-28815)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000484905647464 | 113 | Reference 0.049888091, candidate 0.049403185; minimum fitted bin 46. |
| Odd to even Log | pass | 0.00208093800986 | 113 | Reference 0.22043181, candidate 0.21835087; minimum fitted bin 46. |
| Even to odd Brier | fail | -0.000414843967795 | 122 | Reference 0.11705316, candidate 0.117468; minimum fitted bin 40. |
| Even to odd Log | fail | -0.00336843978072 | 122 | Reference 0.40986437, candidate 0.41323281; minimum fitted bin 40. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.049888091, candidate 0.049403185; minimum fitted bin 46. Score 0.000484905647464. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.40986437, candidate 0.41323281; minimum fitted bin 40. Score -0.00336843978072. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28818

oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28819](#phase-28819) / [28820](#phase-28820)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.144451381302 | 86 | 13/86 versus 1/149. |
| Odd units | pass | 0.214452214452 | 44 | 10/44 versus 1/78. |
| Even units | pass | 0.0714285714286 | 42 | 3/42 versus 0/71. |
| Equal-unit matched difference | pass | 0.25 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 13/86 versus 1/149. Score 0.144451381302. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 62 units. Score 0.25. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28819, 28820. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28819

oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28818](#phase-28818) · Follow [28821](#phase-28821)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00035356227802 | 113 | Reference 0.036213775, candidate 0.036567338; minimum fitted bin 15. |
| Odd to even Log | fail | -0.000124592851145 | 113 | Reference 0.1589907, candidate 0.15911529; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00235433617146 | 122 | Reference 0.080862046, candidate 0.07850771; minimum fitted bin 16. |
| Even to odd Log | pass | 0.0134280177434 | 122 | Reference 0.27964128, candidate 0.26621326; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.036213775, candidate 0.036567338; minimum fitted bin 15. Score -0.00035356227802. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.27964128, candidate 0.26621326; minimum fitted bin 16. Score 0.0134280177434. |
| Can | Can all four conditions be affirmed? | No. Follow 28821. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28820

oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28818](#phase-28818) · Follow [28822](#phase-28822)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00325890608471 | 113 | Reference 0.033308431, candidate 0.036567338; minimum fitted bin 15. |
| Odd to even Log | fail | -0.00546166730395 | 113 | Reference 0.15365363, candidate 0.15911529; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00324992398156 | 122 | Reference 0.081757633, candidate 0.07850771; minimum fitted bin 16. |
| Even to odd Log | pass | 0.0304175668757 | 122 | Reference 0.29663083, candidate 0.26621326; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.033308431, candidate 0.036567338; minimum fitted bin 15. Score -0.00325890608471. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.29663083, candidate 0.26621326; minimum fitted bin 16. Score 0.0304175668757. |
| Can | Can all four conditions be affirmed? | No. Follow 28822. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28821

oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28819](#phase-28819)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.118904726182 | 31 | 13/86 versus 1/31. |
| 11 versus 01 | pass | 0.151162790698 | 31 | 13/86 versus 0/31. |
| 11 versus 00 | pass | 0.151162790698 | 86 | 13/86 versus 0/87. |
| Worst across both unit halves | pass | 0.0714285714286 | 14 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 13/86 versus 1/31. Score 0.118904726182. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0714285714286. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28822

oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28820](#phase-28820)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000832845479643 | 113 | Reference 0.030247672, candidate 0.029414827; minimum fitted bin 46. |
| Odd to even Log | pass | 0.00569534276025 | 113 | Reference 0.14903262, candidate 0.14333728; minimum fitted bin 46. |
| Even to odd Brier | fail | -0.000386169493785 | 122 | Reference 0.081757361, candidate 0.082143531; minimum fitted bin 40. |
| Even to odd Log | fail | -0.00336132899851 | 122 | Reference 0.29420192, candidate 0.29756325; minimum fitted bin 40. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030247672, candidate 0.029414827; minimum fitted bin 46. Score 0.000832845479643. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.29420192, candidate 0.29756325; minimum fitted bin 40. Score -0.00336132899851. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
