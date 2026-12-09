# Ion hydration and experience · individual phases

## Phase 29023

turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29024](#phase-29024) / [29025](#phase-29025)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0599700149925 | 46 | 44/46 versus 78/87. |
| Odd units | pass | 0.12 | 15 | 15/15 versus 44/50. |
| Even units | pass | 0.0165649520488 | 31 | 29/31 versus 34/37. |
| Equal-unit matched difference | pass | 0.128787878788 | 11 | 11 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 44/46 versus 78/87. Score 0.0599700149925. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 11 eligible of 18 units. Score 0.128787878788. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29024, 29025. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29024

turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29023](#phase-29023) · Follow [29026](#phase-29026)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00146187602121 | 68 | Reference 0.073287759, candidate 0.071825883; minimum fitted bin 8. |
| Odd to even Log | pass | 0.0141396337825 | 68 | Reference 0.2918413, candidate 0.27770166; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00164223438899 | 65 | Reference 0.08344427, candidate 0.085086504; minimum fitted bin 13. |
| Even to odd Log | fail | -0.000353029426773 | 65 | Reference 0.30518708, candidate 0.30554011; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.073287759, candidate 0.071825883; minimum fitted bin 8. Score 0.00146187602121. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.30518708, candidate 0.30554011; minimum fitted bin 13. Score -0.000353029426773. |
| Can | Can all four conditions be affirmed? | No. Follow 29026. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29025

turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29023](#phase-29023) · Follow [29027](#phase-29027)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00467102446376 | 68 | Reference 0.067154858, candidate 0.071825883; minimum fitted bin 8. |
| Odd to even Log | fail | -0.0231965433051 | 68 | Reference 0.25450512, candidate 0.27770166; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00282276814095 | 65 | Reference 0.082263736, candidate 0.085086504; minimum fitted bin 13. |
| Even to odd Log | fail | -0.00745583572718 | 65 | Reference 0.29808427, candidate 0.30554011; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.067154858, candidate 0.071825883; minimum fitted bin 8. Score -0.00467102446376. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.29808427, candidate 0.30554011; minimum fitted bin 13. Score -0.00745583572718. |
| Can | Can all four conditions be affirmed? | No. Follow 29027. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29026

turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29024](#phase-29024)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.10652173913 | 20 | 44/46 versus 17/20. |
| 11 versus 01 | fail | -0.0434782608696 | 20 | 44/46 versus 20/20. |
| 11 versus 00 | pass | 0.0841813135985 | 46 | 44/46 versus 41/47. |
| Worst across both unit halves | fail | -0.0645161290323 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 44/46 versus 17/20. Score 0.10652173913. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0645161290323. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29027

turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29025](#phase-29025)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.55814437722e-05 | 68 | Reference 0.068364532, candidate 0.068328951; minimum fitted bin 24. |
| Odd to even Log | pass | 0.0002227915655 | 68 | Reference 0.26391512, candidate 0.26369233; minimum fitted bin 24. |
| Even to odd Brier | pass | 5.16928945807e-05 | 65 | Reference 0.082657238, candidate 0.082605545; minimum fitted bin 21. |
| Even to odd Log | pass | 0.000636348930243 | 65 | Reference 0.2995833, candidate 0.29894695; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.068364532, candidate 0.068328951; minimum fitted bin 24. Score 3.55814437722e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.2995833, candidate 0.29894695; minimum fitted bin 21. Score 0.000636348930243. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29028

turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29029](#phase-29029) / [29030](#phase-29030)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0254872563718 | 46 | 2/46 versus 6/87. |
| Odd units | fail | -0.06 | 15 | 0/15 versus 3/50. |
| Even units | fail | -0.0165649520488 | 31 | 2/31 versus 3/37. |
| Equal-unit matched difference | fail | -0.0833333333333 | 11 | 11 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 2/46 versus 6/87. Score -0.0254872563718. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 11 eligible of 18 units. Score -0.0833333333333. |
| Can | Can all four conditions be affirmed? | No. Follow 29029, 29030. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29029

turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29028](#phase-29028) · Follow [29031](#phase-29031)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00259918873491 | 68 | Reference 0.072302899, candidate 0.069703711; minimum fitted bin 8. |
| Odd to even Log | pass | 0.0428547409158 | 68 | Reference 0.32286413, candidate 0.28000939; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00270117544793 | 65 | Reference 0.046521193, candidate 0.049222369; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0111971509776 | 65 | Reference 0.19851971, candidate 0.20971686; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.072302899, candidate 0.069703711; minimum fitted bin 8. Score 0.00259918873491. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19851971, candidate 0.20971686; minimum fitted bin 13. Score -0.0111971509776. |
| Can | Can all four conditions be affirmed? | No. Follow 29031. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29030

turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29028](#phase-29028) · Follow [29032](#phase-29032)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00225998788969 | 68 | Reference 0.067443723, candidate 0.069703711; minimum fitted bin 8. |
| Odd to even Log | fail | -0.0134998821991 | 68 | Reference 0.26650951, candidate 0.28000939; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00388170919989 | 65 | Reference 0.045340659, candidate 0.049222369; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0130429546259 | 65 | Reference 0.19667391, candidate 0.20971686; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.067443723, candidate 0.069703711; minimum fitted bin 8. Score -0.00225998788969. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.19667391, candidate 0.20971686; minimum fitted bin 13. Score -0.0130429546259. |
| Can | Can all four conditions be affirmed? | No. Follow 29032. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29031

turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29029](#phase-29029)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0565217391304 | 20 | 2/46 versus 2/20. |
| 11 versus 01 | pass | 0.0434782608696 | 20 | 2/46 versus 0/20. |
| 11 versus 00 | fail | -0.0416281221092 | 46 | 2/46 versus 4/47. |
| Worst across both unit halves | fail | -0.117302052786 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 2/46 versus 2/20. Score -0.0565217391304. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.117302052786. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 29032

turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29030](#phase-29030)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -6.0028446763e-05 | 68 | Reference 0.068307721, candidate 0.06836775; minimum fitted bin 24. |
| Odd to even Log | fail | -0.00075716858414 | 68 | Reference 0.26504215, candidate 0.26579932; minimum fitted bin 24. |
| Even to odd Brier | pass | 0.000116734858351 | 65 | Reference 0.045470783, candidate 0.045354048; minimum fitted bin 21. |
| Even to odd Log | pass | 0.00100833648984 | 65 | Reference 0.1966908, candidate 0.19568246; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.068307721, candidate 0.06836775; minimum fitted bin 24. Score -6.0028446763e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.1966908, candidate 0.19568246; minimum fitted bin 21. Score 0.00100833648984. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29033

turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29034](#phase-29034) / [29035](#phase-29035)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0344827586207 | 46 | 0/46 versus 3/87. |
| Odd units | fail | -0.06 | 15 | 0/15 versus 3/50. |
| Even units | fail | 0 | 31 | 0/31 versus 0/37. |
| Equal-unit matched difference | fail | -0.0454545454545 | 11 | 11 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/46 versus 3/87. Score -0.0344827586207. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 11 eligible of 18 units. Score -0.0454545454545. |
| Can | Can all four conditions be affirmed? | No. Follow 29034, 29035. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29034

turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29033](#phase-29033) · Follow [29036](#phase-29036)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00138139329061 | 68 | Reference 0.0031468523, candidate 0.0045282456; minimum fitted bin 8. |
| Odd to even Log | fail | -0.0118078040264 | 68 | Reference 0.056178327, candidate 0.067986131; minimum fitted bin 8. |
| Even to odd Brier | pass | 0.000656194454896 | 65 | Reference 0.045039246, candidate 0.044383052; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0166803907562 | 65 | Reference 0.20980904, candidate 0.19312865; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0031468523, candidate 0.0045282456; minimum fitted bin 8. Score -0.00138139329061. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19312865; minimum fitted bin 13. Score 0.0166803907562. |
| Can | Can all four conditions be affirmed? | No. Follow 29036. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29035

turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29033](#phase-29033) · Follow [29037](#phase-29037)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00128314450556 | 68 | Reference 0.0032451011, candidate 0.0045282456; minimum fitted bin 8. |
| Odd to even Log | fail | -0.0109297756985 | 68 | Reference 0.057056356, candidate 0.067986131; minimum fitted bin 8. |
| Even to odd Brier | pass | 0.000656194454896 | 65 | Reference 0.045039246, candidate 0.044383052; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0166803907562 | 65 | Reference 0.20980904, candidate 0.19312865; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0032451011, candidate 0.0045282456; minimum fitted bin 8. Score -0.00128314450556. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19312865; minimum fitted bin 13. Score 0.0166803907562. |
| Can | Can all four conditions be affirmed? | No. Follow 29037. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29036

turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29034](#phase-29034)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.05 | 20 | 0/46 versus 1/20. |
| 11 versus 01 | fail | 0 | 20 | 0/46 versus 0/20. |
| 11 versus 00 | fail | -0.0425531914894 | 46 | 0/46 versus 2/47. |
| Worst across both unit halves | fail | -0.111111111111 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/46 versus 1/20. Score -0.05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.111111111111. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29037

turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29035](#phase-29035)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.34628716797e-06 | 68 | Reference 0.0031809296, candidate 0.0031755834; minimum fitted bin 24. |
| Odd to even Log | pass | 5.02425542275e-05 | 68 | Reference 0.058052521, candidate 0.058002279; minimum fitted bin 24. |
| Even to odd Brier | fail | -3.27867562822e-07 | 65 | Reference 0.045441435, candidate 0.045441763; minimum fitted bin 21. |
| Even to odd Log | fail | -0.000134396172433 | 65 | Reference 0.22779685, candidate 0.22793124; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0031809296, candidate 0.0031755834; minimum fitted bin 24. Score 5.34628716797e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22779685, candidate 0.22793124; minimum fitted bin 21. Score -0.000134396172433. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29038

turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29039](#phase-29039) / [29040](#phase-29040)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0807419530824 | 39 | 38/39 versus 84/94. |
| Odd units | pass | 0.111111111111 | 11 | 11/11 versus 48/54. |
| Even units | pass | 0.0642857142857 | 28 | 27/28 versus 36/40. |
| Equal-unit matched difference | pass | 0.0520833333333 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 38/39 versus 84/94. Score 0.0807419530824. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 8 eligible of 18 units. Score 0.0520833333333. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29039, 29040. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29039

turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29038](#phase-29038) · Follow [29041](#phase-29041)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.19176410321e-06 | 68 | Reference 0.073287759, candidate 0.073283567; minimum fitted bin 14. |
| Odd to even Log | pass | 0.0050950988886 | 68 | Reference 0.2918413, candidate 0.2867462; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.000504900357579 | 65 | Reference 0.08344427, candidate 0.08293937; minimum fitted bin 11. |
| Even to odd Log | pass | 0.00609455938517 | 65 | Reference 0.30518708, candidate 0.29909252; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.073287759, candidate 0.073283567; minimum fitted bin 14. Score 4.19176410321e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.30518708, candidate 0.29909252; minimum fitted bin 11. Score 0.00609455938517. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29041. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29040

turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29038](#phase-29038) · Follow [29042](#phase-29042)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00412556896515 | 68 | Reference 0.069157998, candidate 0.073283567; minimum fitted bin 14. |
| Odd to even Log | fail | -0.0193054788482 | 68 | Reference 0.26744072, candidate 0.2867462; minimum fitted bin 14. |
| Even to odd Brier | fail | -0.000851457570208 | 65 | Reference 0.082087912, candidate 0.08293937; minimum fitted bin 11. |
| Even to odd Log | fail | -0.00256563340415 | 65 | Reference 0.29652688, candidate 0.29909252; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.069157998, candidate 0.073283567; minimum fitted bin 14. Score -0.00412556896515. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.29652688, candidate 0.29909252; minimum fitted bin 11. Score -0.00256563340415. |
| Can | Can all four conditions be affirmed? | No. Follow 29042. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29041

turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29039](#phase-29039)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.122507122507 | 27 | 38/39 versus 23/27. |
| 11 versus 01 | pass | 0.048433048433 | 27 | 38/39 versus 25/27. |
| 11 versus 00 | pass | 0.074358974359 | 39 | 38/39 versus 36/40. |
| Worst across both unit halves | fail | -0.0357142857143 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 38/39 versus 23/27. Score 0.122507122507. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0357142857143. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29042

turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29040](#phase-29040)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.28255291588e-05 | 68 | Reference 0.06832526, candidate 0.068302434; minimum fitted bin 18. |
| Odd to even Log | pass | 0.000128169537611 | 68 | Reference 0.26329134, candidate 0.26316317; minimum fitted bin 18. |
| Even to odd Brier | pass | 4.40097752035e-05 | 65 | Reference 0.08292989, candidate 0.08288588; minimum fitted bin 23. |
| Even to odd Log | pass | 0.000532519268413 | 65 | Reference 0.30158128, candidate 0.30104876; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.06832526, candidate 0.068302434; minimum fitted bin 18. Score 2.28255291588e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.30158128, candidate 0.30104876; minimum fitted bin 23. Score 0.000532519268413. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29043

turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29044](#phase-29044) / [29045](#phase-29045)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0488270594654 | 39 | 1/39 versus 7/94. |
| Odd units | fail | -0.0555555555556 | 11 | 0/11 versus 3/54. |
| Even units | fail | -0.0642857142857 | 28 | 1/28 versus 4/40. |
| Equal-unit matched difference | fail | -0.0520833333333 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/39 versus 7/94. Score -0.0488270594654. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score -0.0520833333333. |
| Can | Can all four conditions be affirmed? | No. Follow 29044, 29045. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29044

turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29043](#phase-29043) · Follow [29046](#phase-29046)

**Conclusion** · Passed: Odd to even Log. Failed: Odd to even Brier, Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00111138642214 | 68 | Reference 0.072302899, candidate 0.073414286; minimum fitted bin 14. |
| Odd to even Log | pass | 0.0191750266763 | 68 | Reference 0.32286413, candidate 0.30368911; minimum fitted bin 14. |
| Even to odd Brier | fail | -0.00244381759114 | 65 | Reference 0.046521193, candidate 0.048965011; minimum fitted bin 11. |
| Even to odd Log | fail | -0.0135038512093 | 65 | Reference 0.19851971, candidate 0.21202356; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log. Failed: Odd to even Brier, Even to odd Brier, Even to odd Log. Fail. Reference 0.072302899, candidate 0.073414286; minimum fitted bin 14. Score -0.00111138642214. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19851971, candidate 0.21202356; minimum fitted bin 11. Score -0.0135038512093. |
| Can | Can all four conditions be affirmed? | No. Follow 29046. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 29045

turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29043](#phase-29043) · Follow [29047](#phase-29047)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00399835638452 | 68 | Reference 0.069415929, candidate 0.073414286; minimum fitted bin 14. |
| Odd to even Log | fail | -0.0131213893902 | 68 | Reference 0.29056772, candidate 0.30368911; minimum fitted bin 14. |
| Even to odd Brier | fail | -0.00380017551893 | 65 | Reference 0.045164835, candidate 0.048965011; minimum fitted bin 11. |
| Even to odd Log | fail | -0.0221640439986 | 65 | Reference 0.18985952, candidate 0.21202356; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.069415929, candidate 0.073414286; minimum fitted bin 14. Score -0.00399835638452. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.18985952, candidate 0.21202356; minimum fitted bin 11. Score -0.0221640439986. |
| Can | Can all four conditions be affirmed? | No. Follow 29047. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29046

turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29044](#phase-29044)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0854700854701 | 27 | 1/39 versus 3/27. |
| 11 versus 01 | fail | -0.011396011396 | 27 | 1/39 versus 1/27. |
| 11 versus 00 | fail | -0.049358974359 | 39 | 1/39 versus 3/40. |
| Worst across both unit halves | fail | -0.178571428571 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/39 versus 3/27. Score -0.0854700854701. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.178571428571. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29047

turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29045](#phase-29045)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -3.12857425007e-05 | 68 | Reference 0.068409024, candidate 0.06844031; minimum fitted bin 18. |
| Odd to even Log | fail | -0.000371159159728 | 68 | Reference 0.26560372, candidate 0.26597488; minimum fitted bin 18. |
| Even to odd Brier | pass | 0.000126742247201 | 65 | Reference 0.045973368, candidate 0.045846626; minimum fitted bin 23. |
| Even to odd Log | pass | 0.000995485534113 | 65 | Reference 0.19998481, candidate 0.19898933; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.068409024, candidate 0.06844031; minimum fitted bin 18. Score -3.12857425007e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19998481, candidate 0.19898933; minimum fitted bin 23. Score 0.000995485534113. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29048

turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29049](#phase-29049) / [29050](#phase-29050)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.031914893617 | 39 | 0/39 versus 3/94. |
| Odd units | fail | -0.0555555555556 | 11 | 0/11 versus 3/54. |
| Even units | fail | 0 | 28 | 0/28 versus 0/40. |
| Equal-unit matched difference | fail | 0 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 3/94. Score -0.031914893617. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 29049, 29050. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29049

turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29048](#phase-29048) · Follow [29051](#phase-29051)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00168470216734 | 68 | Reference 0.0031468523, candidate 0.0048315545; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00661264539984 | 68 | Reference 0.056178327, candidate 0.062790973; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.00109560330542 | 65 | Reference 0.045039246, candidate 0.043943643; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0237816318548 | 65 | Reference 0.20980904, candidate 0.18602741; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0031468523, candidate 0.0048315545; minimum fitted bin 14. Score -0.00168470216734. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18602741; minimum fitted bin 11. Score 0.0237816318548. |
| Can | Can all four conditions be affirmed? | No. Follow 29051. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29050

turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29048](#phase-29048) · Follow [29052](#phase-29052)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0017829509524 | 68 | Reference 0.0030486036, candidate 0.0048315545; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00749067372777 | 68 | Reference 0.055300299, candidate 0.062790973; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.00109560330542 | 65 | Reference 0.045039246, candidate 0.043943643; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0237816318548 | 65 | Reference 0.20980904, candidate 0.18602741; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0030486036, candidate 0.0048315545; minimum fitted bin 14. Score -0.0017829509524. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18602741; minimum fitted bin 11. Score 0.0237816318548. |
| Can | Can all four conditions be affirmed? | No. Follow 29052. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29051

turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29049](#phase-29049)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.037037037037 | 27 | 0/39 versus 1/27. |
| 11 versus 01 | fail | -0.037037037037 | 27 | 0/39 versus 1/27. |
| 11 versus 00 | fail | -0.025 | 39 | 0/39 versus 1/40. |
| Worst across both unit halves | fail | -0.0769230769231 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 1/27. Score -0.037037037037. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29052

turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29050](#phase-29050)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.66282507189e-05 | 68 | Reference 0.0027698052, candidate 0.0027031769; minimum fitted bin 18. |
| Odd to even Log | pass | 0.000775095338428 | 68 | Reference 0.052762587, candidate 0.051987492; minimum fitted bin 18. |
| Even to odd Brier | fail | -4.04010158507e-06 | 65 | Reference 0.045413935, candidate 0.045417975; minimum fitted bin 23. |
| Even to odd Log | fail | -0.000280435285431 | 65 | Reference 0.22641237, candidate 0.22669281; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0027698052, candidate 0.0027031769; minimum fitted bin 18. Score 6.66282507189e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22641237, candidate 0.22669281; minimum fitted bin 23. Score -0.000280435285431. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29053

turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29054](#phase-29054) / [29055](#phase-29055)

**Conclusion** · Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0110215053763 | 40 | 37/40 versus 85/93. |
| Odd units | pass | 0.0192307692308 | 13 | 12/13 versus 47/52. |
| Even units | fail | -0.000903342366757 | 27 | 25/27 versus 38/41. |
| Equal-unit matched difference | pass | 0.00925925925926 | 9 | 9 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Pass. 37/40 versus 85/93. Score 0.0110215053763. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 9 eligible of 18 units. Score 0.00925925925926. |
| Can | Can all four conditions be affirmed? | No. Follow 29054, 29055. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29054

turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29053](#phase-29053) · Follow [29056](#phase-29056)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00127071126036 | 68 | Reference 0.073287759, candidate 0.07455847; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00720970874729 | 68 | Reference 0.2918413, candidate 0.299051; minimum fitted bin 14. |
| Even to odd Brier | fail | -0.00369755690738 | 65 | Reference 0.08344427, candidate 0.087141827; minimum fitted bin 15. |
| Even to odd Log | fail | -0.0238955442724 | 65 | Reference 0.30518708, candidate 0.32908262; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.073287759, candidate 0.07455847; minimum fitted bin 14. Score -0.00127071126036. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.30518708, candidate 0.32908262; minimum fitted bin 15. Score -0.0238955442724. |
| Can | Can all four conditions be affirmed? | No. Follow 29056. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29055

turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29053](#phase-29053) · Follow [29057](#phase-29057)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00364006298028 | 68 | Reference 0.070918407, candidate 0.07455847; minimum fitted bin 14. |
| Odd to even Log | fail | -0.0223135400322 | 68 | Reference 0.27673746, candidate 0.299051; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.00022081043956 | 65 | Reference 0.087362637, candidate 0.087141827; minimum fitted bin 15. |
| Even to odd Log | pass | 0.004134448904 | 65 | Reference 0.33321707, candidate 0.32908262; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.070918407, candidate 0.07455847; minimum fitted bin 14. Score -0.00364006298028. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.33321707, candidate 0.32908262; minimum fitted bin 15. Score 0.004134448904. |
| Can | Can all four conditions be affirmed? | No. Follow 29057. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29056

turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29054](#phase-29054)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.00192307692308 | 26 | 37/40 versus 24/26. |
| 11 versus 01 | pass | 0.00192307692308 | 26 | 37/40 versus 24/26. |
| 11 versus 00 | pass | 0.0225609756098 | 40 | 37/40 versus 37/41. |
| Worst across both unit halves | fail | -0.0769230769231 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 37/40 versus 24/26. Score 0.00192307692308. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29057

turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29055](#phase-29055)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 9.26698119864e-06 | 68 | Reference 0.068623103, candidate 0.068613836; minimum fitted bin 18. |
| Odd to even Log | pass | 5.4307306851e-05 | 68 | Reference 0.26568936, candidate 0.26563506; minimum fitted bin 18. |
| Even to odd Brier | fail | -6.05341867218e-05 | 65 | Reference 0.084331141, candidate 0.084391676; minimum fitted bin 19. |
| Even to odd Log | fail | -0.000661493058253 | 65 | Reference 0.31208447, candidate 0.31274596; minimum fitted bin 19. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.068623103, candidate 0.068613836; minimum fitted bin 18. Score 9.26698119864e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.31208447, candidate 0.31274596; minimum fitted bin 19. Score -0.000661493058253. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29058

turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29059](#phase-29059) / [29060](#phase-29060)

**Conclusion** · Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0145161290323 | 40 | 2/40 versus 6/93. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | pass | 0.000903342366757 | 27 | 2/27 versus 3/41. |
| Equal-unit matched difference | fail | -0.0185185185185 | 9 | 9 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Fail. 2/40 versus 6/93. Score -0.0145161290323. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 18 units. Score -0.0185185185185. |
| Can | Can all four conditions be affirmed? | No. Follow 29059, 29060. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 29059

turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29058](#phase-29058) · Follow [29061](#phase-29061)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000523565169299 | 68 | Reference 0.072302899, candidate 0.071779334; minimum fitted bin 14. |
| Odd to even Log | pass | 0.0271366519263 | 68 | Reference 0.32286413, candidate 0.29572748; minimum fitted bin 14. |
| Even to odd Brier | fail | -0.00100524921507 | 65 | Reference 0.046521193, candidate 0.047526442; minimum fitted bin 15. |
| Even to odd Log | fail | -0.00439477774363 | 65 | Reference 0.19851971, candidate 0.20291449; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.072302899, candidate 0.071779334; minimum fitted bin 14. Score 0.000523565169299. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19851971, candidate 0.20291449; minimum fitted bin 15. Score -0.00439477774363. |
| Can | Can all four conditions be affirmed? | No. Follow 29061. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29060

turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29058](#phase-29058) · Follow [29062](#phase-29062)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00329165167449 | 68 | Reference 0.068487683, candidate 0.071779334; minimum fitted bin 14. |
| Odd to even Log | fail | -0.0293944500117 | 68 | Reference 0.26633303, candidate 0.29572748; minimum fitted bin 14. |
| Even to odd Brier | fail | -0.00236160714286 | 65 | Reference 0.045164835, candidate 0.047526442; minimum fitted bin 15. |
| Even to odd Log | fail | -0.013054970533 | 65 | Reference 0.18985952, candidate 0.20291449; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.068487683, candidate 0.071779334; minimum fitted bin 14. Score -0.00329165167449. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.18985952, candidate 0.20291449; minimum fitted bin 15. Score -0.013054970533. |
| Can | Can all four conditions be affirmed? | No. Follow 29062. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29061

turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29059](#phase-29059)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0269230769231 | 26 | 2/40 versus 2/26. |
| 11 versus 01 | pass | 0.05 | 26 | 2/40 versus 0/26. |
| 11 versus 00 | fail | -0.0475609756098 | 40 | 2/40 versus 4/41. |
| Worst across both unit halves | fail | -0.115384615385 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 2/40 versus 2/26. Score -0.0269230769231. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.115384615385. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 29062

turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29060](#phase-29060)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -3.24822704e-05 | 68 | Reference 0.068479369, candidate 0.068511851; minimum fitted bin 18. |
| Odd to even Log | fail | -0.000393618479816 | 68 | Reference 0.26632614, candidate 0.26671976; minimum fitted bin 18. |
| Even to odd Brier | pass | 8.56225058508e-05 | 65 | Reference 0.045625456, candidate 0.045539833; minimum fitted bin 19. |
| Even to odd Log | pass | 0.000708577091621 | 65 | Reference 0.19812415, candidate 0.19741557; minimum fitted bin 19. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.068479369, candidate 0.068511851; minimum fitted bin 18. Score -3.24822704e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19812415, candidate 0.19741557; minimum fitted bin 19. Score 0.000708577091621. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29063

turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29064](#phase-29064) / [29065](#phase-29065)

**Conclusion** · Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.00349462365591 | 40 | 1/40 versus 2/93. |
| Odd units | pass | 0.0384615384615 | 13 | 1/13 versus 2/52. |
| Even units | fail | 0 | 27 | 0/27 versus 0/41. |
| Equal-unit matched difference | pass | 0.00925925925926 | 9 | 9 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Pass. 1/40 versus 2/93. Score 0.00349462365591. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 9 eligible of 18 units. Score 0.00925925925926. |
| Can | Can all four conditions be affirmed? | No. Follow 29064, 29065. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29064

turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29063](#phase-29063) · Follow [29066](#phase-29066)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00460950199262 | 68 | Reference 0.0031468523, candidate 0.0077563543; minimum fitted bin 14. |
| Odd to even Log | fail | -0.0230904062814 | 68 | Reference 0.056178327, candidate 0.079268734; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.000801265698587 | 65 | Reference 0.045039246, candidate 0.044237981; minimum fitted bin 15. |
| Even to odd Log | pass | 0.0196973683823 | 65 | Reference 0.20980904, candidate 0.19011167; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0031468523, candidate 0.0077563543; minimum fitted bin 14. Score -0.00460950199262. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19011167; minimum fitted bin 15. Score 0.0196973683823. |
| Can | Can all four conditions be affirmed? | No. Follow 29066. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29065

turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29063](#phase-29063) · Follow [29067](#phase-29067)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000563601136832 | 68 | Reference 0.0071927532, candidate 0.0077563543; minimum fitted bin 14. |
| Odd to even Log | fail | -0.00292430758507 | 68 | Reference 0.076344426, candidate 0.079268734; minimum fitted bin 14. |
| Even to odd Brier | pass | 0.000801265698587 | 65 | Reference 0.045039246, candidate 0.044237981; minimum fitted bin 15. |
| Even to odd Log | pass | 0.0196973683823 | 65 | Reference 0.20980904, candidate 0.19011167; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0071927532, candidate 0.0077563543; minimum fitted bin 14. Score -0.000563601136832. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19011167; minimum fitted bin 15. Score 0.0196973683823. |
| Can | Can all four conditions be affirmed? | No. Follow 29067. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29066

turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29064](#phase-29064)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.025 | 26 | 1/40 versus 0/26. |
| 11 versus 01 | fail | -0.0519230769231 | 26 | 1/40 versus 2/26. |
| 11 versus 00 | pass | 0.025 | 40 | 1/40 versus 0/41. |
| Worst across both unit halves | fail | -0.0564102564103 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 1/40 versus 0/26. Score 0.025. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0564102564103. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29067

turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29065](#phase-29065)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.69962745793e-05 | 68 | Reference 0.0035115402, candidate 0.0034745439; minimum fitted bin 18. |
| Odd to even Log | pass | 0.000301501996389 | 68 | Reference 0.060707641, candidate 0.060406139; minimum fitted bin 18. |
| Even to odd Brier | fail | -3.79162762026e-05 | 65 | Reference 0.045224292, candidate 0.045262209; minimum fitted bin 19. |
| Even to odd Log | fail | -0.00131156070122 | 65 | Reference 0.21883403, candidate 0.22014559; minimum fitted bin 19. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0035115402, candidate 0.0034745439; minimum fitted bin 18. Score 3.69962745793e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.21883403, candidate 0.22014559; minimum fitted bin 19. Score -0.00131156070122. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29068

turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29069](#phase-29069) / [29070](#phase-29070)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0467741935484 | 40 | 38/40 versus 84/93. |
| Odd units | pass | 0.0192307692308 | 13 | 12/13 versus 47/52. |
| Even units | pass | 0.0605239385727 | 27 | 26/27 versus 37/41. |
| Equal-unit matched difference | pass | 0.09375 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 38/40 versus 84/93. Score 0.0467741935484. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 8 eligible of 18 units. Score 0.09375. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29069, 29070. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29069

turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29068](#phase-29068) · Follow [29071](#phase-29071)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00234719384093 | 68 | Reference 0.073287759, candidate 0.075634952; minimum fitted bin 16. |
| Odd to even Log | fail | -0.0253077886629 | 68 | Reference 0.2918413, candidate 0.31714908; minimum fitted bin 16. |
| Even to odd Brier | fail | -0.0126844583987 | 65 | Reference 0.08344427, candidate 0.096128728; minimum fitted bin 14. |
| Even to odd Log | fail | -0.069410183309 | 65 | Reference 0.30518708, candidate 0.37459726; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.073287759, candidate 0.075634952; minimum fitted bin 16. Score -0.00234719384093. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.30518708, candidate 0.37459726; minimum fitted bin 14. Score -0.069410183309. |
| Can | Can all four conditions be affirmed? | No. Follow 29071. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29070

turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29068](#phase-29068) · Follow [29072](#phase-29072)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00633612605484 | 68 | Reference 0.069298826, candidate 0.075634952; minimum fitted bin 16. |
| Odd to even Log | fail | -0.0476654290185 | 68 | Reference 0.26948366, candidate 0.31714908; minimum fitted bin 16. |
| Even to odd Brier | fail | -0.00286342229199 | 65 | Reference 0.093265306, candidate 0.096128728; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0187189344481 | 65 | Reference 0.39331619, candidate 0.37459726; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.069298826, candidate 0.075634952; minimum fitted bin 16. Score -0.00633612605484. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.39331619, candidate 0.37459726; minimum fitted bin 14. Score 0.0187189344481. |
| Can | Can all four conditions be affirmed? | No. Follow 29072. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29071

turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29069](#phase-29069)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0653846153846 | 26 | 38/40 versus 23/26. |
| 11 versus 01 | pass | 0.0269230769231 | 26 | 38/40 versus 24/26. |
| 11 versus 00 | pass | 0.0475609756098 | 40 | 38/40 versus 37/41. |
| Worst across both unit halves | fail | -0.0769230769231 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 38/40 versus 23/26. Score 0.0653846153846. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29072

turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29070](#phase-29070)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.25941759478e-06 | 68 | Reference 0.068437499, candidate 0.068434239; minimum fitted bin 16. |
| Odd to even Log | pass | 1.93053819263e-05 | 68 | Reference 0.26471513, candidate 0.26469582; minimum fitted bin 16. |
| Even to odd Brier | fail | -5.50936114051e-05 | 65 | Reference 0.084155978, candidate 0.084211072; minimum fitted bin 20. |
| Even to odd Log | fail | -0.000606523892253 | 65 | Reference 0.31081119, candidate 0.31141771; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.068437499, candidate 0.068434239; minimum fitted bin 16. Score 3.25941759478e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.31081119, candidate 0.31141771; minimum fitted bin 20. Score -0.000606523892253. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
