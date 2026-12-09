# Ion hydration and experience · individual phases

## Phase 28973

turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28974](#phase-28974) / [28975](#phase-28975)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0315789473684 | 38 | 0/38 versus 3/95. |
| Odd units | fail | -0.0555555555556 | 11 | 0/11 versus 3/54. |
| Even units | fail | 0 | 27 | 0/27 versus 0/41. |
| Equal-unit matched difference | fail | 0 | 8 | 8 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 3/95. Score -0.0315789473684. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 8 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28974, 28975. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28974

turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28973](#phase-28973) · Follow [28976](#phase-28976)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00161885084156 | 68 | Reference 0.0029503548, candidate 0.0045692056; minimum fitted bin 11. |
| Odd to even Log | fail | -0.0121758112755 | 68 | Reference 0.054422271, candidate 0.066598082; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000198210880029 | 65 | Reference 0.045039246, candidate 0.044841036; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00849186953431 | 65 | Reference 0.20980904, candidate 0.20131717; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0029503548, candidate 0.0045692056; minimum fitted bin 11. Score -0.00161885084156. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.20131717; minimum fitted bin 13. Score 0.00849186953431. |
| Can | Can all four conditions be affirmed? | No. Follow 28976. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28975

turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28973](#phase-28973) · Follow [28977](#phase-28977)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00132410448639 | 68 | Reference 0.0032451011, candidate 0.0045692056; minimum fitted bin 11. |
| Odd to even Log | fail | -0.00954172629173 | 68 | Reference 0.057056356, candidate 0.066598082; minimum fitted bin 11. |
| Even to odd Brier | pass | 0.000198210880029 | 65 | Reference 0.045039246, candidate 0.044841036; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00849186953431 | 65 | Reference 0.20980904, candidate 0.20131717; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0032451011, candidate 0.0045692056; minimum fitted bin 11. Score -0.00132410448639. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.20131717; minimum fitted bin 13. Score 0.00849186953431. |
| Can | Can all four conditions be affirmed? | No. Follow 28977. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28976

turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28974](#phase-28974)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 28 | 0/38 versus 0/28. |
| 11 versus 01 | fail | 0 | 28 | 0/38 versus 0/28. |
| 11 versus 00 | fail | -0.0769230769231 | 38 | 0/38 versus 3/39. |
| Worst across both unit halves | fail | -0.115384615385 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 0/28. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.115384615385. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28977

turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28975](#phase-28975)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.42144532667e-05 | 68 | Reference 0.0033210756, candidate 0.0033068612; minimum fitted bin 21. |
| Odd to even Log | pass | 0.000125392888606 | 68 | Reference 0.059269882, candidate 0.059144489; minimum fitted bin 21. |
| Even to odd Brier | fail | -3.27867562815e-07 | 65 | Reference 0.045441435, candidate 0.045441763; minimum fitted bin 21. |
| Even to odd Log | fail | -0.000134396172433 | 65 | Reference 0.22779685, candidate 0.22793124; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_early_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0033210756, candidate 0.0033068612; minimum fitted bin 21. Score 1.42144532667e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22779685, candidate 0.22793124; minimum fitted bin 21. Score -0.000134396172433. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28978

turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28979](#phase-28979) / [28980](#phase-28980)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0843054082715 | 41 | 40/41 versus 82/92. |
| Odd units | pass | 0.122448979592 | 16 | 16/16 versus 43/49. |
| Even units | pass | 0.053023255814 | 25 | 24/25 versus 39/43. |
| Equal-unit matched difference | pass | 0.0566137566138 | 9 | 9 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 40/41 versus 82/92. Score 0.0843054082715. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 9 eligible of 18 units. Score 0.0566137566138. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28979, 28980. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28979

turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28978](#phase-28978) · Follow [28981](#phase-28981)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0119584454779 | 68 | Reference 0.069192033, candidate 0.081150478; minimum fitted bin 10. |
| Odd to even Log | fail | -0.0391080853165 | 68 | Reference 0.26891299, candidate 0.30802108; minimum fitted bin 10. |
| Even to odd Brier | pass | 0.00198709227281 | 65 | Reference 0.084273155, candidate 0.082286063; minimum fitted bin 14. |
| Even to odd Log | pass | 0.00891008179613 | 65 | Reference 0.31109732, candidate 0.30218724; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.069192033, candidate 0.081150478; minimum fitted bin 10. Score -0.0119584454779. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.31109732, candidate 0.30218724; minimum fitted bin 14. Score 0.00891008179613. |
| Can | Can all four conditions be affirmed? | No. Follow 28981. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28980

turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28978](#phase-28978) · Follow [28982](#phase-28982)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0119924800579 | 68 | Reference 0.069157998, candidate 0.081150478; minimum fitted bin 10. |
| Odd to even Log | fail | -0.040580358233 | 68 | Reference 0.26744072, candidate 0.30802108; minimum fitted bin 10. |
| Even to odd Brier | fail | -0.000198151055294 | 65 | Reference 0.082087912, candidate 0.082286063; minimum fitted bin 14. |
| Even to odd Log | fail | -0.00566035469923 | 65 | Reference 0.29652688, candidate 0.30218724; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.069157998, candidate 0.081150478; minimum fitted bin 10. Score -0.0119924800579. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.29652688, candidate 0.30218724; minimum fitted bin 14. Score -0.00566035469923. |
| Can | Can all four conditions be affirmed? | No. Follow 28982. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28981

turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28979](#phase-28979)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.135609756098 | 25 | 40/41 versus 21/25. |
| 11 versus 01 | pass | 0.0556097560976 | 25 | 40/41 versus 23/25. |
| 11 versus 00 | pass | 0.0708478513357 | 41 | 40/41 versus 38/42. |
| Worst across both unit halves | pass | 0.0314285714286 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 40/41 versus 21/25. Score 0.135609756098. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0314285714286. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28982

turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28980](#phase-28980)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.79763683059e-05 | 68 | Reference 0.068175929, candidate 0.068137953; minimum fitted bin 22. |
| Odd to even Log | pass | 0.000214616208178 | 68 | Reference 0.26212855, candidate 0.26191393; minimum fitted bin 22. |
| Even to odd Brier | fail | -3.03911052171e-06 | 65 | Reference 0.083500408, candidate 0.083503447; minimum fitted bin 20. |
| Even to odd Log | fail | -1.81592308456e-05 | 65 | Reference 0.305891, candidate 0.30590916; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.068175929, candidate 0.068137953; minimum fitted bin 22. Score 3.79763683059e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.305891, candidate 0.30590916; minimum fitted bin 20. Score -1.81592308456e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28983

turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28984](#phase-28984) / [28985](#phase-28985)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0516967126193 | 41 | 1/41 versus 7/92. |
| Odd units | fail | -0.0612244897959 | 16 | 0/16 versus 3/49. |
| Even units | fail | -0.053023255814 | 25 | 1/25 versus 4/43. |
| Equal-unit matched difference | fail | -0.0566137566138 | 9 | 9 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/41 versus 7/92. Score -0.0516967126193. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 18 units. Score -0.0566137566138. |
| Can | Can all four conditions be affirmed? | No. Follow 28984, 28985. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28984

turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28983](#phase-28983) · Follow [28986](#phase-28986)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00499991876602 | 68 | Reference 0.068984986, candidate 0.073984905; minimum fitted bin 10. |
| Odd to even Log | fail | -0.0224841616347 | 68 | Reference 0.2706922, candidate 0.29317636; minimum fitted bin 10. |
| Even to odd Brier | pass | 0.000228850514565 | 65 | Reference 0.044712716, candidate 0.044483865; minimum fitted bin 14. |
| Even to odd Log | pass | 0.00391635499647 | 65 | Reference 0.19271504, candidate 0.18879869; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.068984986, candidate 0.073984905; minimum fitted bin 10. Score -0.00499991876602. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19271504, candidate 0.18879869; minimum fitted bin 14. Score 0.00391635499647. |
| Can | Can all four conditions be affirmed? | No. Follow 28986. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28985

turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28983](#phase-28983) · Follow [28987](#phase-28987)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00456897568235 | 68 | Reference 0.069415929, candidate 0.073984905; minimum fitted bin 10. |
| Odd to even Log | fail | -0.00260864432766 | 68 | Reference 0.29056772, candidate 0.29317636; minimum fitted bin 10. |
| Even to odd Brier | pass | 0.000680969823827 | 65 | Reference 0.045164835, candidate 0.044483865; minimum fitted bin 14. |
| Even to odd Log | pass | 0.00106082877784 | 65 | Reference 0.18985952, candidate 0.18879869; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.069415929, candidate 0.073984905; minimum fitted bin 10. Score -0.00456897568235. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.18985952, candidate 0.18879869; minimum fitted bin 14. Score 0.00106082877784. |
| Can | Can all four conditions be affirmed? | No. Follow 28987. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28986

turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28984](#phase-28984)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.135609756098 | 25 | 1/41 versus 4/25. |
| 11 versus 01 | fail | -0.0156097560976 | 25 | 1/41 versus 1/25. |
| 11 versus 00 | fail | -0.0232288037166 | 41 | 1/41 versus 2/42. |
| Worst across both unit halves | fail | -0.222222222222 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/41 versus 4/25. Score -0.135609756098. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.222222222222. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28987

turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28985](#phase-28985)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -4.95047048409e-05 | 68 | Reference 0.068289099, candidate 0.068338604; minimum fitted bin 22. |
| Odd to even Log | fail | -0.000604002523859 | 68 | Reference 0.26468686, candidate 0.26529086; minimum fitted bin 22. |
| Even to odd Brier | pass | 5.93633198918e-06 | 65 | Reference 0.04526411, candidate 0.045258173; minimum fitted bin 20. |
| Even to odd Log | pass | 3.90995888628e-05 | 65 | Reference 0.19667397, candidate 0.19663487; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.068289099, candidate 0.068338604; minimum fitted bin 22. Score -4.95047048409e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19667397, candidate 0.19663487; minimum fitted bin 20. Score 3.90995888628e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28988

turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28989](#phase-28989) / [28990](#phase-28990)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0326086956522 | 41 | 0/41 versus 3/92. |
| Odd units | fail | -0.0612244897959 | 16 | 0/16 versus 3/49. |
| Even units | fail | 0 | 25 | 0/25 versus 0/43. |
| Equal-unit matched difference | fail | 0 | 9 | 9 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/41 versus 3/92. Score -0.0326086956522. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28989, 28990. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28989

turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28988](#phase-28988) · Follow [28991](#phase-28991)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00475437768632 | 68 | Reference 0.0029503548, candidate 0.0077047325; minimum fitted bin 10. |
| Odd to even Log | fail | -0.0189624661445 | 68 | Reference 0.054422271, candidate 0.073384737; minimum fitted bin 10. |
| Even to odd Brier | pass | 0.000616780045351 | 65 | Reference 0.045039246, candidate 0.044422466; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0161740712296 | 65 | Reference 0.20980904, candidate 0.19363497; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0029503548, candidate 0.0077047325; minimum fitted bin 10. Score -0.00475437768632. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19363497; minimum fitted bin 14. Score 0.0161740712296. |
| Can | Can all four conditions be affirmed? | No. Follow 28991. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28990

turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28988](#phase-28988) · Follow [28992](#phase-28992)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00465612890127 | 68 | Reference 0.0030486036, candidate 0.0077047325; minimum fitted bin 10. |
| Odd to even Log | fail | -0.0180844378165 | 68 | Reference 0.055300299, candidate 0.073384737; minimum fitted bin 10. |
| Even to odd Brier | pass | 0.000616780045351 | 65 | Reference 0.045039246, candidate 0.044422466; minimum fitted bin 14. |
| Even to odd Log | pass | 0.0161740712296 | 65 | Reference 0.20980904, candidate 0.19363497; minimum fitted bin 14. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0030486036, candidate 0.0077047325; minimum fitted bin 10. Score -0.00465612890127. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19363497; minimum fitted bin 14. Score 0.0161740712296. |
| Can | Can all four conditions be affirmed? | No. Follow 28992. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28991

turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28989](#phase-28989)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 25 | 0/41 versus 0/25. |
| 11 versus 01 | fail | -0.04 | 25 | 0/41 versus 1/25. |
| 11 versus 00 | fail | -0.047619047619 | 41 | 0/41 versus 2/42. |
| Worst across both unit halves | fail | -0.0909090909091 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/41 versus 0/25. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0909090909091. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28992

turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28990](#phase-28990)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000102610459953 | 68 | Reference 0.0028077186, candidate 0.0027051082; minimum fitted bin 22. |
| Odd to even Log | pass | 0.00122149747262 | 68 | Reference 0.05244764, candidate 0.051226143; minimum fitted bin 22. |
| Even to odd Brier | pass | 2.13961965372e-06 | 65 | Reference 0.045457568, candidate 0.045455428; minimum fitted bin 20. |
| Even to odd Log | fail | -4.52091996215e-05 | 65 | Reference 0.22857645, candidate 0.22862166; minimum fitted bin 20. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [O1_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Pass. Reference 0.0028077186, candidate 0.0027051082; minimum fitted bin 22. Score 0.000102610459953. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22857645, candidate 0.22862166; minimum fitted bin 20. Score -4.52091996215e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28993

turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28994](#phase-28994) / [28995](#phase-28995)

**Conclusion** · Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.044462629569 | 39 | 37/39 versus 85/94. |
| Odd units | pass | 0.115384615385 | 13 | 13/13 versus 46/52. |
| Even units | fail | -0.00549450549451 | 26 | 24/26 versus 39/42. |
| Equal-unit matched difference | pass | 0.0571428571429 | 7 | 7 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Pass. 37/39 versus 85/94. Score 0.044462629569. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 7 eligible of 18 units. Score 0.0571428571429. |
| Can | Can all four conditions be affirmed? | No. Follow 28994, 28995. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 28994

turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28993](#phase-28993) · Follow [28996](#phase-28996)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00222247079709 | 68 | Reference 0.069192033, candidate 0.071414503; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0104425950428 | 68 | Reference 0.26891299, candidate 0.27935559; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00586217221932 | 65 | Reference 0.084273155, candidate 0.090135328; minimum fitted bin 17. |
| Even to odd Log | fail | -0.0500177388503 | 65 | Reference 0.31109732, candidate 0.36111506; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.069192033, candidate 0.071414503; minimum fitted bin 13. Score -0.00222247079709. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.31109732, candidate 0.36111506; minimum fitted bin 17. Score -0.0500177388503. |
| Can | Can all four conditions be affirmed? | No. Follow 28996. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28995

turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28993](#phase-28993) · Follow [28997](#phase-28997)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000496096367784 | 68 | Reference 0.070918407, candidate 0.071414503; minimum fitted bin 13. |
| Odd to even Log | fail | -0.00261812150752 | 68 | Reference 0.27673746, candidate 0.27935559; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00277269027269 | 65 | Reference 0.087362637, candidate 0.090135328; minimum fitted bin 17. |
| Even to odd Log | fail | -0.02789798938 | 65 | Reference 0.33321707, candidate 0.36111506; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.070918407, candidate 0.071414503; minimum fitted bin 13. Score -0.000496096367784. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.33321707, candidate 0.36111506; minimum fitted bin 17. Score -0.02789798938. |
| Can | Can all four conditions be affirmed? | No. Follow 28997. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28996

turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28994](#phase-28994)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0598290598291 | 27 | 37/39 versus 24/27. |
| 11 versus 01 | pass | 0.0598290598291 | 27 | 37/39 versus 24/27. |
| 11 versus 00 | pass | 0.0237179487179 | 39 | 37/39 versus 37/40. |
| Worst across both unit halves | fail | -0.0769230769231 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 37/39 versus 24/27. Score 0.0598290598291. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28997

turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28995](#phase-28995)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.71236696623e-05 | 68 | Reference 0.069301274, candidate 0.06928415; minimum fitted bin 19. |
| Odd to even Log | pass | 8.64099568661e-05 | 68 | Reference 0.26942819, candidate 0.26934178; minimum fitted bin 19. |
| Even to odd Brier | fail | -1.23087618195e-06 | 65 | Reference 0.083826664, candidate 0.083827895; minimum fitted bin 17. |
| Even to odd Log | fail | -8.04699150242e-06 | 65 | Reference 0.3080849, candidate 0.30809294; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.069301274, candidate 0.06928415; minimum fitted bin 19. Score 1.71236696623e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.3080849, candidate 0.30809294; minimum fitted bin 17. Score -8.04699150242e-06. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28998

turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28999](#phase-28999) / [29000](#phase-29000)

**Conclusion** · Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.012547735952 | 39 | 2/39 versus 6/94. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | pass | 0.00549450549451 | 26 | 2/26 versus 3/42. |
| Equal-unit matched difference | fail | -0.0571428571429 | 7 | 7 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Fail. 2/39 versus 6/94. Score -0.012547735952. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 7 eligible of 18 units. Score -0.0571428571429. |
| Can | Can all four conditions be affirmed? | No. Follow 28999, 29000. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28999

turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28998](#phase-28998) · Follow [29001](#phase-29001)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000217632171998 | 68 | Reference 0.068984986, candidate 0.069202619; minimum fitted bin 13. |
| Odd to even Log | fail | -0.000800738233815 | 68 | Reference 0.2706922, candidate 0.27149294; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00183286819001 | 65 | Reference 0.044712716, candidate 0.046545584; minimum fitted bin 17. |
| Even to odd Log | fail | -0.00430702943365 | 65 | Reference 0.19271504, candidate 0.19702207; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.068984986, candidate 0.069202619; minimum fitted bin 13. Score -0.000217632171998. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19271504, candidate 0.19702207; minimum fitted bin 17. Score -0.00430702943365. |
| Can | Can all four conditions be affirmed? | No. Follow 29001. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29000

turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28998](#phase-28998) · Follow [29002](#phase-29002)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000714935969741 | 68 | Reference 0.068487683, candidate 0.069202619; minimum fitted bin 13. |
| Odd to even Log | fail | -0.00515990679818 | 68 | Reference 0.26633303, candidate 0.27149294; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00138074888075 | 65 | Reference 0.045164835, candidate 0.046545584; minimum fitted bin 17. |
| Even to odd Log | fail | -0.00716255565228 | 65 | Reference 0.18985952, candidate 0.19702207; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.068487683, candidate 0.069202619; minimum fitted bin 13. Score -0.000714935969741. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.18985952, candidate 0.19702207; minimum fitted bin 17. Score -0.00716255565228. |
| Can | Can all four conditions be affirmed? | No. Follow 29002. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29001

turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28999](#phase-28999)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0598290598291 | 27 | 2/39 versus 3/27. |
| 11 versus 01 | pass | 0.0512820512821 | 27 | 2/39 versus 0/27. |
| 11 versus 00 | fail | -0.0237179487179 | 39 | 2/39 versus 3/40. |
| Worst across both unit halves | fail | -0.166666666667 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 2/39 versus 3/27. Score -0.0598290598291. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.166666666667. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 29002

turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29000](#phase-29000)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.36825874067e-06 | 68 | Reference 0.068518131, candidate 0.068516762; minimum fitted bin 19. |
| Odd to even Log | pass | 1.14524700033e-05 | 68 | Reference 0.26618488, candidate 0.26617342; minimum fitted bin 19. |
| Even to odd Brier | pass | 1.71317056166e-06 | 65 | Reference 0.045345831, candidate 0.045344118; minimum fitted bin 17. |
| Even to odd Log | pass | 1.12705566114e-05 | 65 | Reference 0.19728637, candidate 0.1972751; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.068518131, candidate 0.068516762; minimum fitted bin 19. Score 1.36825874067e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19728637, candidate 0.1972751; minimum fitted bin 17. Score 1.12705566114e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29003

turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29004](#phase-29004) / [29005](#phase-29005)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.031914893617 | 39 | 0/39 versus 3/94. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | fail | 0 | 26 | 0/26 versus 0/42. |
| Equal-unit matched difference | fail | 0 | 7 | 7 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 3/94. Score -0.031914893617. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 7 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 29004, 29005. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29004

turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29003](#phase-29003) · Follow [29006](#phase-29006)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00485437128908 | 68 | Reference 0.0029503548, candidate 0.0078047261; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0242669084505 | 68 | Reference 0.054422271, candidate 0.078689179; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000677897939803 | 65 | Reference 0.045039246, candidate 0.044361349; minimum fitted bin 17. |
| Even to odd Log | pass | 0.0175451732442 | 65 | Reference 0.20980904, candidate 0.19226386; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0029503548, candidate 0.0078047261; minimum fitted bin 13. Score -0.00485437128908. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19226386; minimum fitted bin 17. Score 0.0175451732442. |
| Can | Can all four conditions be affirmed? | No. Follow 29006. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29005

turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29003](#phase-29003) · Follow [29007](#phase-29007)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000611972863178 | 68 | Reference 0.0071927532, candidate 0.0078047261; minimum fitted bin 13. |
| Odd to even Log | fail | -0.00234475309823 | 68 | Reference 0.076344426, candidate 0.078689179; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000677897939803 | 65 | Reference 0.045039246, candidate 0.044361349; minimum fitted bin 17. |
| Even to odd Log | pass | 0.0175451732442 | 65 | Reference 0.20980904, candidate 0.19226386; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0071927532, candidate 0.0078047261; minimum fitted bin 13. Score -0.000611972863178. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19226386; minimum fitted bin 17. Score 0.0175451732442. |
| Can | Can all four conditions be affirmed? | No. Follow 29007. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29006

turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29004](#phase-29004)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 27 | 0/39 versus 0/27. |
| 11 versus 01 | fail | -0.111111111111 | 27 | 0/39 versus 3/27. |
| 11 versus 00 | fail | 0 | 39 | 0/39 versus 0/40. |
| Worst across both unit halves | fail | -0.2 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 0/27. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.2. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29007

turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29005](#phase-29005)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.74021889946e-05 | 68 | Reference 0.0034405715, candidate 0.0034131693; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000229408464352 | 68 | Reference 0.060194309, candidate 0.059964901; minimum fitted bin 19. |
| Even to odd Brier | pass | 5.99319300284e-06 | 65 | Reference 0.04548656, candidate 0.045480567; minimum fitted bin 17. |
| Even to odd Log | pass | 8.6749232404e-05 | 65 | Reference 0.23005691, candidate 0.22997016; minimum fitted bin 17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.0034405715, candidate 0.0034131693; minimum fitted bin 19. Score 2.74021889946e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.23005691, candidate 0.22997016; minimum fitted bin 17. Score 8.6749232404e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29008

turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29009](#phase-29009) / [29010](#phase-29010)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.044462629569 | 39 | 37/39 versus 85/94. |
| Odd units | pass | 0.0016835016835 | 11 | 10/11 versus 49/54. |
| Even units | pass | 0.0642857142857 | 28 | 27/28 versus 36/40. |
| Equal-unit matched difference | pass | 0.0291666666667 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 37/39 versus 85/94. Score 0.044462629569. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 18 units. Score 0.0291666666667. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29009, 29010. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29009

turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29008](#phase-29008) · Follow [29011](#phase-29011)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00257066370213 | 68 | Reference 0.069192033, candidate 0.071762696; minimum fitted bin 15. |
| Odd to even Log | fail | -0.0117813115531 | 68 | Reference 0.26891299, candidate 0.2806943; minimum fitted bin 15. |
| Even to odd Brier | fail | -0.0154597505669 | 65 | Reference 0.084273155, candidate 0.099732906; minimum fitted bin 11. |
| Even to odd Log | fail | -0.0678432757565 | 65 | Reference 0.31109732, candidate 0.3789406; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.069192033, candidate 0.071762696; minimum fitted bin 15. Score -0.00257066370213. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.31109732, candidate 0.3789406; minimum fitted bin 11. Score -0.0678432757565. |
| Can | Can all four conditions be affirmed? | No. Follow 29011. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29010

turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29008](#phase-29008) · Follow [29012](#phase-29012)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00246386976681 | 68 | Reference 0.069298826, candidate 0.071762696; minimum fitted bin 15. |
| Odd to even Log | fail | -0.0112106470886 | 68 | Reference 0.26948366, candidate 0.2806943; minimum fitted bin 15. |
| Even to odd Brier | fail | -0.00646759986046 | 65 | Reference 0.093265306, candidate 0.099732906; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0143755982945 | 65 | Reference 0.39331619, candidate 0.3789406; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.069298826, candidate 0.071762696; minimum fitted bin 15. Score -0.00246386976681. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.39331619, candidate 0.3789406; minimum fitted bin 11. Score 0.0143755982945. |
| Can | Can all four conditions be affirmed? | No. Follow 29012. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29011

turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29009](#phase-29009)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0598290598291 | 27 | 37/39 versus 24/27. |
| 11 versus 01 | pass | 0.022792022792 | 27 | 37/39 versus 25/27. |
| 11 versus 00 | pass | 0.0487179487179 | 39 | 37/39 versus 36/40. |
| Worst across both unit halves | fail | -0.0357142857143 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 37/39 versus 24/27. Score 0.0598290598291. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0357142857143. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29012

turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29010](#phase-29010)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.86452963023e-05 | 68 | Reference 0.070488294, candidate 0.070419649; minimum fitted bin 17. |
| Odd to even Log | pass | 0.000328364680058 | 68 | Reference 0.27552347, candidate 0.27519511; minimum fitted bin 17. |
| Even to odd Brier | fail | -6.78678021679e-05 | 65 | Reference 0.084448842, candidate 0.08451671; minimum fitted bin 23. |
| Even to odd Log | fail | -0.000839970443752 | 65 | Reference 0.31292706, candidate 0.31376704; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.070488294, candidate 0.070419649; minimum fitted bin 17. Score 6.86452963023e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.31292706, candidate 0.31376704; minimum fitted bin 23. Score -0.000839970443752. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29013

turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29014](#phase-29014) / [29015](#phase-29015)

**Conclusion** · Passed: Odd units. Failed: Pooled rate difference, Even units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.012547735952 | 39 | 2/39 versus 6/94. |
| Odd units | pass | 0.0538720538721 | 11 | 1/11 versus 2/54. |
| Even units | fail | -0.0642857142857 | 28 | 1/28 versus 4/40. |
| Equal-unit matched difference | fail | -0.0291666666667 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd units. Failed: Pooled rate difference, Even units, Equal-unit matched difference. Fail. 2/39 versus 6/94. Score -0.012547735952. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score -0.0291666666667. |
| Can | Can all four conditions be affirmed? | No. Follow 29014, 29015. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 29014

turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29013](#phase-29013) · Follow [29016](#phase-29016)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00144335627261 | 68 | Reference 0.068984986, candidate 0.06754163; minimum fitted bin 15. |
| Odd to even Log | pass | 0.0133746527743 | 68 | Reference 0.2706922, candidate 0.25731755; minimum fitted bin 15. |
| Even to odd Brier | fail | -0.0146355747427 | 65 | Reference 0.044712716, candidate 0.059348291; minimum fitted bin 11. |
| Even to odd Log | fail | -0.0566447747914 | 65 | Reference 0.19271504, candidate 0.24935982; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.068984986, candidate 0.06754163; minimum fitted bin 15. Score 0.00144335627261. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.19271504, candidate 0.24935982; minimum fitted bin 11. Score -0.0566447747914. |
| Can | Can all four conditions be affirmed? | No. Follow 29016. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29015

turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29013](#phase-29013) · Follow [29017](#phase-29017)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000656285856734 | 68 | Reference 0.066885344, candidate 0.06754163; minimum fitted bin 15. |
| Odd to even Log | fail | -0.00556978467801 | 68 | Reference 0.25174776, candidate 0.25731755; minimum fitted bin 15. |
| Even to odd Brier | fail | -0.0065225449154 | 65 | Reference 0.052825746, candidate 0.059348291; minimum fitted bin 11. |
| Even to odd Log | fail | -0.0121644716314 | 65 | Reference 0.23719535, candidate 0.24935982; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.066885344, candidate 0.06754163; minimum fitted bin 15. Score -0.000656285856734. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.23719535, candidate 0.24935982; minimum fitted bin 11. Score -0.0121644716314. |
| Can | Can all four conditions be affirmed? | No. Follow 29017. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29016

turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29014](#phase-29014)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0598290598291 | 27 | 2/39 versus 3/27. |
| 11 versus 01 | pass | 0.0512820512821 | 27 | 2/39 versus 0/27. |
| 11 versus 00 | fail | -0.0237179487179 | 39 | 2/39 versus 3/40. |
| Worst across both unit halves | fail | -0.118131868132 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 2/39 versus 3/27. Score -0.0598290598291. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.118131868132. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 29017

turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29015](#phase-29015)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.1615744274e-05 | 68 | Reference 0.069109694, candidate 0.069078078; minimum fitted bin 17. |
| Odd to even Log | pass | 0.000249470885636 | 68 | Reference 0.2714716, candidate 0.27122213; minimum fitted bin 17. |
| Even to odd Brier | pass | 1.48646698298e-05 | 65 | Reference 0.04749232, candidate 0.047477456; minimum fitted bin 23. |
| Even to odd Log | fail | -0.000377004178052 | 65 | Reference 0.21133059, candidate 0.2117076; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Pass. Reference 0.069109694, candidate 0.069078078; minimum fitted bin 17. Score 3.1615744274e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.21133059, candidate 0.2117076; minimum fitted bin 23. Score -0.000377004178052. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29018

turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29019](#phase-29019) / [29020](#phase-29020)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.031914893617 | 39 | 0/39 versus 3/94. |
| Odd units | fail | -0.0555555555556 | 11 | 0/11 versus 3/54. |
| Even units | fail | 0 | 28 | 0/28 versus 0/40. |
| Equal-unit matched difference | fail | 0 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 3/94. Score -0.031914893617. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 29019, 29020. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29019

turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29018](#phase-29018) · Follow [29021](#phase-29021)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00275239504585 | 68 | Reference 0.0029503548, candidate 0.0057027498; minimum fitted bin 15. |
| Odd to even Log | fail | -0.0208031449969 | 68 | Reference 0.054422271, candidate 0.075225416; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00107557125414 | 65 | Reference 0.045039246, candidate 0.043963675; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0234507671591 | 65 | Reference 0.20980904, candidate 0.18635827; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0029503548, candidate 0.0057027498; minimum fitted bin 15. Score -0.00275239504585. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18635827; minimum fitted bin 11. Score 0.0234507671591. |
| Can | Can all four conditions be affirmed? | No. Follow 29021. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29020

turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29018](#phase-29018) · Follow [29022](#phase-29022)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00141374439786 | 68 | Reference 0.0042890054, candidate 0.0057027498; minimum fitted bin 15. |
| Odd to even Log | fail | -0.009314706949 | 68 | Reference 0.065910709, candidate 0.075225416; minimum fitted bin 15. |
| Even to odd Brier | pass | 0.00107557125414 | 65 | Reference 0.045039246, candidate 0.043963675; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0234507671591 | 65 | Reference 0.20980904, candidate 0.18635827; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0042890054, candidate 0.0057027498; minimum fitted bin 15. Score -0.00141374439786. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18635827; minimum fitted bin 11. Score 0.0234507671591. |
| Can | Can all four conditions be affirmed? | No. Follow 29022. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29021

turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29019](#phase-29019)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 27 | 0/39 versus 0/27. |
| 11 versus 01 | fail | -0.0740740740741 | 27 | 0/39 versus 2/27. |
| 11 versus 00 | fail | -0.025 | 39 | 0/39 versus 1/40. |
| Worst across both unit halves | fail | -0.125 | 11 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/39 versus 0/27. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.125. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29022

turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29020](#phase-29020)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.54145840926e-05 | 68 | Reference 0.0037062596, candidate 0.003650845; minimum fitted bin 17. |
| Odd to even Log | pass | 0.000438981713238 | 68 | Reference 0.06227534, candidate 0.061836358; minimum fitted bin 17. |
| Even to odd Brier | fail | -4.04010158506e-06 | 65 | Reference 0.045413935, candidate 0.045417975; minimum fitted bin 23. |
| Even to odd Log | fail | -0.000280435285431 | 65 | Reference 0.22641237, candidate 0.22669281; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0037062596, candidate 0.003650845; minimum fitted bin 17. Score 5.54145840926e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22641237, candidate 0.22669281; minimum fitted bin 23. Score -0.000280435285431. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
