# Ion hydration and experience · individual phases

## Phase 28923

oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28924](#phase-28924) / [28925](#phase-28925)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0523836442435 | 61 | 6/61 versus 8/174. |
| Odd units | pass | 0.0683890577508 | 28 | 4/28 versus 7/94. |
| Even units | pass | 0.0481060606061 | 33 | 2/33 versus 1/80. |
| Equal-unit matched difference | pass | 0.142857142857 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 6/61 versus 8/174. Score 0.0523836442435. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 7 eligible of 62 units. Score 0.142857142857. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28924, 28925. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28924

oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28923](#phase-28923) · Follow [28926](#phase-28926)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.001109207301 | 113 | Reference 0.033308431, candidate 0.034417639; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00469373978244 | 113 | Reference 0.15365363, candidate 0.15834737; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.000405860524789 | 122 | Reference 0.081757633, candidate 0.081351773; minimum fitted bin 24. |
| Even to odd Log | pass | 0.00310051794133 | 122 | Reference 0.29663083, candidate 0.29353031; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.033308431, candidate 0.034417639; minimum fitted bin 30. Score -0.001109207301. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.29663083, candidate 0.29353031; minimum fitted bin 24. Score 0.00310051794133. |
| Can | Can all four conditions be affirmed? | No. Follow 28926. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28925

oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28923](#phase-28923) · Follow [28927](#phase-28927)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00325022928216 | 113 | Reference 0.03116741, candidate 0.034417639; minimum fitted bin 30. |
| Odd to even Log | pass | 0.00288119243194 | 113 | Reference 0.16122856, candidate 0.15834737; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00421317107407 | 122 | Reference 0.085564944, candidate 0.081351773; minimum fitted bin 24. |
| Even to odd Log | pass | 0.0504865492353 | 122 | Reference 0.34401686, candidate 0.29353031; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.03116741, candidate 0.034417639; minimum fitted bin 30. Score -0.00325022928216. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.34401686, candidate 0.29353031; minimum fitted bin 24. Score 0.0504865492353. |
| Can | Can all four conditions be affirmed? | No. Follow 28927. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28926

oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28924](#phase-28924)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0266393442623 | 56 | 6/61 versus 7/56. |
| 11 versus 01 | pass | 0.0983606557377 | 56 | 6/61 versus 0/56. |
| 11 versus 00 | pass | 0.0822316234796 | 61 | 6/61 versus 1/62. |
| Worst across both unit halves | fail | -0.0506912442396 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 6/61 versus 7/56. Score -0.0266393442623. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0506912442396. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28927

oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28925](#phase-28925)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.98561411694e-05 | 113 | Reference 0.030439861, candidate 0.030390005; minimum fitted bin 31. |
| Odd to even Log | pass | 0.000255368122744 | 113 | Reference 0.15857468, candidate 0.15831931; minimum fitted bin 31. |
| Even to odd Brier | fail | -0.000132507523072 | 122 | Reference 0.084938368, candidate 0.085070875; minimum fitted bin 32. |
| Even to odd Log | fail | -0.00166952854467 | 122 | Reference 0.33694837, candidate 0.3386179; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030439861, candidate 0.030390005; minimum fitted bin 31. Score 4.98561411694e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33694837, candidate 0.3386179; minimum fitted bin 32. Score -0.00166952854467. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28928

oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28929](#phase-28929) / [28930](#phase-28930)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0402298850575 | 61 | 0/61 versus 7/174. |
| Odd units | fail | -0.0531914893617 | 28 | 0/28 versus 5/94. |
| Even units | fail | -0.025 | 33 | 0/33 versus 2/80. |
| Equal-unit matched difference | fail | 0 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/61 versus 7/174. Score -0.0402298850575. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 7 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28929, 28930. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28929

oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28928](#phase-28928) · Follow [28931](#phase-28931)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier. Failed: Odd to even Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000192510322373 | 113 | Reference 0.01872646, candidate 0.018918971; minimum fitted bin 30. |
| Odd to even Log | pass | 0.00115914377229 | 113 | Reference 0.10315937, candidate 0.10200023; minimum fitted bin 30. |
| Even to odd Brier | pass | 7.46404084344e-05 | 122 | Reference 0.039536234, candidate 0.039461594; minimum fitted bin 24. |
| Even to odd Log | fail | -3.777672521e-05 | 122 | Reference 0.17499397, candidate 0.17503175; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier. Failed: Odd to even Brier, Even to odd Log. Fail. Reference 0.01872646, candidate 0.018918971; minimum fitted bin 30. Score -0.000192510322373. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.17499397, candidate 0.17503175; minimum fitted bin 24. Score -3.777672521e-05. |
| Can | Can all four conditions be affirmed? | No. Follow 28931. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28930

oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28928](#phase-28928) · Follow [28932](#phase-28932)

**Conclusion** · Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000629923415298 | 113 | Reference 0.018289047, candidate 0.018918971; minimum fitted bin 30. |
| Odd to even Log | fail | -0.000519341621277 | 113 | Reference 0.10148088, candidate 0.10200023; minimum fitted bin 30. |
| Even to odd Brier | pass | 6.70083167887e-05 | 122 | Reference 0.039528602, candidate 0.039461594; minimum fitted bin 24. |
| Even to odd Log | fail | -0.00018796928331 | 122 | Reference 0.17484378, candidate 0.17503175; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Fail. Reference 0.018289047, candidate 0.018918971; minimum fitted bin 30. Score -0.000629923415298. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17484378, candidate 0.17503175; minimum fitted bin 24. Score -0.00018796928331. |
| Can | Can all four conditions be affirmed? | No. Follow 28932. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28931

oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28929](#phase-28929)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0357142857143 | 56 | 0/61 versus 2/56. |
| 11 versus 01 | fail | -0.0535714285714 | 56 | 0/61 versus 3/56. |
| 11 versus 00 | fail | -0.0322580645161 | 61 | 0/61 versus 2/62. |
| Worst across both unit halves | fail | -0.0689655172414 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/61 versus 2/56. Score -0.0357142857143. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0689655172414. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28932

oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28930](#phase-28930)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.3022347769e-05 | 113 | Reference 0.01799982, candidate 0.017956797; minimum fitted bin 31. |
| Odd to even Log | pass | 0.000688480228924 | 113 | Reference 0.097620177, candidate 0.096931697; minimum fitted bin 31. |
| Even to odd Brier | fail | -5.78539187399e-06 | 122 | Reference 0.039449116, candidate 0.039454901; minimum fitted bin 32. |
| Even to odd Log | fail | -0.000104131698785 | 122 | Reference 0.17304666, candidate 0.1731508; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.01799982, candidate 0.017956797; minimum fitted bin 31. Score 4.3022347769e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17304666, candidate 0.1731508; minimum fitted bin 32. Score -0.000104131698785. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28933

oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28934](#phase-28934) / [28935](#phase-28935)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0253393665158 | 65 | 58/65 versus 156/170. |
| Odd units | fail | -0.0279196458972 | 33 | 28/33 versus 78/89. |
| Even units | fail | -0.025462962963 | 32 | 30/32 versus 78/81. |
| Equal-unit matched difference | fail | -0.2 | 5 | 5 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 58/65 versus 156/170. Score -0.0253393665158. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 5 eligible of 62 units. Score -0.2. |
| Can | Can all four conditions be affirmed? | No. Follow 28934, 28935. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28934

oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28933](#phase-28933) · Follow [28936](#phase-28936)

**Conclusion** · Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00190796533411 | 113 | Reference 0.051035173, candidate 0.052943138; minimum fitted bin 26. |
| Odd to even Log | fail | -0.00530781150828 | 113 | Reference 0.2235088, candidate 0.22881661; minimum fitted bin 26. |
| Even to odd Brier | pass | 0.000431943535794 | 122 | Reference 0.11824206, candidate 0.11781011; minimum fitted bin 24. |
| Even to odd Log | fail | -0.00891478739536 | 122 | Reference 0.42444951, candidate 0.43336429; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier. Failed: Odd to even Brier, Odd to even Log, Even to odd Log. Fail. Reference 0.051035173, candidate 0.052943138; minimum fitted bin 26. Score -0.00190796533411. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.42444951, candidate 0.43336429; minimum fitted bin 24. Score -0.00891478739536. |
| Can | Can all four conditions be affirmed? | No. Follow 28936. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28935

oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28933](#phase-28933) · Follow [28937](#phase-28937)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00159486964654 | 113 | Reference 0.051348268, candidate 0.052943138; minimum fitted bin 26. |
| Odd to even Log | fail | -0.000548301935427 | 113 | Reference 0.22826831, candidate 0.22881661; minimum fitted bin 26. |
| Even to odd Brier | pass | 0.00296736930274 | 122 | Reference 0.12077748, candidate 0.11781011; minimum fitted bin 24. |
| Even to odd Log | pass | 0.00777580972027 | 122 | Reference 0.4411401, candidate 0.43336429; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051348268, candidate 0.052943138; minimum fitted bin 26. Score -0.00159486964654. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4411401, candidate 0.43336429; minimum fitted bin 24. Score 0.00777580972027. |
| Can | Can all four conditions be affirmed? | No. Follow 28937. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28936

oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28934](#phase-28934)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0461538461538 | 52 | 58/65 versus 44/52. |
| 11 versus 01 | fail | -0.0692307692308 | 52 | 58/65 versus 50/52. |
| 11 versus 00 | fail | -0.0470862470862 | 65 | 58/65 versus 62/66. |
| Worst across both unit halves | fail | -0.109848484848 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 58/65 versus 44/52. Score 0.0461538461538. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.109848484848. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28937

oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28935](#phase-28935)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 7.04970322563e-06 | 113 | Reference 0.050589196, candidate 0.050582147; minimum fitted bin 35. |
| Odd to even Log | pass | 2.88743807708e-05 | 113 | Reference 0.2274278, candidate 0.22739893; minimum fitted bin 35. |
| Even to odd Brier | fail | -4.04365657215e-05 | 122 | Reference 0.12040012, candidate 0.12044055; minimum fitted bin 32. |
| Even to odd Log | fail | -0.000362793996549 | 122 | Reference 0.43693578, candidate 0.43729858; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050589196, candidate 0.050582147; minimum fitted bin 35. Score 7.04970322563e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43693578, candidate 0.43729858; minimum fitted bin 32. Score -0.000362793996549. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28938

oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28939](#phase-28939) / [28940](#phase-28940)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0452488687783 | 65 | 6/65 versus 8/170. |
| Odd units | pass | 0.0425604358189 | 33 | 4/33 versus 7/89. |
| Even units | pass | 0.0501543209877 | 32 | 2/32 versus 1/81. |
| Equal-unit matched difference | pass | 0.2 | 5 | 5 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 6/65 versus 8/170. Score 0.0452488687783. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 5 eligible of 62 units. Score 0.2. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28939, 28940. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28939

oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28938](#phase-28938) · Follow [28941](#phase-28941)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00193606985956 | 113 | Reference 0.031254892, candidate 0.033190962; minimum fitted bin 26. |
| Odd to even Log | fail | -0.00516123642528 | 113 | Reference 0.15078662, candidate 0.15594786; minimum fitted bin 26. |
| Even to odd Brier | pass | 0.0004426958828 | 122 | Reference 0.082744108, candidate 0.082301412; minimum fitted bin 24. |
| Even to odd Log | pass | 0.00741489461361 | 122 | Reference 0.31496574, candidate 0.30755085; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.031254892, candidate 0.033190962; minimum fitted bin 26. Score -0.00193606985956. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.31496574, candidate 0.30755085; minimum fitted bin 24. Score 0.00741489461361. |
| Can | Can all four conditions be affirmed? | No. Follow 28941. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28940

oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28938](#phase-28938) · Follow [28942](#phase-28942)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00202355247815 | 113 | Reference 0.03116741, candidate 0.033190962; minimum fitted bin 26. |
| Odd to even Log | pass | 0.00528069858359 | 113 | Reference 0.16122856, candidate 0.15594786; minimum fitted bin 26. |
| Even to odd Brier | pass | 0.00326353154167 | 122 | Reference 0.085564944, candidate 0.082301412; minimum fitted bin 24. |
| Even to odd Log | pass | 0.0364660107624 | 122 | Reference 0.34401686, candidate 0.30755085; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.03116741, candidate 0.033190962; minimum fitted bin 26. Score -0.00202355247815. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.34401686, candidate 0.30755085; minimum fitted bin 24. Score 0.0364660107624. |
| Can | Can all four conditions be affirmed? | No. Follow 28942. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28941

oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28939](#phase-28939)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0230769230769 | 52 | 6/65 versus 6/52. |
| 11 versus 01 | pass | 0.0923076923077 | 52 | 6/65 versus 0/52. |
| 11 versus 00 | pass | 0.0620046620047 | 65 | 6/65 versus 2/66. |
| Worst across both unit halves | fail | -0.0573593073593 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 6/65 versus 6/52. Score -0.0230769230769. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0573593073593. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28942

oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28940](#phase-28940)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.97577753276e-05 | 113 | Reference 0.030273745, candidate 0.030253987; minimum fitted bin 35. |
| Odd to even Log | pass | 0.000106335233475 | 113 | Reference 0.15793735, candidate 0.15783102; minimum fitted bin 35. |
| Even to odd Brier | fail | -0.000121320935093 | 122 | Reference 0.085048201, candidate 0.085169522; minimum fitted bin 32. |
| Even to odd Log | fail | -0.00156635750184 | 122 | Reference 0.33841869, candidate 0.33998505; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030273745, candidate 0.030253987; minimum fitted bin 35. Score 1.97577753276e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33841869, candidate 0.33998505; minimum fitted bin 32. Score -0.00156635750184. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28943

oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28944](#phase-28944) / [28945](#phase-28945)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0199095022624 | 65 | 1/65 versus 6/170. |
| Odd units | fail | -0.0146407899217 | 33 | 1/33 versus 4/89. |
| Even units | fail | -0.0246913580247 | 32 | 0/32 versus 2/81. |
| Equal-unit matched difference | fail | 0 | 5 | 5 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/65 versus 6/170. Score -0.0199095022624. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 5 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28944, 28945. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28944

oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28943](#phase-28943) · Follow [28946](#phase-28946)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000424848835265 | 113 | Reference 0.018371925, candidate 0.018796774; minimum fitted bin 26. |
| Odd to even Log | fail | -0.00380803673356 | 113 | Reference 0.10238086, candidate 0.1061889; minimum fitted bin 26. |
| Even to odd Brier | fail | -0.000446012464315 | 122 | Reference 0.039529572, candidate 0.039975585; minimum fitted bin 24. |
| Even to odd Log | fail | -0.0087679230376 | 122 | Reference 0.17486287, candidate 0.18363079; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018371925, candidate 0.018796774; minimum fitted bin 26. Score -0.000424848835265. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.17486287, candidate 0.18363079; minimum fitted bin 24. Score -0.0087679230376. |
| Can | Can all four conditions be affirmed? | No. Follow 28946. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28945

oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28943](#phase-28943) · Follow [28947](#phase-28947)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000507727105503 | 113 | Reference 0.018289047, candidate 0.018796774; minimum fitted bin 26. |
| Odd to even Log | fail | -0.00470801328119 | 113 | Reference 0.10148088, candidate 0.1061889; minimum fitted bin 26. |
| Even to odd Brier | fail | -0.000446982716956 | 122 | Reference 0.039528602, candidate 0.039975585; minimum fitted bin 24. |
| Even to odd Log | fail | -0.00878701626252 | 122 | Reference 0.17484378, candidate 0.18363079; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018289047, candidate 0.018796774; minimum fitted bin 26. Score -0.000507727105503. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17484378, candidate 0.18363079; minimum fitted bin 24. Score -0.00878701626252. |
| Can | Can all four conditions be affirmed? | No. Follow 28947. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28946

oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28944](#phase-28944)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0230769230769 | 52 | 1/65 versus 2/52. |
| 11 versus 01 | fail | -0.0230769230769 | 52 | 1/65 versus 2/52. |
| 11 versus 00 | fail | -0.0149184149184 | 65 | 1/65 versus 2/66. |
| Worst across both unit halves | fail | -0.0416666666667 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/65 versus 2/52. Score -0.0230769230769. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0416666666667. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28947

oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28945](#phase-28945)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.94809549427e-06 | 113 | Reference 0.018169706, candidate 0.018167758; minimum fitted bin 35. |
| Odd to even Log | pass | 2.17376305531e-05 | 113 | Reference 0.10052219, candidate 0.10050045; minimum fitted bin 35. |
| Even to odd Brier | fail | -5.65395299366e-06 | 122 | Reference 0.039557947, candidate 0.039563601; minimum fitted bin 32. |
| Even to odd Log | fail | -0.000119279043737 | 122 | Reference 0.17556232, candidate 0.1756816; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018169706, candidate 0.018167758; minimum fitted bin 35. Score 1.94809549427e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17556232, candidate 0.1756816; minimum fitted bin 32. Score -0.000119279043737. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28948

turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28949](#phase-28949) / [28950](#phase-28950)

**Conclusion** · Passed: Pooled rate difference, Odd units. Failed: Even units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0137857900318 | 41 | 38/41 versus 84/92. |
| Odd units | pass | 0.111111111111 | 11 | 11/11 versus 48/54. |
| Even units | fail | -0.0473684210526 | 30 | 27/30 versus 36/38. |
| Equal-unit matched difference | fail | -0.0729166666667 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units. Failed: Even units, Equal-unit matched difference. Pass. 38/41 versus 84/92. Score 0.0137857900318. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score -0.0729166666667. |
| Can | Can all four conditions be affirmed? | No. Follow 28949, 28950. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28949

turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28948](#phase-28948) · Follow [28951](#phase-28951)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00674186857121 | 68 | Reference 0.069192033, candidate 0.075933901; minimum fitted bin 11. |
| Odd to even Log | fail | -0.0283902797576 | 68 | Reference 0.26891299, candidate 0.29730327; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000185652010327 | 65 | Reference 0.084273155, candidate 0.084087503; minimum fitted bin 13. |
| Even to odd Log | pass | 0.000333054811627 | 65 | Reference 0.31109732, candidate 0.31076427; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.069192033, candidate 0.075933901; minimum fitted bin 11. Score -0.00674186857121. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.31109732, candidate 0.31076427; minimum fitted bin 13. Score 0.000333054811627. |
| Can | Can all four conditions be affirmed? | No. Follow 28951. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28950

turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28948](#phase-28948) · Follow [28952](#phase-28952)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00264614242198 | 68 | Reference 0.073287759, candidate 0.075933901; minimum fitted bin 11. |
| Odd to even Log | fail | -0.0054619749374 | 68 | Reference 0.2918413, candidate 0.29730327; minimum fitted bin 11. |
| Even to odd Brier | fail | -0.000643233389987 | 65 | Reference 0.08344427, candidate 0.084087503; minimum fitted bin 13. |
| Even to odd Log | fail | -0.00557718889442 | 65 | Reference 0.30518708, candidate 0.31076427; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.073287759, candidate 0.075933901; minimum fitted bin 11. Score -0.00264614242198. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.30518708, candidate 0.31076427; minimum fitted bin 13. Score -0.00557718889442. |
| Can | Can all four conditions be affirmed? | No. Follow 28952. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28951

turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28949](#phase-28949)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.00682926829268 | 25 | 38/41 versus 23/25. |
| 11 versus 01 | pass | 0.00682926829268 | 25 | 38/41 versus 23/25. |
| 11 versus 00 | pass | 0.0220673635308 | 41 | 38/41 versus 38/42. |
| Worst across both unit halves | fail | -0.1 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 38/41 versus 23/25. Score 0.00682926829268. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.1. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28952

turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28950](#phase-28950)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.30170856123e-05 | 68 | Reference 0.069015372, candidate 0.069002355; minimum fitted bin 21. |
| Odd to even Log | pass | 6.83237482856e-05 | 68 | Reference 0.26782708, candidate 0.26775876; minimum fitted bin 21. |
| Even to odd Brier | fail | -2.42567292433e-06 | 65 | Reference 0.083533679, candidate 0.083536104; minimum fitted bin 21. |
| Even to odd Log | fail | -1.32258656239e-05 | 65 | Reference 0.30611264, candidate 0.30612587; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.069015372, candidate 0.069002355; minimum fitted bin 21. Score 1.30170856123e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.30611264, candidate 0.30612587; minimum fitted bin 21. Score -1.32258656239e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28953

turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28954](#phase-28954) / [28955](#phase-28955)

**Conclusion** · Passed: Pooled rate difference, Even units, Equal-unit matched difference. Failed: Odd units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0188229056204 | 41 | 3/41 versus 5/92. |
| Odd units | fail | -0.0555555555556 | 11 | 0/11 versus 3/54. |
| Even units | pass | 0.0473684210526 | 30 | 3/30 versus 2/38. |
| Equal-unit matched difference | pass | 0.0729166666667 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Even units, Equal-unit matched difference. Failed: Odd units. Pass. 3/41 versus 5/92. Score 0.0188229056204. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 8 eligible of 18 units. Score 0.0729166666667. |
| Can | Can all four conditions be affirmed? | No. Follow 28954, 28955. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 28954

turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28953](#phase-28953) · Follow [28956](#phase-28956)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00876678865708 | 68 | Reference 0.068984986, candidate 0.077751775; minimum fitted bin 11. |
| Odd to even Log | fail | -0.0522386197244 | 68 | Reference 0.2706922, candidate 0.32293082; minimum fitted bin 11. |
| Even to odd Brier | fail | -0.00131284948817 | 65 | Reference 0.044712716, candidate 0.046025565; minimum fitted bin 13. |
| Even to odd Log | fail | -0.00414023348051 | 65 | Reference 0.19271504, candidate 0.19685528; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.068984986, candidate 0.077751775; minimum fitted bin 11. Score -0.00876678865708. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19271504, candidate 0.19685528; minimum fitted bin 13. Score -0.00414023348051. |
| Can | Can all four conditions be affirmed? | No. Follow 28956. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28955

turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28953](#phase-28953) · Follow [28957](#phase-28957)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00544887561104 | 68 | Reference 0.072302899, candidate 0.077751775; minimum fitted bin 11. |
| Odd to even Log | fail | -6.66863508728e-05 | 68 | Reference 0.32286413, candidate 0.32293082; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000495627748875 | 65 | Reference 0.046521193, candidate 0.046025565; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00166443309017 | 65 | Reference 0.19851971, candidate 0.19685528; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.072302899, candidate 0.077751775; minimum fitted bin 11. Score -0.00544887561104. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.19851971, candidate 0.19685528; minimum fitted bin 13. Score 0.00166443309017. |
| Can | Can all four conditions be affirmed? | No. Follow 28957. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28956

turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28954](#phase-28954)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.00682926829268 | 25 | 3/41 versus 2/25. |
| 11 versus 01 | pass | 0.0331707317073 | 25 | 3/41 versus 1/25. |
| 11 versus 00 | pass | 0.0255516840883 | 41 | 3/41 versus 2/42. |
| Worst across both unit halves | fail | -0.142857142857 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 3/41 versus 2/25. Score -0.00682926829268. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.142857142857. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28957

turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28955](#phase-28955)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -7.24844395441e-05 | 68 | Reference 0.069070693, candidate 0.069143178; minimum fitted bin 21. |
| Odd to even Log | fail | -0.00101607358868 | 68 | Reference 0.27277834, candidate 0.27379441; minimum fitted bin 21. |
| Even to odd Brier | pass | 9.46277678483e-06 | 65 | Reference 0.045385685, candidate 0.045376223; minimum fitted bin 21. |
| Even to odd Log | pass | 6.18704086675e-05 | 65 | Reference 0.19745583, candidate 0.19739396; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.069070693, candidate 0.069143178; minimum fitted bin 21. Score -7.24844395441e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19745583, candidate 0.19739396; minimum fitted bin 21. Score 6.18704086675e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28958

turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28959](#phase-28959) / [28960](#phase-28960)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0326086956522 | 41 | 0/41 versus 3/92. |
| Odd units | fail | -0.0555555555556 | 11 | 0/11 versus 3/54. |
| Even units | fail | 0 | 30 | 0/30 versus 0/38. |
| Equal-unit matched difference | fail | 0 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/41 versus 3/92. Score -0.0326086956522. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28959, 28960. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28959

turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28958](#phase-28958) · Follow [28961](#phase-28961)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00170451699508 | 68 | Reference 0.0029503548, candidate 0.0046548718; minimum fitted bin 11. |
| Odd to even Log | fail | -0.0130010451813 | 68 | Reference 0.054422271, candidate 0.067423316; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000574458009523 | 65 | Reference 0.045039246, candidate 0.044464788; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0152396695004 | 65 | Reference 0.20980904, candidate 0.19456937; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0029503548, candidate 0.0046548718; minimum fitted bin 11. Score -0.00170451699508. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19456937; minimum fitted bin 13. Score 0.0152396695004. |
| Can | Can all four conditions be affirmed? | No. Follow 28961. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28960

turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28958](#phase-28958) · Follow [28962](#phase-28962)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00150801942496 | 68 | Reference 0.0031468523, candidate 0.0046548718; minimum fitted bin 11. |
| Odd to even Log | fail | -0.0112449885254 | 68 | Reference 0.056178327, candidate 0.067423316; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000574458009523 | 65 | Reference 0.045039246, candidate 0.044464788; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0152396695004 | 65 | Reference 0.20980904, candidate 0.19456937; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0031468523, candidate 0.0046548718; minimum fitted bin 11. Score -0.00150801942496. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19456937; minimum fitted bin 13. Score 0.0152396695004. |
| Can | Can all four conditions be affirmed? | No. Follow 28962. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28961

turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28959](#phase-28959)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 25 | 0/41 versus 0/25. |
| 11 versus 01 | fail | -0.04 | 25 | 0/41 versus 1/25. |
| 11 versus 00 | fail | -0.047619047619 | 41 | 0/41 versus 2/42. |
| Worst across both unit halves | fail | -0.0769230769231 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/41 versus 0/25. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28962

turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28960](#phase-28960)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.49837700078e-05 | 68 | Reference 0.0033424101, candidate 0.0033274263; minimum fitted bin 21. |
| Odd to even Log | pass | 0.000132140043467 | 68 | Reference 0.05946688, candidate 0.05933474; minimum fitted bin 21. |
| Even to odd Brier | fail | -1.23381078592e-06 | 65 | Reference 0.045436924, candidate 0.045438158; minimum fitted bin 21. |
| Even to odd Log | fail | -0.000165334096193 | 65 | Reference 0.22760517, candidate 0.2277705; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0033424101, candidate 0.0033274263; minimum fitted bin 21. Score 1.49837700078e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22760517, candidate 0.2277705; minimum fitted bin 21. Score -0.000165334096193. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28963

turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28964](#phase-28964) / [28965](#phase-28965)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0789473684211 | 38 | 37/38 versus 85/95. |
| Odd units | pass | 0.111111111111 | 11 | 11/11 versus 48/54. |
| Even units | pass | 0.0605239385727 | 27 | 26/27 versus 37/41. |
| Equal-unit matched difference | pass | 0.0470238095238 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 37/38 versus 85/95. Score 0.0789473684211. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 8 eligible of 18 units. Score 0.0470238095238. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28964, 28965. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28964

turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28963](#phase-28963) · Follow [28966](#phase-28966)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000362514159846 | 68 | Reference 0.069192033, candidate 0.068829518; minimum fitted bin 11. |
| Odd to even Log | pass | 0.00446152692873 | 68 | Reference 0.26891299, candidate 0.26445146; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000198626049275 | 65 | Reference 0.084273155, candidate 0.084074529; minimum fitted bin 13. |
| Even to odd Log | pass | 0.000814086126451 | 65 | Reference 0.31109732, candidate 0.31028323; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.069192033, candidate 0.068829518; minimum fitted bin 11. Score 0.000362514159846. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.31109732, candidate 0.31028323; minimum fitted bin 13. Score 0.000814086126451. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28966. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28965

turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28963](#phase-28963) · Follow [28967](#phase-28967)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00167466017589 | 68 | Reference 0.067154858, candidate 0.068829518; minimum fitted bin 11. |
| Odd to even Log | fail | -0.0099463453387 | 68 | Reference 0.25450512, candidate 0.26445146; minimum fitted bin 11. |
| Even to odd Brier | fail | -0.001810793103 | 65 | Reference 0.082263736, candidate 0.084074529; minimum fitted bin 13. |
| Even to odd Log | fail | -0.01219896388 | 65 | Reference 0.29808427, candidate 0.31028323; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.067154858, candidate 0.068829518; minimum fitted bin 11. Score -0.00167466017589. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.29808427, candidate 0.31028323; minimum fitted bin 13. Score -0.01219896388. |
| Can | Can all four conditions be affirmed? | No. Follow 28967. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28966

turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28964](#phase-28964)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.116541353383 | 28 | 37/38 versus 24/28. |
| 11 versus 01 | pass | 0.0093984962406 | 28 | 37/38 versus 27/28. |
| 11 versus 00 | pass | 0.101889338731 | 38 | 37/38 versus 34/39. |
| Worst across both unit halves | fail | 0 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 37/38 versus 24/28. Score 0.116541353383. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score 0. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28967

turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28965](#phase-28965)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.24210764875e-05 | 68 | Reference 0.067579873, candidate 0.067547452; minimum fitted bin 21. |
| Odd to even Log | pass | 0.000217344096456 | 68 | Reference 0.25956707, candidate 0.25934972; minimum fitted bin 21. |
| Even to odd Brier | fail | -2.64175852033e-06 | 65 | Reference 0.083470476, candidate 0.083473117; minimum fitted bin 21. |
| Even to odd Log | fail | -1.41249318107e-05 | 65 | Reference 0.30568492, candidate 0.30569904; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.067579873, candidate 0.067547452; minimum fitted bin 21. Score 3.24210764875e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.30568492, candidate 0.30569904; minimum fitted bin 21. Score -1.41249318107e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28968

turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28969](#phase-28969) / [28970](#phase-28970)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0473684210526 | 38 | 1/38 versus 7/95. |
| Odd units | fail | -0.0555555555556 | 11 | 0/11 versus 3/54. |
| Even units | fail | -0.0605239385727 | 27 | 1/27 versus 4/41. |
| Equal-unit matched difference | fail | -0.0470238095238 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/38 versus 7/95. Score -0.0473684210526. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score -0.0470238095238. |
| Can | Can all four conditions be affirmed? | No. Follow 28969, 28970. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28969

turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28968](#phase-28968) · Follow [28971](#phase-28971)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000889854647622 | 68 | Reference 0.068984986, candidate 0.068095132; minimum fitted bin 11. |
| Odd to even Log | pass | 0.0129253130992 | 68 | Reference 0.2706922, candidate 0.25776689; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000498326348976 | 65 | Reference 0.044712716, candidate 0.04421439; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00312225938374 | 65 | Reference 0.19271504, candidate 0.18959278; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.068984986, candidate 0.068095132; minimum fitted bin 11. Score 0.000889854647622. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19271504, candidate 0.18959278; minimum fitted bin 13. Score 0.00312225938374. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28971. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28970

turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28968](#phase-28968) · Follow [28972](#phase-28972)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000651408930932 | 68 | Reference 0.067443723, candidate 0.068095132; minimum fitted bin 11. |
| Odd to even Log | pass | 0.00874262335791 | 68 | Reference 0.26650951, candidate 0.25776689; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.00112626983406 | 65 | Reference 0.045340659, candidate 0.04421439; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00708112230616 | 65 | Reference 0.19667391, candidate 0.18959278; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.067443723, candidate 0.068095132; minimum fitted bin 11. Score -0.000651408930932. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.19667391, candidate 0.18959278; minimum fitted bin 13. Score 0.00708112230616. |
| Can | Can all four conditions be affirmed? | No. Follow 28972. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28971

turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28969](#phase-28969)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.116541353383 | 28 | 1/38 versus 4/28. |
| 11 versus 01 | fail | -0.0093984962406 | 28 | 1/38 versus 1/28. |
| 11 versus 00 | fail | -0.0249662618084 | 38 | 1/38 versus 2/39. |
| Worst across both unit halves | fail | -0.142857142857 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/38 versus 4/28. Score -0.116541353383. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.142857142857. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28972

turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28970](#phase-28970)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.65315340485e-05 | 68 | Reference 0.067535175, candidate 0.067551707; minimum fitted bin 21. |
| Odd to even Log | fail | -5.84980781801e-05 | 68 | Reference 0.25671385, candidate 0.25677235; minimum fitted bin 21. |
| Even to odd Brier | pass | 9.24669118882e-06 | 65 | Reference 0.045322482, candidate 0.045313236; minimum fitted bin 21. |
| Even to odd Log | pass | 6.09713424806e-05 | 65 | Reference 0.19702811, candidate 0.19696714; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.067535175, candidate 0.067551707; minimum fitted bin 21. Score -1.65315340485e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19702811, candidate 0.19696714; minimum fitted bin 21. Score 6.09713424806e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).
