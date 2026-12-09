# Ion hydration and experience · individual phases

## Phase 28823

oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28824](#phase-28824) / [28825](#phase-28825)

**Conclusion** · Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0103012330264 | 86 | 2/86 versus 5/149. |
| Odd units | fail | -0.0285547785548 | 44 | 1/44 versus 4/78. |
| Even units | pass | 0.00972501676727 | 42 | 1/42 versus 1/71. |
| Equal-unit matched difference | fail | -0.05 | 10 | 10 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Fail. 2/86 versus 5/149. Score -0.0103012330264. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 62 units. Score -0.05. |
| Can | Can all four conditions be affirmed? | No. Follow 28824, 28825. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28824

oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28823](#phase-28823) · Follow [28826](#phase-28826)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000513292155889 | 113 | Reference 0.018574517, candidate 0.019087809; minimum fitted bin 15. |
| Odd to even Log | fail | -0.0020485847929 | 113 | Reference 0.10460851, candidate 0.1066571; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.000231893815518 | 122 | Reference 0.040044816, candidate 0.039812923; minimum fitted bin 16. |
| Even to odd Log | pass | 0.00635017468418 | 122 | Reference 0.19247279, candidate 0.18612261; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.018574517, candidate 0.019087809; minimum fitted bin 15. Score -0.000513292155889. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19247279, candidate 0.18612261; minimum fitted bin 16. Score 0.00635017468418. |
| Can | Can all four conditions be affirmed? | No. Follow 28826. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28825

oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28823](#phase-28823) · Follow [28827](#phase-28827)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000361348660452 | 113 | Reference 0.01872646, candidate 0.019087809; minimum fitted bin 15. |
| Odd to even Log | fail | -0.00349772590318 | 113 | Reference 0.10315937, candidate 0.1066571; minimum fitted bin 15. |
| Even to odd Brier | fail | -0.00027668824552 | 122 | Reference 0.039536234, candidate 0.039812923; minimum fitted bin 16. |
| Even to odd Log | fail | -0.0111286437492 | 122 | Reference 0.17499397, candidate 0.18612261; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.01872646, candidate 0.019087809; minimum fitted bin 15. Score -0.000361348660452. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17499397, candidate 0.18612261; minimum fitted bin 16. Score -0.0111286437492. |
| Can | Can all four conditions be affirmed? | No. Follow 28827. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28826

oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28824](#phase-28824)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0412603150788 | 31 | 2/86 versus 2/31. |
| 11 versus 01 | pass | 0.0232558139535 | 31 | 2/86 versus 0/31. |
| 11 versus 00 | fail | -0.0112269446672 | 86 | 2/86 versus 3/87. |
| Worst across both unit halves | fail | -0.0487012987013 | 14 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 2/86 versus 2/31. Score -0.0412603150788. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0487012987013. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28827

oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28825](#phase-28825)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.28614695745e-05 | 113 | Reference 0.018283062, candidate 0.0182702; minimum fitted bin 46. |
| Odd to even Log | pass | 0.000143394090516 | 113 | Reference 0.10159075, candidate 0.10144736; minimum fitted bin 46. |
| Even to odd Brier | pass | 1.53650017585e-06 | 122 | Reference 0.039710365, candidate 0.039708828; minimum fitted bin 40. |
| Even to odd Log | pass | 2.5273797489e-05 | 122 | Reference 0.17878793, candidate 0.17876266; minimum fitted bin 40. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.018283062, candidate 0.0182702; minimum fitted bin 46. Score 1.28614695745e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.17878793, candidate 0.17876266; minimum fitted bin 40. Score 2.5273797489e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28828

oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28829](#phase-28829) / [28830](#phase-28830)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.123168498168 | 91 | 76/91 versus 138/144. |
| Odd units | fail | -0.173340961098 | 46 | 35/46 versus 71/76. |
| Even units | fail | -0.0741830065359 | 45 | 41/45 versus 67/68. |
| Equal-unit matched difference | fail | -0.1875 | 8 | 8 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 76/91 versus 138/144. Score -0.123168498168. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 62 units. Score -0.1875. |
| Can | Can all four conditions be affirmed? | No. Follow 28829, 28830. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28829

oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28828](#phase-28828) · Follow [28831](#phase-28831)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00254328773037 | 113 | Reference 0.053213029, candidate 0.055756317; minimum fitted bin 15. |
| Odd to even Log | fail | -0.00949693913964 | 113 | Reference 0.22086869, candidate 0.23036563; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00073497162281 | 122 | Reference 0.11447377, candidate 0.1137388; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00618796958431 | 122 | Reference 0.40628981, candidate 0.40010184; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.053213029, candidate 0.055756317; minimum fitted bin 15. Score -0.00254328773037. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40628981, candidate 0.40010184; minimum fitted bin 13. Score 0.00618796958431. |
| Can | Can all four conditions be affirmed? | No. Follow 28831. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28830

oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28828](#phase-28828) · Follow [28832](#phase-28832)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0047211444983 | 113 | Reference 0.051035173, candidate 0.055756317; minimum fitted bin 15. |
| Odd to even Log | fail | -0.00685682754317 | 113 | Reference 0.2235088, candidate 0.23036563; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00450325645475 | 122 | Reference 0.11824206, candidate 0.1137388; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0243476684677 | 122 | Reference 0.42444951, candidate 0.40010184; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051035173, candidate 0.055756317; minimum fitted bin 15. Score -0.0047211444983. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42444951, candidate 0.40010184; minimum fitted bin 13. Score 0.0243476684677. |
| Can | Can all four conditions be affirmed? | No. Follow 28832. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28831

oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28829](#phase-28829)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0494505494505 | 26 | 76/91 versus 23/26. |
| 11 versus 01 | fail | -0.164835164835 | 26 | 76/91 versus 26/26. |
| 11 versus 00 | fail | -0.132226469183 | 91 | 76/91 versus 89/92. |
| Worst across both unit halves | fail | -0.239130434783 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 76/91 versus 23/26. Score -0.0494505494505. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.239130434783. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28832

oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28830](#phase-28830)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000511496666144 | 113 | Reference 0.0507841, candidate 0.050272603; minimum fitted bin 46. |
| Odd to even Log | pass | 0.00213369871358 | 113 | Reference 0.22402596, candidate 0.22189226; minimum fitted bin 46. |
| Even to odd Brier | fail | -0.000340247670483 | 122 | Reference 0.11761816, candidate 0.11795841; minimum fitted bin 43. |
| Even to odd Log | fail | -0.00289801861496 | 122 | Reference 0.41399154, candidate 0.41688956; minimum fitted bin 43. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0507841, candidate 0.050272603; minimum fitted bin 46. Score 0.000511496666144. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.41399154, candidate 0.41688956; minimum fitted bin 43. Score -0.00289801861496. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28833

oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28834](#phase-28834) / [28835](#phase-28835)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.117979242979 | 91 | 12/91 versus 2/144. |
| Odd units | pass | 0.169336384439 | 46 | 9/46 versus 2/76. |
| Even units | pass | 0.0666666666667 | 45 | 3/45 versus 0/68. |
| Equal-unit matched difference | pass | 0.1875 | 8 | 8 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 12/91 versus 2/144. Score 0.117979242979. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 8 eligible of 62 units. Score 0.1875. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28834, 28835. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28834

oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28833](#phase-28833) · Follow [28836](#phase-28836)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000815101387185 | 113 | Reference 0.036213775, candidate 0.037028877; minimum fitted bin 15. |
| Odd to even Log | fail | -0.0045541103559 | 113 | Reference 0.1589907, candidate 0.16354481; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.000906531112038 | 122 | Reference 0.080862046, candidate 0.079955515; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00160532370769 | 122 | Reference 0.27964128, candidate 0.27803596; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.036213775, candidate 0.037028877; minimum fitted bin 15. Score -0.000815101387185. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.27964128, candidate 0.27803596; minimum fitted bin 13. Score 0.00160532370769. |
| Can | Can all four conditions be affirmed? | No. Follow 28836. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28835

oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28833](#phase-28833) · Follow [28837](#phase-28837)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00577398455645 | 113 | Reference 0.031254892, candidate 0.037028877; minimum fitted bin 15. |
| Odd to even Log | fail | -0.0127581876032 | 113 | Reference 0.15078662, candidate 0.16354481; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00278859381256 | 122 | Reference 0.082744108, candidate 0.079955515; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0369297879852 | 122 | Reference 0.31496574, candidate 0.27803596; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.031254892, candidate 0.037028877; minimum fitted bin 15. Score -0.00577398455645. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.31496574, candidate 0.27803596; minimum fitted bin 13. Score 0.0369297879852. |
| Can | Can all four conditions be affirmed? | No. Follow 28837. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28836

oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28834](#phase-28834)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0549450549451 | 26 | 12/91 versus 2/26. |
| 11 versus 01 | pass | 0.131868131868 | 26 | 12/91 versus 0/26. |
| 11 versus 00 | pass | 0.131868131868 | 91 | 12/91 versus 0/92. |
| Worst across both unit halves | pass | 0.0289855072464 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 12/91 versus 2/26. Score 0.0549450549451. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0289855072464. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28837

oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28835](#phase-28835)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000578122888669 | 113 | Reference 0.030579182, candidate 0.03000106; minimum fitted bin 46. |
| Odd to even Log | pass | 0.00350473029992 | 113 | Reference 0.15355137, candidate 0.15004664; minimum fitted bin 46. |
| Even to odd Brier | fail | -0.000309915664314 | 122 | Reference 0.082779761, candidate 0.083089677; minimum fitted bin 43. |
| Even to odd Log | fail | -0.00345219052991 | 122 | Reference 0.30763577, candidate 0.31108796; minimum fitted bin 43. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030579182, candidate 0.03000106; minimum fitted bin 46. Score 0.000578122888669. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.30763577, candidate 0.31108796; minimum fitted bin 43. Score -0.00345219052991. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28838

oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28839](#phase-28839) / [28840](#phase-28840)

**Conclusion** · Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.00518925518926 | 91 | 3/91 versus 4/144. |
| Odd units | pass | 0.00400457665904 | 46 | 2/46 versus 3/76. |
| Even units | pass | 0.00751633986928 | 45 | 1/45 versus 1/68. |
| Equal-unit matched difference | fail | 0 | 8 | 8 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Pass. 3/91 versus 4/144. Score 0.00518925518926. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28839, 28840. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28839

oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28838](#phase-28838) · Follow [28841](#phase-28841)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00108418629696 | 113 | Reference 0.018574517, candidate 0.019658703; minimum fitted bin 15. |
| Odd to even Log | fail | -0.00970503671976 | 113 | Reference 0.10460851, candidate 0.11431355; minimum fitted bin 15. |
| Even to odd Brier | fail | -0.000862194375279 | 122 | Reference 0.040044816, candidate 0.040907011; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0042334621921 | 122 | Reference 0.19247279, candidate 0.19670625; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018574517, candidate 0.019658703; minimum fitted bin 15. Score -0.00108418629696. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19247279, candidate 0.19670625; minimum fitted bin 13. Score -0.0042334621921. |
| Can | Can all four conditions be affirmed? | No. Follow 28841. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28840

oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28838](#phase-28838) · Follow [28842](#phase-28842)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00128677762421 | 113 | Reference 0.018371925, candidate 0.019658703; minimum fitted bin 15. |
| Odd to even Log | fail | -0.011932686676 | 113 | Reference 0.10238086, candidate 0.11431355; minimum fitted bin 15. |
| Even to odd Brier | fail | -0.00137743827532 | 122 | Reference 0.039529572, candidate 0.040907011; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0218433799586 | 122 | Reference 0.17486287, candidate 0.19670625; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018371925, candidate 0.019658703; minimum fitted bin 15. Score -0.00128677762421. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17486287, candidate 0.19670625; minimum fitted bin 13. Score -0.0218433799586. |
| Can | Can all four conditions be affirmed? | No. Follow 28842. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28841

oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28839](#phase-28839)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.00549450549451 | 26 | 3/91 versus 1/26. |
| 11 versus 01 | pass | 0.032967032967 | 26 | 3/91 versus 0/26. |
| 11 versus 00 | pass | 0.000358337314859 | 91 | 3/91 versus 3/92. |
| Worst across both unit halves | fail | -0.0492063492063 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 3/91 versus 1/26. Score -0.00549450549451. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0492063492063. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28842

oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28840](#phase-28840)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.25378690726e-06 | 113 | Reference 0.018228341, candidate 0.018226087; minimum fitted bin 46. |
| Odd to even Log | pass | 2.4245375653e-05 | 113 | Reference 0.10120138, candidate 0.10117713; minimum fitted bin 46. |
| Even to odd Brier | fail | -3.8653164143e-06 | 122 | Reference 0.039591008, candidate 0.039594874; minimum fitted bin 43. |
| Even to odd Log | fail | -7.16058159338e-05 | 122 | Reference 0.17626474, candidate 0.17633634; minimum fitted bin 43. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018228341, candidate 0.018226087; minimum fitted bin 46. Score 2.25378690726e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17626474, candidate 0.17633634; minimum fitted bin 43. Score -7.16058159338e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28843

oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28844](#phase-28844) / [28845](#phase-28845)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0590476190476 | 60 | 52/60 versus 162/175. |
| Odd units | fail | -0.054134223211 | 29 | 24/29 versus 82/93. |
| Even units | fail | -0.0723839496459 | 31 | 28/31 versus 80/82. |
| Equal-unit matched difference | fail | -0.142857142857 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 52/60 versus 162/175. Score -0.0590476190476. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 7 eligible of 62 units. Score -0.142857142857. |
| Can | Can all four conditions be affirmed? | No. Follow 28844, 28845. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28844

oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28843](#phase-28843) · Follow [28846](#phase-28846)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0026988248444 | 113 | Reference 0.053213029, candidate 0.055911854; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00677573612954 | 113 | Reference 0.22086869, candidate 0.22764443; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.000208678773272 | 122 | Reference 0.11447377, candidate 0.11426509; minimum fitted bin 28. |
| Even to odd Log | pass | 0.0109798859234 | 122 | Reference 0.40628981, candidate 0.39530992; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.053213029, candidate 0.055911854; minimum fitted bin 30. Score -0.0026988248444. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.40628981, candidate 0.39530992; minimum fitted bin 28. Score 0.0109798859234. |
| Can | Can all four conditions be affirmed? | No. Follow 28846. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28845

oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28843](#phase-28843) · Follow [28847](#phase-28847)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00456358592477 | 113 | Reference 0.051348268, candidate 0.055911854; minimum fitted bin 30. |
| Odd to even Log | pass | 0.000623885039795 | 113 | Reference 0.22826831, candidate 0.22764443; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00651238937215 | 122 | Reference 0.12077748, candidate 0.11426509; minimum fitted bin 28. |
| Even to odd Log | pass | 0.0458301819224 | 122 | Reference 0.4411401, candidate 0.39530992; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.051348268, candidate 0.055911854; minimum fitted bin 30. Score -0.00456358592477. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4411401, candidate 0.39530992; minimum fitted bin 28. Score 0.0458301819224. |
| Can | Can all four conditions be affirmed? | No. Follow 28847. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28846

oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28844](#phase-28844)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0421052631579 | 57 | 52/60 versus 47/57. |
| 11 versus 01 | fail | -0.115789473684 | 57 | 52/60 versus 56/57. |
| 11 versus 00 | fail | -0.100546448087 | 60 | 52/60 versus 59/61. |
| Worst across both unit halves | fail | -0.136699507389 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 52/60 versus 47/57. Score 0.0421052631579. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.136699507389. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28847

oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28845](#phase-28845)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.35948536194e-05 | 113 | Reference 0.050318652, candidate 0.050295057; minimum fitted bin 31. |
| Odd to even Log | pass | 9.40054138237e-05 | 113 | Reference 0.22612616, candidate 0.22603216; minimum fitted bin 31. |
| Even to odd Brier | fail | -0.000238926800685 | 122 | Reference 0.1199956, candidate 0.12023453; minimum fitted bin 28. |
| Even to odd Log | fail | -0.00206306841402 | 122 | Reference 0.43764924, candidate 0.43971231; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050318652, candidate 0.050295057; minimum fitted bin 31. Score 2.35948536194e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43764924, candidate 0.43971231; minimum fitted bin 28. Score -0.00206306841402. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28848

oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28849](#phase-28849) / [28850](#phase-28850)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0542857142857 | 60 | 6/60 versus 8/175. |
| Odd units | pass | 0.0626622172785 | 29 | 4/29 versus 7/93. |
| Even units | pass | 0.052321007081 | 31 | 2/31 versus 1/82. |
| Equal-unit matched difference | pass | 0.142857142857 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 6/60 versus 8/175. Score 0.0542857142857. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 7 eligible of 62 units. Score 0.142857142857. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28849, 28850. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28849

oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28848](#phase-28848) · Follow [28851](#phase-28851)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00267488583015 | 113 | Reference 0.036213775, candidate 0.038888661; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00925397996733 | 113 | Reference 0.1589907, candidate 0.16824468; minimum fitted bin 30. |
| Even to odd Brier | fail | -0.000148983461114 | 122 | Reference 0.080862046, candidate 0.081011029; minimum fitted bin 28. |
| Even to odd Log | fail | -0.00646487449984 | 122 | Reference 0.27964128, candidate 0.28610615; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.036213775, candidate 0.038888661; minimum fitted bin 30. Score -0.00267488583015. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.27964128, candidate 0.28610615; minimum fitted bin 28. Score -0.00646487449984. |
| Can | Can all four conditions be affirmed? | No. Follow 28851. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28850

oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28848](#phase-28848) · Follow [28852](#phase-28852)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.007721251618 | 113 | Reference 0.03116741, candidate 0.038888661; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00701612220575 | 113 | Reference 0.16122856, candidate 0.16824468; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00455391489827 | 122 | Reference 0.085564944, candidate 0.081011029; minimum fitted bin 28. |
| Even to odd Log | pass | 0.0579107059265 | 122 | Reference 0.34401686, candidate 0.28610615; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.03116741, candidate 0.038888661; minimum fitted bin 30. Score -0.007721251618. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.34401686, candidate 0.28610615; minimum fitted bin 28. Score 0.0579107059265. |
| Can | Can all four conditions be affirmed? | No. Follow 28852. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28851

oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28849](#phase-28849)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.040350877193 | 57 | 6/60 versus 8/57. |
| 11 versus 01 | pass | 0.1 | 57 | 6/60 versus 0/57. |
| 11 versus 00 | pass | 0.1 | 60 | 6/60 versus 0/61. |
| Worst across both unit halves | fail | -0.103448275862 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 6/60 versus 8/57. Score -0.040350877193. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.103448275862. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28852

oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28850](#phase-28850)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.58490905339e-05 | 113 | Reference 0.030332864, candidate 0.030287015; minimum fitted bin 31. |
| Odd to even Log | pass | 0.000236312776595 | 113 | Reference 0.15799199, candidate 0.15775568; minimum fitted bin 31. |
| Even to odd Brier | fail | -0.000168662189115 | 122 | Reference 0.084775939, candidate 0.084944601; minimum fitted bin 28. |
| Even to odd Log | fail | -0.00200291996864 | 122 | Reference 0.33585749, candidate 0.33786041; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030332864, candidate 0.030287015; minimum fitted bin 31. Score 4.58490905339e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33585749, candidate 0.33786041; minimum fitted bin 28. Score -0.00200291996864. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28853

oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28854](#phase-28854) / [28855](#phase-28855)

**Conclusion** · Passed: Pooled rate difference, Even units. Failed: Odd units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0047619047619 | 60 | 2/60 versus 5/175. |
| Odd units | fail | -0.00852799406748 | 29 | 1/29 versus 4/93. |
| Even units | pass | 0.0200629425649 | 31 | 1/31 versus 1/82. |
| Equal-unit matched difference | fail | 0 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Even units. Failed: Odd units, Equal-unit matched difference. Pass. 2/60 versus 5/175. Score 0.0047619047619. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 7 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28854, 28855. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28854

oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28853](#phase-28853) · Follow [28856](#phase-28856)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000369096523976 | 113 | Reference 0.018574517, candidate 0.018943613; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00286833708469 | 113 | Reference 0.10460851, candidate 0.10747685; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00020322510973 | 122 | Reference 0.040044816, candidate 0.039841591; minimum fitted bin 28. |
| Even to odd Log | pass | 0.0111945744941 | 122 | Reference 0.19247279, candidate 0.18127821; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.018574517, candidate 0.018943613; minimum fitted bin 30. Score -0.000369096523976. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19247279, candidate 0.18127821; minimum fitted bin 28. Score 0.0111945744941. |
| Can | Can all four conditions be affirmed? | No. Follow 28856. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28855

oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28853](#phase-28853) · Follow [28857](#phase-28857)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000654566121464 | 113 | Reference 0.018289047, candidate 0.018943613; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00599596358854 | 113 | Reference 0.10148088, candidate 0.10747685; minimum fitted bin 30. |
| Even to odd Brier | fail | -0.000312989042954 | 122 | Reference 0.039528602, candidate 0.039841591; minimum fitted bin 28. |
| Even to odd Log | fail | -0.00643443649736 | 122 | Reference 0.17484378, candidate 0.18127821; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018289047, candidate 0.018943613; minimum fitted bin 30. Score -0.000654566121464. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17484378, candidate 0.18127821; minimum fitted bin 28. Score -0.00643443649736. |
| Can | Can all four conditions be affirmed? | No. Follow 28857. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28856

oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28854](#phase-28854)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.00175438596491 | 57 | 2/60 versus 2/57. |
| 11 versus 01 | pass | 0.0157894736842 | 57 | 2/60 versus 1/57. |
| 11 versus 00 | pass | 0.000546448087432 | 60 | 2/60 versus 2/61. |
| Worst across both unit halves | fail | -0.0210727969349 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 2/60 versus 2/57. Score -0.00175438596491. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0210727969349. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28857

oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28855](#phase-28855)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.12821461886e-06 | 113 | Reference 0.018223188, candidate 0.01822206; minimum fitted bin 31. |
| Odd to even Log | pass | 1.26586482721e-05 | 113 | Reference 0.10116665, candidate 0.10115399; minimum fitted bin 31. |
| Even to odd Brier | fail | -2.84803283574e-06 | 122 | Reference 0.039690926, candidate 0.039693774; minimum fitted bin 28. |
| Even to odd Log | fail | -6.64397334513e-05 | 122 | Reference 0.17867052, candidate 0.17873696; minimum fitted bin 28. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018223188, candidate 0.01822206; minimum fitted bin 31. Score 1.12821461886e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17867052, candidate 0.17873696; minimum fitted bin 28. Score -6.64397334513e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28858

oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28859](#phase-28859) / [28860](#phase-28860)

**Conclusion** · Passed: Odd units. Failed: Pooled rate difference, Even units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.00407239819005 | 65 | 59/65 versus 155/170. |
| Odd units | pass | 0.00283587380362 | 31 | 27/31 versus 79/91. |
| Even units | fail | -0.0208488458675 | 34 | 32/34 versus 76/79. |
| Equal-unit matched difference | fail | 0 | 14 | 14 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd units. Failed: Pooled rate difference, Even units, Equal-unit matched difference. Fail. 59/65 versus 155/170. Score -0.00407239819005. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 14 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28859, 28860. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28859

oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28858](#phase-28858) · Follow [28861](#phase-28861)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00151984137584 | 113 | Reference 0.051302225, candidate 0.052822066; minimum fitted bin 29. |
| Odd to even Log | fail | -0.000261981035245 | 113 | Reference 0.22799605, candidate 0.22825803; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00376087438778 | 122 | Reference 0.11975163, candidate 0.11599075; minimum fitted bin 23. |
| Even to odd Log | pass | 0.023263046062 | 122 | Reference 0.43043677, candidate 0.40717372; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051302225, candidate 0.052822066; minimum fitted bin 29. Score -0.00151984137584. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.43043677, candidate 0.40717372; minimum fitted bin 23. Score 0.023263046062. |
| Can | Can all four conditions be affirmed? | No. Follow 28861. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28860

oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28858](#phase-28858) · Follow [28862](#phase-28862)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00108242828292 | 113 | Reference 0.051739638, candidate 0.052822066; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00176867903838 | 113 | Reference 0.22648935, candidate 0.22825803; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00206888164858 | 122 | Reference 0.11805963, candidate 0.11599075; minimum fitted bin 23. |
| Even to odd Log | pass | 0.0154385455935 | 122 | Reference 0.42261227, candidate 0.40717372; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051739638, candidate 0.052822066; minimum fitted bin 29. Score -0.00108242828292. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42261227, candidate 0.40717372; minimum fitted bin 23. Score 0.0154385455935. |
| Can | Can all four conditions be affirmed? | No. Follow 28862. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28861

oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28859](#phase-28859)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0538461538462 | 52 | 59/65 versus 50/52. |
| 11 versus 01 | pass | 0.0807692307692 | 52 | 59/65 versus 43/52. |
| 11 versus 00 | fail | -0.0317016317016 | 65 | 59/65 versus 62/66. |
| Worst across both unit halves | fail | -0.0600667408231 | 23 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 59/65 versus 50/52. Score -0.0538461538462. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0600667408231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28862

oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28860](#phase-28860)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.26891958649e-07 | 113 | Reference 0.050637952, candidate 0.050637325; minimum fitted bin 32. |
| Odd to even Log | pass | 2.67292147699e-06 | 113 | Reference 0.22769283, candidate 0.22769016; minimum fitted bin 32. |
| Even to odd Brier | fail | -2.70280537921e-05 | 122 | Reference 0.12063452, candidate 0.12066154; minimum fitted bin 33. |
| Even to odd Log | fail | -0.000248702902206 | 122 | Reference 0.43915834, candidate 0.43940704; minimum fitted bin 33. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050637952, candidate 0.050637325; minimum fitted bin 32. Score 6.26891958649e-07. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43915834, candidate 0.43940704; minimum fitted bin 33. Score -0.000248702902206. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28863

oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28864](#phase-28864) / [28865](#phase-28865)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0452488687783 | 65 | 6/65 versus 8/170. |
| Odd units | pass | 0.0521091811414 | 31 | 4/31 versus 7/91. |
| Even units | pass | 0.0461653015637 | 34 | 2/34 versus 1/79. |
| Equal-unit matched difference | pass | 0.0357142857143 | 14 | 14 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 6/65 versus 8/170. Score 0.0452488687783. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 14 eligible of 62 units. Score 0.0357142857143. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28864, 28865. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28864

oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28863](#phase-28863) · Follow [28866](#phase-28866)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00306773145668 | 113 | Reference 0.031747557, candidate 0.034815289; minimum fitted bin 29. |
| Odd to even Log | pass | 0.00388802032507 | 113 | Reference 0.16454794, candidate 0.16065992; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00428823781334 | 122 | Reference 0.0855958, candidate 0.081307563; minimum fitted bin 23. |
| Even to odd Log | pass | 0.0512434706858 | 122 | Reference 0.34447542, candidate 0.29323195; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.031747557, candidate 0.034815289; minimum fitted bin 29. Score -0.00306773145668. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.34447542, candidate 0.29323195; minimum fitted bin 23. Score 0.0512434706858. |
| Can | Can all four conditions be affirmed? | No. Follow 28866. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28865

oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28863](#phase-28863) · Follow [28867](#phase-28867)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00150685736719 | 113 | Reference 0.033308431, candidate 0.034815289; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00700628996841 | 113 | Reference 0.15365363, candidate 0.16065992; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.000450070980203 | 122 | Reference 0.081757633, candidate 0.081307563; minimum fitted bin 23. |
| Even to odd Log | pass | 0.00339887724988 | 122 | Reference 0.29663083, candidate 0.29323195; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.033308431, candidate 0.034815289; minimum fitted bin 29. Score -0.00150685736719. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.29663083, candidate 0.29323195; minimum fitted bin 23. Score 0.00339887724988. |
| Can | Can all four conditions be affirmed? | No. Follow 28867. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28866

oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28864](#phase-28864)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0923076923077 | 52 | 6/65 versus 0/52. |
| 11 versus 01 | fail | -0.0423076923077 | 52 | 6/65 versus 7/52. |
| 11 versus 00 | pass | 0.0771561771562 | 65 | 6/65 versus 1/66. |
| Worst across both unit halves | fail | -0.0852534562212 | 23 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 6/65 versus 0/52. Score 0.0923076923077. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0852534562212. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28867

oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28865](#phase-28865)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.10402709264e-05 | 113 | Reference 0.030403436, candidate 0.030362396; minimum fitted bin 32. |
| Odd to even Log | pass | 0.000212903224199 | 113 | Reference 0.15845963, candidate 0.15824673; minimum fitted bin 32. |
| Even to odd Brier | fail | -0.000119028587047 | 122 | Reference 0.08502971, candidate 0.085148739; minimum fitted bin 33. |
| Even to odd Log | fail | -0.00153783390886 | 122 | Reference 0.33795378, candidate 0.33949161; minimum fitted bin 33. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030403436, candidate 0.030362396; minimum fitted bin 32. Score 4.10402709264e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33795378, candidate 0.33949161; minimum fitted bin 33. Score -0.00153783390886. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28868

oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28869](#phase-28869) / [28870](#phase-28870)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0411764705882 | 65 | 0/65 versus 7/170. |
| Odd units | fail | -0.0549450549451 | 31 | 0/31 versus 5/91. |
| Even units | fail | -0.0253164556962 | 34 | 0/34 versus 2/79. |
| Equal-unit matched difference | fail | -0.0357142857143 | 14 | 14 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/65 versus 7/170. Score -0.0411764705882. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 14 eligible of 62 units. Score -0.0357142857143. |
| Can | Can all four conditions be affirmed? | No. Follow 28869, 28870. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28869

oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28868](#phase-28868) · Follow [28871](#phase-28871)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000864316623337 | 113 | Reference 0.018100269, candidate 0.018964586; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00278510963459 | 113 | Reference 0.09940323, candidate 0.10218834; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.000120396207097 | 122 | Reference 0.039572784, candidate 0.039452387; minimum fitted bin 23. |
| Even to odd Log | pass | 0.00843231801445 | 122 | Reference 0.18074311, candidate 0.17231079; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.018100269, candidate 0.018964586; minimum fitted bin 29. Score -0.000864316623337. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.18074311, candidate 0.17231079; minimum fitted bin 23. Score 0.00843231801445. |
| Can | Can all four conditions be affirmed? | No. Follow 28871. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28870

oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28868](#phase-28868) · Follow [28872](#phase-28872)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000238125248202 | 113 | Reference 0.01872646, candidate 0.018964586; minimum fitted bin 29. |
| Odd to even Log | pass | 0.000971029623921 | 113 | Reference 0.10315937, candidate 0.10218834; minimum fitted bin 29. |
| Even to odd Brier | pass | 8.38468369739e-05 | 122 | Reference 0.039536234, candidate 0.039452387; minimum fitted bin 23. |
| Even to odd Log | pass | 0.00268318120941 | 122 | Reference 0.17499397, candidate 0.17231079; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.01872646, candidate 0.018964586; minimum fitted bin 29. Score -0.000238125248202. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.17499397, candidate 0.17231079; minimum fitted bin 23. Score 0.00268318120941. |
| Can | Can all four conditions be affirmed? | No. Follow 28872. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28871

oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28869](#phase-28869)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0384615384615 | 52 | 0/65 versus 2/52. |
| 11 versus 01 | fail | -0.0384615384615 | 52 | 0/65 versus 2/52. |
| 11 versus 00 | fail | -0.0454545454545 | 65 | 0/65 versus 3/66. |
| Worst across both unit halves | fail | -0.0689655172414 | 23 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/65 versus 2/52. Score -0.0384615384615. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0689655172414. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28872

oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28870](#phase-28870)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.50872359853e-05 | 113 | Reference 0.018007122, candidate 0.017962035; minimum fitted bin 32. |
| Odd to even Log | pass | 0.00072339740307 | 113 | Reference 0.09766157, candidate 0.096938173; minimum fitted bin 32. |
| Even to odd Brier | fail | -6.22543761133e-06 | 122 | Reference 0.039430846, candidate 0.039437072; minimum fitted bin 33. |
| Even to odd Log | fail | -0.000108660109533 | 122 | Reference 0.172646, candidate 0.17275466; minimum fitted bin 33. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018007122, candidate 0.017962035; minimum fitted bin 32. Score 4.50872359853e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.172646, candidate 0.17275466; minimum fitted bin 33. Score -0.000108660109533. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
