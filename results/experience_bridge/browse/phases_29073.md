# Ion hydration and experience · individual phases

## Phase 29073

turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29074](#phase-29074) / [29075](#phase-29075)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0502688172043 | 40 | 1/40 versus 7/93. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | fail | -0.0605239385727 | 27 | 1/27 versus 4/41. |
| Equal-unit matched difference | fail | -0.0833333333333 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/40 versus 7/93. Score -0.0502688172043. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score -0.0833333333333. |
| Can | Can all four conditions be affirmed? | No. Follow 29074, 29075. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29074

turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29073](#phase-29073) · Follow [29076](#phase-29076)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00152279159466 | 68 | Reference 0.072302899, candidate 0.070780108; minimum fitted bin 16. |
| Odd to even Log | pass | 0.0318698233926 | 68 | Reference 0.32286413, candidate 0.29099431; minimum fitted bin 16. |
| Even to odd Brier | fail | -0.0118053375196 | 65 | Reference 0.046521193, candidate 0.058326531; minimum fitted bin 14. |
| Even to odd Log | fail | -0.0471521529025 | 65 | Reference 0.19851971, candidate 0.24567186; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.072302899, candidate 0.070780108; minimum fitted bin 16. Score 0.00152279159466. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19851971, candidate 0.24567186; minimum fitted bin 14. Score -0.0471521529025. |
| Can | Can all four conditions be affirmed? | No. Follow 29076. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29075

turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29073](#phase-29073) · Follow [29077](#phase-29077)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00389476358072 | 68 | Reference 0.066885344, candidate 0.070780108; minimum fitted bin 16. |
| Odd to even Log | fail | -0.0392465474333 | 68 | Reference 0.25174776, candidate 0.29099431; minimum fitted bin 16. |
| Even to odd Brier | fail | -0.00550078492936 | 65 | Reference 0.052825746, candidate 0.058326531; minimum fitted bin 14. |
| Even to odd Log | fail | -0.00847651631316 | 65 | Reference 0.23719535, candidate 0.24567186; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.066885344, candidate 0.070780108; minimum fitted bin 16. Score -0.00389476358072. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.23719535, candidate 0.24567186; minimum fitted bin 14. Score -0.00847651631316. |
| Can | Can all four conditions be affirmed? | No. Follow 29077. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29076

turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29074](#phase-29074)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0903846153846 | 26 | 1/40 versus 3/26. |
| 11 versus 01 | fail | -0.0134615384615 | 26 | 1/40 versus 1/26. |
| 11 versus 00 | fail | -0.0481707317073 | 40 | 1/40 versus 3/41. |
| Worst across both unit halves | fail | -0.162962962963 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/40 versus 3/26. Score -0.0903846153846. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.162962962963. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29077

turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29075](#phase-29075)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -8.02154740943e-06 | 68 | Reference 0.067944239, candidate 0.067952261; minimum fitted bin 16. |
| Odd to even Log | fail | -4.7281527799e-05 | 68 | Reference 0.26061841, candidate 0.26066569; minimum fitted bin 16. |
| Even to odd Brier | pass | 0.000102874070544 | 65 | Reference 0.045501051, candidate 0.045398177; minimum fitted bin 20. |
| Even to odd Log | pass | 0.000879920129781 | 65 | Reference 0.19706543, candidate 0.19618551; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.067944239, candidate 0.067952261; minimum fitted bin 16. Score -8.02154740943e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19706543, candidate 0.19618551; minimum fitted bin 20. Score 0.000879920129781. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29078

turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29079](#phase-29079) / [29080](#phase-29080)

**Conclusion** · Passed: Pooled rate difference, Odd units. Failed: Even units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.00349462365591 | 40 | 1/40 versus 2/93. |
| Odd units | pass | 0.0384615384615 | 13 | 1/13 versus 2/52. |
| Even units | fail | 0 | 27 | 0/27 versus 0/41. |
| Equal-unit matched difference | fail | -0.0104166666667 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units. Failed: Even units, Equal-unit matched difference. Pass. 1/40 versus 2/93. Score 0.00349462365591. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score -0.0104166666667. |
| Can | Can all four conditions be affirmed? | No. Follow 29079, 29080. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29079

turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29078](#phase-29078) · Follow [29081](#phase-29081)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0028866019894 | 68 | Reference 0.0031468523, candidate 0.0060334543; minimum fitted bin 16. |
| Odd to even Log | fail | -0.0206957996078 | 68 | Reference 0.056178327, candidate 0.076874127; minimum fitted bin 16. |
| Even to odd Brier | pass | 0.000641897784755 | 65 | Reference 0.045039246, candidate 0.044397349; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0166265635417 | 65 | Reference 0.20980904, candidate 0.19318247; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0031468523, candidate 0.0060334543; minimum fitted bin 16. Score -0.0028866019894. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19318247; minimum fitted bin 14. Score 0.0166265635417. |
| Can | Can all four conditions be affirmed? | No. Follow 29081. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29080

turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29078](#phase-29078) · Follow [29082](#phase-29082)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00174444891152 | 68 | Reference 0.0042890054, candidate 0.0060334543; minimum fitted bin 16. |
| Odd to even Log | fail | -0.0109634182157 | 68 | Reference 0.065910709, candidate 0.076874127; minimum fitted bin 16. |
| Even to odd Brier | pass | 0.000641897784755 | 65 | Reference 0.045039246, candidate 0.044397349; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0166265635417 | 65 | Reference 0.20980904, candidate 0.19318247; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0042890054, candidate 0.0060334543; minimum fitted bin 16. Score -0.00174444891152. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19318247; minimum fitted bin 14. Score 0.0166265635417. |
| Can | Can all four conditions be affirmed? | No. Follow 29082. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29081

turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29079](#phase-29079)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.025 | 26 | 1/40 versus 0/26. |
| 11 versus 01 | fail | -0.0134615384615 | 26 | 1/40 versus 1/26. |
| 11 versus 00 | pass | 0.000609756097561 | 40 | 1/40 versus 1/41. |
| Worst across both unit halves | fail | 0 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 1/40 versus 0/26. Score 0.025. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score 0. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29082

turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29080](#phase-29080)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.43870757407e-05 | 68 | Reference 0.0036840379, candidate 0.0036196508; minimum fitted bin 16. |
| Odd to even Log | pass | 0.000495315518385 | 68 | Reference 0.06187265, candidate 0.061377335; minimum fitted bin 16. |
| Even to odd Brier | fail | -3.37867635791e-05 | 65 | Reference 0.045240638, candidate 0.045274425; minimum fitted bin 20. |
| Even to odd Log | fail | -0.00121907091606 | 65 | Reference 0.21928463, candidate 0.2205037; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0036840379, candidate 0.0036196508; minimum fitted bin 16. Score 6.43870757407e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.21928463, candidate 0.2205037; minimum fitted bin 20. Score -0.00121907091606. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29083

turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29084](#phase-29084) / [29085](#phase-29085)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0807419530824 | 39 | 38/39 versus 84/94. |
| Odd units | pass | 0.115384615385 | 13 | 13/13 versus 46/52. |
| Even units | pass | 0.0567765567766 | 26 | 25/26 versus 38/42. |
| Equal-unit matched difference | pass | 0.0583333333333 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 38/39 versus 84/94. Score 0.0807419530824. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 18 units. Score 0.0583333333333. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29084, 29085. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29084

turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29083](#phase-29083) · Follow [29086](#phase-29086)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000148299911533 | 68 | Reference 0.067154858, candidate 0.067303158; minimum fitted bin 12. |
| Odd to even Log | pass | 0.00131305093384 | 68 | Reference 0.25450512, candidate 0.25319207; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00116099773243 | 65 | Reference 0.082263736, candidate 0.081102739; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0022758599767 | 65 | Reference 0.29808427, candidate 0.29580841; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.067154858, candidate 0.067303158; minimum fitted bin 12. Score -0.000148299911533. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.29808427, candidate 0.29580841; minimum fitted bin 14. Score 0.0022758599767. |
| Can | Can all four conditions be affirmed? | No. Follow 29086. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 29085

turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29083](#phase-29083) · Follow [29087](#phase-29087)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00185483984418 | 68 | Reference 0.069157998, candidate 0.067303158; minimum fitted bin 12. |
| Odd to even Log | pass | 0.0142486502847 | 68 | Reference 0.26744072, candidate 0.25319207; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.000985173556602 | 65 | Reference 0.082087912, candidate 0.081102739; minimum fitted bin 14. |
| Even to odd Log | pass | 0.00071847348778 | 65 | Reference 0.29652688, candidate 0.29580841; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.069157998, candidate 0.067303158; minimum fitted bin 12. Score 0.00185483984418. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.29652688, candidate 0.29580841; minimum fitted bin 14. Score 0.00071847348778. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29087. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29086

turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29084](#phase-29084)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.011396011396 | 27 | 38/39 versus 26/27. |
| 11 versus 01 | pass | 0.048433048433 | 27 | 38/39 versus 25/27. |
| 11 versus 00 | pass | 0.149358974359 | 39 | 38/39 versus 33/40. |
| Worst across both unit halves | fail | 0 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 38/39 versus 26/27. Score 0.011396011396. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score 0. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29087

turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29085](#phase-29085)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00015905306691 | 68 | Reference 0.066995381, candidate 0.066836327; minimum fitted bin 20. |
| Odd to even Log | pass | 0.00141835778887 | 68 | Reference 0.25473337, candidate 0.25331501; minimum fitted bin 20. |
| Even to odd Brier | fail | -2.76850227866e-06 | 65 | Reference 0.083551065, candidate 0.083553833; minimum fitted bin 20. |
| Even to odd Log | fail | -1.66219290682e-05 | 65 | Reference 0.30623253, candidate 0.30624915; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.066995381, candidate 0.066836327; minimum fitted bin 20. Score 0.00015905306691. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.30623253, candidate 0.30624915; minimum fitted bin 20. Score -1.66219290682e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29088

turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29089](#phase-29089) / [29090](#phase-29090)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0488270594654 | 39 | 1/39 versus 7/94. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | fail | -0.0567765567766 | 26 | 1/26 versus 4/42. |
| Equal-unit matched difference | fail | -0.0583333333333 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/39 versus 7/94. Score -0.0488270594654. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score -0.0583333333333. |
| Can | Can all four conditions be affirmed? | No. Follow 29089, 29090. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29089

turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29088](#phase-29088) · Follow [29091](#phase-29091)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00116612941174 | 68 | Reference 0.067443723, candidate 0.068609852; minimum fitted bin 12. |
| Odd to even Log | fail | -0.00247111839625 | 68 | Reference 0.26650951, candidate 0.26898063; minimum fitted bin 12. |
| Even to odd Brier | fail | -0.000890284318856 | 65 | Reference 0.045340659, candidate 0.046230944; minimum fitted bin 14. |
| Even to odd Log | pass | 0.00219121263587 | 65 | Reference 0.19667391, candidate 0.19448269; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.067443723, candidate 0.068609852; minimum fitted bin 12. Score -0.00116612941174. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19667391, candidate 0.19448269; minimum fitted bin 14. Score 0.00219121263587. |
| Can | Can all four conditions be affirmed? | No. Follow 29091. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29090

turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29088](#phase-29088) · Follow [29092](#phase-29092)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000806077250483 | 68 | Reference 0.069415929, candidate 0.068609852; minimum fitted bin 12. |
| Odd to even Log | pass | 0.0215870886521 | 68 | Reference 0.29056772, candidate 0.26898063; minimum fitted bin 12. |
| Even to odd Brier | fail | -0.00106610849468 | 65 | Reference 0.045164835, candidate 0.046230944; minimum fitted bin 14. |
| Even to odd Log | fail | -0.00462317650518 | 65 | Reference 0.18985952, candidate 0.19448269; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.069415929, candidate 0.068609852; minimum fitted bin 12. Score 0.000806077250483. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.18985952, candidate 0.19448269; minimum fitted bin 14. Score -0.00462317650518. |
| Can | Can all four conditions be affirmed? | No. Follow 29092. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29091

turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29089](#phase-29089)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.011396011396 | 27 | 1/39 versus 1/27. |
| 11 versus 01 | fail | -0.011396011396 | 27 | 1/39 versus 1/27. |
| 11 versus 00 | fail | -0.099358974359 | 39 | 1/39 versus 5/40. |
| Worst across both unit halves | fail | -0.115384615385 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/39 versus 1/27. Score -0.011396011396. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.115384615385. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29092

turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29090](#phase-29090)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.54879303579e-05 | 68 | Reference 0.067705403, candidate 0.067720891; minimum fitted bin 20. |
| Odd to even Log | fail | -8.25201846301e-05 | 68 | Reference 0.25838211, candidate 0.25846463; minimum fitted bin 20. |
| Even to odd Brier | pass | 6.20694023222e-06 | 65 | Reference 0.045314767, candidate 0.04530856; minimum fitted bin 20. |
| Even to odd Log | pass | 4.06368906403e-05 | 65 | Reference 0.1970155, candidate 0.19697486; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.067705403, candidate 0.067720891; minimum fitted bin 20. Score -1.54879303579e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.1970155, candidate 0.19697486; minimum fitted bin 20. Score 4.06368906403e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29093

turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29094](#phase-29094) / [29095](#phase-29095)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.031914893617 | 39 | 0/39 versus 3/94. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | fail | 0 | 26 | 0/26 versus 0/42. |
| Equal-unit matched difference | fail | 0 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 3/94. Score -0.031914893617. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 29094, 29095. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29094

turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29093](#phase-29093) · Follow [29096](#phase-29096)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0030506597195 | 68 | Reference 0.0032451011, candidate 0.0062957608; minimum fitted bin 12. |
| Odd to even Log | fail | -0.0130749268833 | 68 | Reference 0.057056356, candidate 0.070131282; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00060840746555 | 65 | Reference 0.045039246, candidate 0.044430839; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0160232404589 | 65 | Reference 0.20980904, candidate 0.1937858; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0032451011, candidate 0.0062957608; minimum fitted bin 12. Score -0.0030506597195. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.1937858; minimum fitted bin 14. Score 0.0160232404589. |
| Can | Can all four conditions be affirmed? | No. Follow 29096. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29095

turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29093](#phase-29093) · Follow [29097](#phase-29097)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00324715728962 | 68 | Reference 0.0030486036, candidate 0.0062957608; minimum fitted bin 12. |
| Odd to even Log | fail | -0.0148309835391 | 68 | Reference 0.055300299, candidate 0.070131282; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00060840746555 | 65 | Reference 0.045039246, candidate 0.044430839; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0160232404589 | 65 | Reference 0.20980904, candidate 0.1937858; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0030486036, candidate 0.0062957608; minimum fitted bin 12. Score -0.00324715728962. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.1937858; minimum fitted bin 14. Score 0.0160232404589. |
| Can | Can all four conditions be affirmed? | No. Follow 29097. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29096

turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29094](#phase-29094)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 27 | 0/39 versus 0/27. |
| 11 versus 01 | fail | -0.037037037037 | 27 | 0/39 versus 1/27. |
| 11 versus 00 | fail | -0.05 | 39 | 0/39 versus 2/40. |
| Worst across both unit halves | fail | -0.0769230769231 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 0/27. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29097

turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29095](#phase-29095)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 8.21872824563e-05 | 68 | Reference 0.0029011217, candidate 0.0028189344; minimum fitted bin 20. |
| Odd to even Log | pass | 0.000952108256531 | 68 | Reference 0.053767686, candidate 0.052815578; minimum fitted bin 20. |
| Even to odd Brier | pass | 1.0892775205e-06 | 65 | Reference 0.045452491, candidate 0.045451402; minimum fitted bin 20. |
| Even to odd Log | fail | -8.00933163715e-05 | 65 | Reference 0.22836456, candidate 0.22844465; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Pass. Reference 0.0029011217, candidate 0.0028189344; minimum fitted bin 20. Score 8.21872824563e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22836456, candidate 0.22844465; minimum fitted bin 20. Score -8.00933163715e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29098

turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29099](#phase-29099) / [29100](#phase-29100)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.11 | 33 | 33/33 versus 89/100. |
| Odd units | pass | 0.11320754717 | 12 | 12/12 versus 47/53. |
| Even units | pass | 0.106382978723 | 21 | 21/21 versus 42/47. |
| Equal-unit matched difference | pass | 0.174285714286 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 33/33 versus 89/100. Score 0.11. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 18 units. Score 0.174285714286. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29099, 29100. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29099

turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29098](#phase-29098) · Follow [29101](#phase-29101)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0017871769789 | 68 | Reference 0.067154858, candidate 0.068942035; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0153034911436 | 68 | Reference 0.25450512, candidate 0.26980861; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00334801561291 | 65 | Reference 0.082263736, candidate 0.085611752; minimum fitted bin 16. |
| Even to odd Log | fail | -0.0153776057203 | 65 | Reference 0.29808427, candidate 0.31346188; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.067154858, candidate 0.068942035; minimum fitted bin 13. Score -0.0017871769789. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.29808427, candidate 0.31346188; minimum fitted bin 16. Score -0.0153776057203. |
| Can | Can all four conditions be affirmed? | No. Follow 29101. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29100

turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29098](#phase-29098) · Follow [29102](#phase-29102)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00197637178614 | 68 | Reference 0.070918407, candidate 0.068942035; minimum fitted bin 13. |
| Odd to even Log | pass | 0.00692885465911 | 68 | Reference 0.27673746, candidate 0.26980861; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.00175088548599 | 65 | Reference 0.087362637, candidate 0.085611752; minimum fitted bin 16. |
| Even to odd Log | pass | 0.0197551937565 | 65 | Reference 0.33321707, candidate 0.31346188; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.070918407, candidate 0.068942035; minimum fitted bin 13. Score 0.00197637178614. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.33321707, candidate 0.31346188; minimum fitted bin 16. Score 0.0197551937565. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29102. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29101

turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29099](#phase-29099)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0606060606061 | 33 | 33/33 versus 31/33. |
| 11 versus 01 | pass | 0.151515151515 | 33 | 33/33 versus 28/33. |
| 11 versus 00 | pass | 0.117647058824 | 33 | 33/33 versus 30/34. |
| Worst across both unit halves | fail | 0 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 33/33 versus 31/33. Score 0.0606060606061. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score 0. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29102

turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29100](#phase-29100)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.14593447775e-05 | 68 | Reference 0.06773162, candidate 0.067710161; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000138463977988 | 68 | Reference 0.26054695, candidate 0.26040849; minimum fitted bin 19. |
| Even to odd Brier | pass | 3.31381490594e-05 | 65 | Reference 0.083034117, candidate 0.083000979; minimum fitted bin 16. |
| Even to odd Log | pass | 0.000367088116512 | 65 | Reference 0.30229145, candidate 0.30192436; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.06773162, candidate 0.067710161; minimum fitted bin 19. Score 2.14593447775e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.30229145, candidate 0.30192436; minimum fitted bin 16. Score 0.000367088116512. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29103

turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29104](#phase-29104) / [29105](#phase-29105)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.08 | 33 | 0/33 versus 8/100. |
| Odd units | fail | -0.0566037735849 | 12 | 0/12 versus 3/53. |
| Even units | fail | -0.106382978723 | 21 | 0/21 versus 5/47. |
| Equal-unit matched difference | fail | -0.134285714286 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/33 versus 8/100. Score -0.08. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score -0.134285714286. |
| Can | Can all four conditions be affirmed? | No. Follow 29104, 29105. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29104

turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29103](#phase-29103) · Follow [29106](#phase-29106)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000563512379367 | 68 | Reference 0.067443723, candidate 0.06688021; minimum fitted bin 13. |
| Odd to even Log | pass | 0.0153448839706 | 68 | Reference 0.26650951, candidate 0.25116463; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00140469577485 | 65 | Reference 0.045340659, candidate 0.046745355; minimum fitted bin 16. |
| Even to odd Log | fail | -0.00340016592869 | 65 | Reference 0.19667391, candidate 0.20007407; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.067443723, candidate 0.06688021; minimum fitted bin 13. Score 0.000563512379367. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19667391, candidate 0.20007407; minimum fitted bin 16. Score -0.00340016592869. |
| Can | Can all four conditions be affirmed? | No. Follow 29106. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29105

turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29103](#phase-29103) · Follow [29107](#phase-29107)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00160747216018 | 68 | Reference 0.068487683, candidate 0.06688021; minimum fitted bin 13. |
| Odd to even Log | pass | 0.0151684051475 | 68 | Reference 0.26633303, candidate 0.25116463; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00158051995068 | 65 | Reference 0.045164835, candidate 0.046745355; minimum fitted bin 16. |
| Even to odd Log | fail | -0.0102145550697 | 65 | Reference 0.18985952, candidate 0.20007407; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.068487683, candidate 0.06688021; minimum fitted bin 13. Score 0.00160747216018. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.18985952, candidate 0.20007407; minimum fitted bin 16. Score -0.0102145550697. |
| Can | Can all four conditions be affirmed? | No. Follow 29107. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29106

turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29104](#phase-29104)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0606060606061 | 33 | 0/33 versus 2/33. |
| 11 versus 01 | fail | -0.0606060606061 | 33 | 0/33 versus 2/33. |
| 11 versus 00 | fail | -0.117647058824 | 33 | 0/33 versus 4/34. |
| Worst across both unit halves | fail | -0.125 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/33 versus 2/33. Score -0.0606060606061. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.125. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29107

turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29105](#phase-29105)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 7.71121481793e-06 | 68 | Reference 0.067246634, candidate 0.067238923; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000253603190845 | 68 | Reference 0.25347009, candidate 0.25321648; minimum fitted bin 19. |
| Even to odd Brier | pass | 6.60316014513e-05 | 65 | Reference 0.045348751, candidate 0.045282719; minimum fitted bin 16. |
| Even to odd Log | pass | 0.000564813388312 | 65 | Reference 0.19648146, candidate 0.19591664; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.067246634, candidate 0.067238923; minimum fitted bin 19. Score 7.71121481793e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19648146, candidate 0.19591664; minimum fitted bin 16. Score 0.000564813388312. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29108

turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29109](#phase-29109) / [29110](#phase-29110)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.03 | 33 | 0/33 versus 3/100. |
| Odd units | fail | -0.0566037735849 | 12 | 0/12 versus 3/53. |
| Even units | fail | 0 | 21 | 0/21 versus 0/47. |
| Equal-unit matched difference | fail | -0.04 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/33 versus 3/100. Score -0.03. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score -0.04. |
| Can | Can all four conditions be affirmed? | No. Follow 29109, 29110. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29109

turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29108](#phase-29108) · Follow [29111](#phase-29111)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00727356467647 | 68 | Reference 0.0032451011, candidate 0.010518666; minimum fitted bin 13. |
| Odd to even Log | fail | -0.03403740232 | 68 | Reference 0.057056356, candidate 0.091093758; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000523819309501 | 65 | Reference 0.045039246, candidate 0.044515427; minimum fitted bin 16. |
| Even to odd Log | pass | 0.0146702023909 | 65 | Reference 0.20980904, candidate 0.19513884; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0032451011, candidate 0.010518666; minimum fitted bin 13. Score -0.00727356467647. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19513884; minimum fitted bin 16. Score 0.0146702023909. |
| Can | Can all four conditions be affirmed? | No. Follow 29111. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29110

turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29108](#phase-29108) · Follow [29112](#phase-29112)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00332591260574 | 68 | Reference 0.0071927532, candidate 0.010518666; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0147493319516 | 68 | Reference 0.076344426, candidate 0.091093758; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000523819309501 | 65 | Reference 0.045039246, candidate 0.044515427; minimum fitted bin 16. |
| Even to odd Log | pass | 0.0146702023909 | 65 | Reference 0.20980904, candidate 0.19513884; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0071927532, candidate 0.010518666; minimum fitted bin 13. Score -0.00332591260574. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19513884; minimum fitted bin 16. Score 0.0146702023909. |
| Can | Can all four conditions be affirmed? | No. Follow 29112. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29111

turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29109](#phase-29109)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 33 | 0/33 versus 0/33. |
| 11 versus 01 | fail | -0.0909090909091 | 33 | 0/33 versus 3/33. |
| 11 versus 00 | fail | 0 | 33 | 0/33 versus 0/34. |
| Worst across both unit halves | fail | -0.1875 | 10 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/33 versus 0/33. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.1875. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29112

turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29110](#phase-29110)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.15902537018e-05 | 68 | Reference 0.0033090979, candidate 0.0032875076; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000180752527825 | 68 | Reference 0.059001973, candidate 0.05882122; minimum fitted bin 19. |
| Even to odd Brier | pass | 6.05753571995e-06 | 65 | Reference 0.045490428, candidate 0.045484371; minimum fitted bin 16. |
| Even to odd Log | pass | 8.97016708718e-05 | 65 | Reference 0.23031369, candidate 0.23022399; minimum fitted bin 16. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.0033090979, candidate 0.0032875076; minimum fitted bin 19. Score 2.15902537018e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.23031369, candidate 0.23022399; minimum fitted bin 16. Score 8.97016708718e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29113

turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29114](#phase-29114) / [29115](#phase-29115)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.115789473684 | 38 | 38/38 versus 84/95. |
| Odd units | pass | 0.115384615385 | 13 | 13/13 versus 46/52. |
| Even units | pass | 0.116279069767 | 25 | 25/25 versus 38/43. |
| Equal-unit matched difference | pass | 0.143939393939 | 11 | 11 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 38/38 versus 84/95. Score 0.115789473684. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 11 eligible of 18 units. Score 0.143939393939. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29114, 29115. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29114

turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29113](#phase-29113) · Follow [29116](#phase-29116)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00248760298263 | 68 | Reference 0.067154858, candidate 0.069642461; minimum fitted bin 13. |
| Odd to even Log | fail | -0.020579825453 | 68 | Reference 0.25450512, candidate 0.27508494; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.0108290475758 | 65 | Reference 0.082263736, candidate 0.093092784; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0629601388508 | 65 | Reference 0.29808427, candidate 0.36104441; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.067154858, candidate 0.069642461; minimum fitted bin 13. Score -0.00248760298263. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.29808427, candidate 0.36104441; minimum fitted bin 13. Score -0.0629601388508. |
| Can | Can all four conditions be affirmed? | No. Follow 29116. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29115

turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29113](#phase-29113) · Follow [29117](#phase-29117)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000343634711575 | 68 | Reference 0.069298826, candidate 0.069642461; minimum fitted bin 13. |
| Odd to even Log | fail | -0.00560128872094 | 68 | Reference 0.26948366, candidate 0.27508494; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000172522282912 | 65 | Reference 0.093265306, candidate 0.093092784; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0322717852067 | 65 | Reference 0.39331619, candidate 0.36104441; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.069298826, candidate 0.069642461; minimum fitted bin 13. Score -0.000343634711575. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.39331619, candidate 0.36104441; minimum fitted bin 13. Score 0.0322717852067. |
| Can | Can all four conditions be affirmed? | No. Follow 29117. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29116

turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29114](#phase-29114)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0714285714286 | 28 | 38/38 versus 26/28. |
| 11 versus 01 | pass | 0.142857142857 | 28 | 38/38 versus 24/28. |
| 11 versus 00 | pass | 0.128205128205 | 38 | 38/38 versus 34/39. |
| Worst across both unit halves | fail | 0 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 38/38 versus 26/28. Score 0.0714285714286. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score 0. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29117

turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29115](#phase-29115)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.25521431868e-05 | 68 | Reference 0.067551335, candidate 0.067528782; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000147241519725 | 68 | Reference 0.25952011, candidate 0.25937287; minimum fitted bin 19. |
| Even to odd Brier | pass | 3.93192595686e-05 | 65 | Reference 0.082971736, candidate 0.082932417; minimum fitted bin 21. |
| Even to odd Log | pass | 0.000472660715193 | 65 | Reference 0.30187337, candidate 0.30140071; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.067551335, candidate 0.067528782; minimum fitted bin 19. Score 2.25521431868e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.30187337, candidate 0.30140071; minimum fitted bin 21. Score 0.000472660715193. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29118

turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29119](#phase-29119) / [29120](#phase-29120)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0842105263158 | 38 | 0/38 versus 8/95. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | fail | -0.116279069767 | 25 | 0/25 versus 5/43. |
| Equal-unit matched difference | fail | -0.0984848484848 | 11 | 11 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 8/95. Score -0.0842105263158. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 11 eligible of 18 units. Score -0.0984848484848. |
| Can | Can all four conditions be affirmed? | No. Follow 29119, 29120. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29119

turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29118](#phase-29118) · Follow [29121](#phase-29121)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00113409477899 | 68 | Reference 0.067443723, candidate 0.066309628; minimum fitted bin 13. |
| Odd to even Log | pass | 0.0185364207237 | 68 | Reference 0.26650951, candidate 0.24797309; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00869118543794 | 65 | Reference 0.045340659, candidate 0.054031845; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0373446347956 | 65 | Reference 0.19667391, candidate 0.23401854; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.067443723, candidate 0.066309628; minimum fitted bin 13. Score 0.00113409477899. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19667391, candidate 0.23401854; minimum fitted bin 13. Score -0.0373446347956. |
| Can | Can all four conditions be affirmed? | No. Follow 29121. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29120

turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29118](#phase-29118) · Follow [29122](#phase-29122)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log, Even to odd Log. Failed: Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000575716228206 | 68 | Reference 0.066885344, candidate 0.066309628; minimum fitted bin 13. |
| Odd to even Log | pass | 0.00377467301264 | 68 | Reference 0.25174776, candidate 0.24797309; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00120609909571 | 65 | Reference 0.052825746, candidate 0.054031845; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00317680544202 | 65 | Reference 0.23719535, candidate 0.23401854; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log, Even to odd Log. Failed: Even to odd Brier. Pass. Reference 0.066885344, candidate 0.066309628; minimum fitted bin 13. Score 0.000575716228206. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.23719535, candidate 0.23401854; minimum fitted bin 13. Score 0.00317680544202. |
| Can | Can all four conditions be affirmed? | No. Follow 29122. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29121

turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29119](#phase-29119)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0714285714286 | 28 | 0/38 versus 2/28. |
| 11 versus 01 | fail | -0.0714285714286 | 28 | 0/38 versus 2/28. |
| 11 versus 00 | fail | -0.102564102564 | 38 | 0/38 versus 4/39. |
| Worst across both unit halves | fail | -0.153846153846 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 2/28. Score -0.0714285714286. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.153846153846. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29122

turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29120](#phase-29120)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 9.5766049639e-06 | 68 | Reference 0.067134497, candidate 0.06712492; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000291063832529 | 68 | Reference 0.25231971, candidate 0.25202864; minimum fitted bin 19. |
| Even to odd Brier | pass | 0.000104361223339 | 65 | Reference 0.045785281, candidate 0.04568092; minimum fitted bin 21. |
| Even to odd Log | pass | 0.00084464827479 | 65 | Reference 0.19898087, candidate 0.19813622; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.067134497, candidate 0.06712492; minimum fitted bin 19. Score 9.5766049639e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19898087, candidate 0.19813622; minimum fitted bin 21. Score 0.00084464827479. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
