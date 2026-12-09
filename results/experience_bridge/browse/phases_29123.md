# Ion hydration and experience · individual phases

## Phase 29123

turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29124](#phase-29124) / [29125](#phase-29125)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0315789473684 | 38 | 0/38 versus 3/95. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | fail | 0 | 25 | 0/25 versus 0/43. |
| Equal-unit matched difference | fail | -0.0454545454545 | 11 | 11 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 3/95. Score -0.0315789473684. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 11 eligible of 18 units. Score -0.0454545454545. |
| Can | Can all four conditions be affirmed? | No. Follow 29124, 29125. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29124

turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29123](#phase-29123) · Follow [29126](#phase-29126)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00245511646386 | 68 | Reference 0.0032451011, candidate 0.0057002176; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0178680557221 | 68 | Reference 0.057056356, candidate 0.074924411; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.00096238177407 | 65 | Reference 0.045039246, candidate 0.044076865; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0221932867888 | 65 | Reference 0.20980904, candidate 0.18761575; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0032451011, candidate 0.0057002176; minimum fitted bin 13. Score -0.00245511646386. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18761575; minimum fitted bin 13. Score 0.0221932867888. |
| Can | Can all four conditions be affirmed? | No. Follow 29126. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29125

turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29123](#phase-29123) · Follow [29127](#phase-29127)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00141121217103 | 68 | Reference 0.0042890054, candidate 0.0057002176; minimum fitted bin 13. |
| Odd to even Log | fail | -0.009013702658 | 68 | Reference 0.065910709, candidate 0.074924411; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.00096238177407 | 65 | Reference 0.045039246, candidate 0.044076865; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0221932867888 | 65 | Reference 0.20980904, candidate 0.18761575; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0042890054, candidate 0.0057002176; minimum fitted bin 13. Score -0.00141121217103. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18761575; minimum fitted bin 13. Score 0.0221932867888. |
| Can | Can all four conditions be affirmed? | No. Follow 29127. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29126

turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29124](#phase-29124)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 28 | 0/38 versus 0/28. |
| 11 versus 01 | fail | -0.0714285714286 | 28 | 0/38 versus 2/28. |
| 11 versus 00 | fail | -0.025641025641 | 38 | 0/38 versus 1/39. |
| Worst across both unit halves | fail | -0.142857142857 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 0/28. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.142857142857. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29127

turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29125](#phase-29125)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.4081083113e-05 | 68 | Reference 0.0033654437, candidate 0.0033413626; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000201605072051 | 68 | Reference 0.059512974, candidate 0.059311369; minimum fitted bin 19. |
| Even to odd Brier | fail | -1.68678239747e-06 | 65 | Reference 0.045434669, candidate 0.045436356; minimum fitted bin 21. |
| Even to odd Log | fail | -0.000180803058073 | 65 | Reference 0.22750933, candidate 0.22769013; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0033654437, candidate 0.0033413626; minimum fitted bin 19. Score 2.4081083113e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.22750933, candidate 0.22769013; minimum fitted bin 21. Score -0.000180803058073. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29128

turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29129](#phase-29129) / [29130](#phase-29130)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0843054082715 | 41 | 40/41 versus 82/92. |
| Odd units | pass | 0.0333333333333 | 15 | 14/15 versus 45/50. |
| Even units | pass | 0.119047619048 | 26 | 26/26 versus 37/42. |
| Equal-unit matched difference | pass | 0.122619047619 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 40/41 versus 82/92. Score 0.0843054082715. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 18 units. Score 0.122619047619. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29129, 29130. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29129

turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29128](#phase-29128) · Follow [29131](#phase-29131)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000670261941033 | 68 | Reference 0.069157998, candidate 0.06982826; minimum fitted bin 12. |
| Odd to even Log | fail | -0.00173177370088 | 68 | Reference 0.26744072, candidate 0.26917249; minimum fitted bin 12. |
| Even to odd Brier | fail | -0.00358917124542 | 65 | Reference 0.082087912, candidate 0.085677083; minimum fitted bin 11. |
| Even to odd Log | fail | -0.0269406895149 | 65 | Reference 0.29652688, candidate 0.32346757; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.069157998, candidate 0.06982826; minimum fitted bin 12. Score -0.000670261941033. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.29652688, candidate 0.32346757; minimum fitted bin 11. Score -0.0269406895149. |
| Can | Can all four conditions be affirmed? | No. Follow 29131. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29130

turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29128](#phase-29128) · Follow [29132](#phase-29132)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00109014706829 | 68 | Reference 0.070918407, candidate 0.06982826; minimum fitted bin 12. |
| Odd to even Log | pass | 0.00756497275097 | 68 | Reference 0.27673746, candidate 0.26917249; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.0016855540293 | 65 | Reference 0.087362637, candidate 0.085677083; minimum fitted bin 11. |
| Even to odd Log | pass | 0.00974949645086 | 65 | Reference 0.33321707, candidate 0.32346757; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.070918407, candidate 0.06982826; minimum fitted bin 12. Score 0.00109014706829. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.33321707, candidate 0.32346757; minimum fitted bin 11. Score 0.00974949645086. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29132. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29131

turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29129](#phase-29129)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0556097560976 | 25 | 40/41 versus 23/25. |
| 11 versus 01 | pass | 0.135609756098 | 25 | 40/41 versus 21/25. |
| 11 versus 00 | pass | 0.0708478513357 | 41 | 40/41 versus 38/42. |
| Worst across both unit halves | fail | -0.0666666666667 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 40/41 versus 23/25. Score 0.0556097560976. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0666666666667. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29132

turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29130](#phase-29130)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.83871329936e-05 | 68 | Reference 0.068326834, candidate 0.068308447; minimum fitted bin 20. |
| Odd to even Log | pass | 0.000114424288295 | 68 | Reference 0.26391386, candidate 0.26379943; minimum fitted bin 20. |
| Even to odd Brier | fail | -5.20309037239e-05 | 65 | Reference 0.083993432, candidate 0.084045463; minimum fitted bin 23. |
| Even to odd Log | fail | -0.000608223518212 | 65 | Reference 0.30964222, candidate 0.31025045; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.068326834, candidate 0.068308447; minimum fitted bin 20. Score 1.83871329936e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.30964222, candidate 0.31025045; minimum fitted bin 23. Score -0.000608223518212. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29133

turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29134](#phase-29134) / [29135](#phase-29135)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0869565217391 | 41 | 0/41 versus 8/92. |
| Odd units | fail | -0.06 | 15 | 0/15 versus 3/50. |
| Even units | fail | -0.119047619048 | 26 | 0/26 versus 5/42. |
| Equal-unit matched difference | fail | -0.172619047619 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/41 versus 8/92. Score -0.0869565217391. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score -0.172619047619. |
| Can | Can all four conditions be affirmed? | No. Follow 29134, 29135. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29134

turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29133](#phase-29133) · Follow [29136](#phase-29136)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00075381652599 | 68 | Reference 0.069415929, candidate 0.068662113; minimum fitted bin 12. |
| Odd to even Log | pass | 0.0184858616535 | 68 | Reference 0.29056772, candidate 0.27208185; minimum fitted bin 12. |
| Even to odd Brier | fail | -0.00269173534799 | 65 | Reference 0.045164835, candidate 0.047856571; minimum fitted bin 11. |
| Even to odd Log | fail | -0.014500858816 | 65 | Reference 0.18985952, candidate 0.20436037; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.069415929, candidate 0.068662113; minimum fitted bin 12. Score 0.00075381652599. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.18985952, candidate 0.20436037; minimum fitted bin 11. Score -0.014500858816. |
| Can | Can all four conditions be affirmed? | No. Follow 29136. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29135

turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29133](#phase-29133) · Follow [29137](#phase-29137)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000174430355421 | 68 | Reference 0.068487683, candidate 0.068662113; minimum fitted bin 12. |
| Odd to even Log | fail | -0.0057488242179 | 68 | Reference 0.26633303, candidate 0.27208185; minimum fitted bin 12. |
| Even to odd Brier | fail | -0.00269173534799 | 65 | Reference 0.045164835, candidate 0.047856571; minimum fitted bin 11. |
| Even to odd Log | fail | -0.014500858816 | 65 | Reference 0.18985952, candidate 0.20436037; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.068487683, candidate 0.068662113; minimum fitted bin 12. Score -0.000174430355421. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.18985952, candidate 0.20436037; minimum fitted bin 11. Score -0.014500858816. |
| Can | Can all four conditions be affirmed? | No. Follow 29137. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29136

turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29134](#phase-29134)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.08 | 25 | 0/41 versus 2/25. |
| 11 versus 01 | fail | -0.08 | 25 | 0/41 versus 2/25. |
| 11 versus 00 | fail | -0.0952380952381 | 41 | 0/41 versus 4/42. |
| Worst across both unit halves | fail | -0.166666666667 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/41 versus 2/25. Score -0.08. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.166666666667. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29137

turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29135](#phase-29135)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -3.95863788457e-05 | 68 | Reference 0.068315852, candidate 0.068355438; minimum fitted bin 20. |
| Odd to even Log | fail | -0.000472185040932 | 68 | Reference 0.26479857, candidate 0.26527076; minimum fitted bin 20. |
| Even to odd Brier | pass | 0.000142579145645 | 65 | Reference 0.045517958, candidate 0.045375379; minimum fitted bin 23. |
| Even to odd Log | pass | 0.00122723245965 | 65 | Reference 0.19669997, candidate 0.19547274; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.068315852, candidate 0.068355438; minimum fitted bin 20. Score -3.95863788457e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19669997, candidate 0.19547274; minimum fitted bin 23. Score 0.00122723245965. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29138

turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29139](#phase-29139) / [29140](#phase-29140)

**Conclusion** · Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.00265111346766 | 41 | 1/41 versus 2/92. |
| Odd units | pass | 0.0266666666667 | 15 | 1/15 versus 2/50. |
| Even units | fail | 0 | 26 | 0/26 versus 0/42. |
| Equal-unit matched difference | pass | 0.05 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Pass. 1/41 versus 2/92. Score 0.00265111346766. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 18 units. Score 0.05. |
| Can | Can all four conditions be affirmed? | No. Follow 29139, 29140. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29139

turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29138](#phase-29138) · Follow [29141](#phase-29141)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00381927239334 | 68 | Reference 0.0030486036, candidate 0.0068678759; minimum fitted bin 12. |
| Odd to even Log | fail | -0.0172352598267 | 68 | Reference 0.055300299, candidate 0.072535559; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00113566740799 | 65 | Reference 0.045039246, candidate 0.043903579; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0244433612462 | 65 | Reference 0.20980904, candidate 0.18536568; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0030486036, candidate 0.0068678759; minimum fitted bin 12. Score -0.00381927239334. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18536568; minimum fitted bin 11. Score 0.0244433612462. |
| Can | Can all four conditions be affirmed? | No. Follow 29141. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29140

turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29138](#phase-29138) · Follow [29142](#phase-29142)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000324877247504 | 68 | Reference 0.0071927532, candidate 0.0068678759; minimum fitted bin 12. |
| Odd to even Log | pass | 0.00380886719762 | 68 | Reference 0.076344426, candidate 0.072535559; minimum fitted bin 12. |
| Even to odd Brier | pass | 0.00113566740799 | 65 | Reference 0.045039246, candidate 0.043903579; minimum fitted bin 11. |
| Even to odd Log | pass | 0.0244433612462 | 65 | Reference 0.20980904, candidate 0.18536568; minimum fitted bin 11. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.0071927532, candidate 0.0068678759; minimum fitted bin 12. Score 0.000324877247504. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.18536568; minimum fitted bin 11. Score 0.0244433612462. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29142. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29141

turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29139](#phase-29139)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0243902439024 | 25 | 1/41 versus 0/25. |
| 11 versus 01 | fail | -0.0556097560976 | 25 | 1/41 versus 2/25. |
| 11 versus 00 | pass | 0.0243902439024 | 41 | 1/41 versus 0/42. |
| Worst across both unit halves | fail | -0.0871794871795 | 12 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 1/41 versus 0/25. Score 0.0243902439024. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0871794871795. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29142

turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29140](#phase-29140)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.10800626614e-05 | 68 | Reference 0.0034066265, candidate 0.0033855465; minimum fitted bin 20. |
| Odd to even Log | pass | 0.000181167568703 | 68 | Reference 0.059983665, candidate 0.059802497; minimum fitted bin 20. |
| Even to odd Brier | fail | -2.65118483115e-05 | 65 | Reference 0.045267728, candidate 0.04529424; minimum fitted bin 23. |
| Even to odd Log | fail | -0.00106749353156 | 65 | Reference 0.21990261, candidate 0.2209701; minimum fitted bin 23. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0034066265, candidate 0.0033855465; minimum fitted bin 20. Score 2.10800626614e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.21990261, candidate 0.2209701; minimum fitted bin 23. Score -0.00106749353156. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29143

turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29144](#phase-29144) / [29145](#phase-29145)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0789473684211 | 38 | 37/38 versus 85/95. |
| Odd units | pass | 0.0192307692308 | 13 | 12/13 versus 47/52. |
| Even units | pass | 0.116279069767 | 25 | 25/25 versus 38/43. |
| Equal-unit matched difference | pass | 0.111666666667 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 37/38 versus 85/95. Score 0.0789473684211. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 10 eligible of 18 units. Score 0.111666666667. |
| Can | Can all four conditions be affirmed? | Yes. Follow 29144, 29145. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29144

turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29143](#phase-29143) · Follow [29146](#phase-29146)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00198581376713 | 68 | Reference 0.069157998, candidate 0.071143812; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0151626718282 | 68 | Reference 0.26744072, candidate 0.28260339; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.010963354827 | 65 | Reference 0.082087912, candidate 0.093051267; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0665160234503 | 65 | Reference 0.29652688, candidate 0.36304291; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.069157998, candidate 0.071143812; minimum fitted bin 13. Score -0.00198581376713. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.29652688, candidate 0.36304291; minimum fitted bin 13. Score -0.0665160234503. |
| Can | Can all four conditions be affirmed? | No. Follow 29146. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29145

turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29143](#phase-29143) · Follow [29147](#phase-29147)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00184498525179 | 68 | Reference 0.069298826, candidate 0.071143812; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0131197344471 | 68 | Reference 0.26948366, candidate 0.28260339; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000214039207546 | 65 | Reference 0.093265306, candidate 0.093051267; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0302732870961 | 65 | Reference 0.39331619, candidate 0.36304291; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.069298826, candidate 0.071143812; minimum fitted bin 13. Score -0.00184498525179. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.39331619, candidate 0.36304291; minimum fitted bin 13. Score 0.0302732870961. |
| Can | Can all four conditions be affirmed? | No. Follow 29147. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29146

turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29144](#phase-29144)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0451127819549 | 28 | 37/38 versus 26/28. |
| 11 versus 01 | pass | 0.0808270676692 | 28 | 37/38 versus 25/28. |
| 11 versus 00 | pass | 0.101889338731 | 38 | 37/38 versus 34/39. |
| Worst across both unit halves | fail | -0.0769230769231 | 13 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 37/38 versus 26/28. Score 0.0451127819549. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0769230769231. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29147

turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29145](#phase-29145)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.85419022289e-05 | 68 | Reference 0.067928914, candidate 0.067910372; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000118591112852 | 68 | Reference 0.26168297, candidate 0.26156438; minimum fitted bin 19. |
| Even to odd Brier | fail | -4.90864271831e-05 | 65 | Reference 0.083965575, candidate 0.084014661; minimum fitted bin 21. |
| Even to odd Log | fail | -0.000539839370562 | 65 | Reference 0.30943126, candidate 0.3099711; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.067928914, candidate 0.067910372; minimum fitted bin 19. Score 1.85419022289e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.30943126, candidate 0.3099711; minimum fitted bin 21. Score -0.000539839370562. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29148

turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29149](#phase-29149) / [29150](#phase-29150)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0842105263158 | 38 | 0/38 versus 8/95. |
| Odd units | fail | -0.0576923076923 | 13 | 0/13 versus 3/52. |
| Even units | fail | -0.116279069767 | 25 | 0/25 versus 5/43. |
| Equal-unit matched difference | fail | -0.111666666667 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 8/95. Score -0.0842105263158. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score -0.111666666667. |
| Can | Can all four conditions be affirmed? | No. Follow 29149, 29150. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29149

turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29148](#phase-29148) · Follow [29151](#phase-29151)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00132884045682 | 68 | Reference 0.069415929, candidate 0.068087089; minimum fitted bin 13. |
| Odd to even Log | pass | 0.0250761777626 | 68 | Reference 0.29056772, candidate 0.26549154; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00982449368813 | 65 | Reference 0.045164835, candidate 0.054989329; minimum fitted bin 13. |
| Even to odd Log | fail | -0.0437193840433 | 65 | Reference 0.18985952, candidate 0.2335789; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.069415929, candidate 0.068087089; minimum fitted bin 13. Score 0.00132884045682. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.18985952, candidate 0.2335789; minimum fitted bin 13. Score -0.0437193840433. |
| Can | Can all four conditions be affirmed? | No. Follow 29151. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29150

turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29148](#phase-29148) · Follow [29152](#phase-29152)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00120174475619 | 68 | Reference 0.066885344, candidate 0.068087089; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0137437769968 | 68 | Reference 0.25174776, candidate 0.26549154; minimum fitted bin 13. |
| Even to odd Brier | fail | -0.00216358317008 | 65 | Reference 0.052825746, candidate 0.054989329; minimum fitted bin 13. |
| Even to odd Log | pass | 0.00361644533532 | 65 | Reference 0.23719535, candidate 0.2335789; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.066885344, candidate 0.068087089; minimum fitted bin 13. Score -0.00120174475619. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.23719535, candidate 0.2335789; minimum fitted bin 13. Score 0.00361644533532. |
| Can | Can all four conditions be affirmed? | No. Follow 29152. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29151

turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29149](#phase-29149)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0714285714286 | 28 | 0/38 versus 2/28. |
| 11 versus 01 | fail | -0.0714285714286 | 28 | 0/38 versus 2/28. |
| 11 versus 00 | fail | -0.102564102564 | 38 | 0/38 versus 4/39. |
| Worst across both unit halves | fail | -0.142857142857 | 13 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 0/38 versus 2/28. Score -0.0714285714286. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.142857142857. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29152

turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29150](#phase-29150)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.22854255693e-05 | 68 | Reference 0.067712452, candidate 0.067724738; minimum fitted bin 19. |
| Odd to even Log | fail | -5.28028992799e-05 | 68 | Reference 0.25839001, candidate 0.25844282; minimum fitted bin 19. |
| Even to odd Brier | pass | 0.000120859403355 | 65 | Reference 0.04536595, candidate 0.045245091; minimum fitted bin 21. |
| Even to odd Log | pass | 0.00106289922819 | 65 | Reference 0.19592744, candidate 0.19486454; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.067712452, candidate 0.067724738; minimum fitted bin 19. Score -1.22854255693e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19592744, candidate 0.19486454; minimum fitted bin 21. Score 0.00106289922819. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29153

turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29154](#phase-29154) / [29155](#phase-29155)

**Conclusion** · Passed: Pooled rate difference, Odd units. Failed: Even units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.00526315789474 | 38 | 1/38 versus 2/95. |
| Odd units | pass | 0.0384615384615 | 13 | 1/13 versus 2/52. |
| Even units | fail | 0 | 25 | 0/25 versus 0/43. |
| Equal-unit matched difference | fail | 0 | 10 | 10 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units. Failed: Even units, Equal-unit matched difference. Pass. 1/38 versus 2/95. Score 0.00526315789474. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 10 eligible of 18 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 29154, 29155. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29154

turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29153](#phase-29153) · Follow [29156](#phase-29156)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00230722627887 | 68 | Reference 0.0030486036, candidate 0.0053558298; minimum fitted bin 13. |
| Odd to even Log | fail | -0.0175436921522 | 68 | Reference 0.055300299, candidate 0.072843991; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000609487914683 | 65 | Reference 0.045039246, candidate 0.044429759; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0158571214672 | 65 | Reference 0.20980904, candidate 0.19395192; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0030486036, candidate 0.0053558298; minimum fitted bin 13. Score -0.00230722627887. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19395192; minimum fitted bin 13. Score 0.0158571214672. |
| Can | Can all four conditions be affirmed? | No. Follow 29156. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29155

turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29153](#phase-29153) · Follow [29157](#phase-29157)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00106682441593 | 68 | Reference 0.0042890054, candidate 0.0053558298; minimum fitted bin 13. |
| Odd to even Log | fail | -0.00693328243227 | 68 | Reference 0.065910709, candidate 0.072843991; minimum fitted bin 13. |
| Even to odd Brier | pass | 0.000609487914683 | 65 | Reference 0.045039246, candidate 0.044429759; minimum fitted bin 13. |
| Even to odd Log | pass | 0.0158571214672 | 65 | Reference 0.20980904, candidate 0.19395192; minimum fitted bin 13. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0042890054, candidate 0.0053558298; minimum fitted bin 13. Score -0.00106682441593. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19395192; minimum fitted bin 13. Score 0.0158571214672. |
| Can | Can all four conditions be affirmed? | No. Follow 29157. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29156

turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29154](#phase-29154)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0263157894737 | 28 | 1/38 versus 0/28. |
| 11 versus 01 | fail | -0.0093984962406 | 28 | 1/38 versus 1/28. |
| 11 versus 00 | pass | 0.000674763832659 | 38 | 1/38 versus 1/39. |
| Worst across both unit halves | fail | 0 | 13 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 1/38 versus 0/28. Score 0.0263157894737. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score 0. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29157

turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29155](#phase-29155)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.74021889946e-05 | 68 | Reference 0.0034405715, candidate 0.0034131693; minimum fitted bin 19. |
| Odd to even Log | pass | 0.000229408464352 | 68 | Reference 0.060194309, candidate 0.059964901; minimum fitted bin 19. |
| Even to odd Brier | fail | -3.03530892247e-05 | 65 | Reference 0.045254297, candidate 0.04528465; minimum fitted bin 21. |
| Even to odd Log | fail | -0.00114039918895 | 65 | Reference 0.21966078, candidate 0.22080118; minimum fitted bin 21. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0034405715, candidate 0.0034131693; minimum fitted bin 19. Score 2.74021889946e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.21966078, candidate 0.22080118; minimum fitted bin 21. Score -0.00114039918895. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29158

turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29159](#phase-29159) / [29160](#phase-29160)

**Conclusion** · Passed: Pooled rate difference, Even units, Equal-unit matched difference. Failed: Odd units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0217058222676 | 44 | 41/44 versus 81/89. |
| Odd units | fail | -0.0260047281324 | 18 | 16/18 versus 43/47. |
| Even units | pass | 0.0567765567766 | 26 | 25/26 versus 38/42. |
| Equal-unit matched difference | pass | 0.100198412698 | 12 | 12 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Even units, Equal-unit matched difference. Failed: Odd units. Pass. 41/44 versus 81/89. Score 0.0217058222676. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 12 eligible of 18 units. Score 0.100198412698. |
| Can | Can all four conditions be affirmed? | No. Follow 29159, 29160. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29159

turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29158](#phase-29158) · Follow [29161](#phase-29161)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000726645622393 | 68 | Reference 0.070918407, candidate 0.070191761; minimum fitted bin 8. |
| Odd to even Log | pass | 0.0058103814335 | 68 | Reference 0.27673746, candidate 0.27092708; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00841330904306 | 65 | Reference 0.087362637, candidate 0.095775946; minimum fitted bin 12. |
| Even to odd Log | fail | -0.0473112416741 | 65 | Reference 0.33321707, candidate 0.38052831; minimum fitted bin 12. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.070918407, candidate 0.070191761; minimum fitted bin 8. Score 0.000726645622393. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.33321707, candidate 0.38052831; minimum fitted bin 12. Score -0.0473112416741. |
| Can | Can all four conditions be affirmed? | No. Follow 29161. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29160

turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29158](#phase-29158) · Follow [29162](#phase-29162)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000892934871591 | 68 | Reference 0.069298826, candidate 0.070191761; minimum fitted bin 8. |
| Odd to even Log | fail | -0.00144342763723 | 68 | Reference 0.26948366, candidate 0.27092708; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00251064028324 | 65 | Reference 0.093265306, candidate 0.095775946; minimum fitted bin 12. |
| Even to odd Log | pass | 0.0127878829066 | 65 | Reference 0.39331619, candidate 0.38052831; minimum fitted bin 12. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.069298826, candidate 0.070191761; minimum fitted bin 8. Score -0.000892934871591. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.39331619, candidate 0.38052831; minimum fitted bin 12. Score 0.0127878829066. |
| Can | Can all four conditions be affirmed? | No. Follow 29162. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29161

turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29159](#phase-29159)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0227272727273 | 22 | 41/44 versus 20/22. |
| 11 versus 01 | fail | -0.0227272727273 | 22 | 41/44 versus 21/22. |
| 11 versus 00 | pass | 0.0429292929293 | 44 | 41/44 versus 40/45. |
| Worst across both unit halves | fail | -0.0396825396825 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 41/44 versus 20/22. Score 0.0227272727273. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0396825396825. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29162

turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29160](#phase-29160)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.95373010953e-05 | 68 | Reference 0.070306014, candidate 0.070246477; minimum fitted bin 24. |
| Odd to even Log | pass | 0.000280836082845 | 68 | Reference 0.27459705, candidate 0.27431622; minimum fitted bin 24. |
| Even to odd Brier | fail | -0.000155436801069 | 65 | Reference 0.085334875, candidate 0.085490312; minimum fitted bin 22. |
| Even to odd Log | fail | -0.00182235695621 | 65 | Reference 0.3197197, candidate 0.32154206; minimum fitted bin 22. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report with recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.070306014, candidate 0.070246477; minimum fitted bin 24. Score 5.95373010953e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.3197197, candidate 0.32154206; minimum fitted bin 22. Score -0.00182235695621. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29163

turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29164](#phase-29164) / [29165](#phase-29165)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.055924412666 | 44 | 1/44 versus 7/89. |
| Odd units | fail | -0.063829787234 | 18 | 0/18 versus 3/47. |
| Even units | fail | -0.0567765567766 | 26 | 1/26 versus 4/42. |
| Equal-unit matched difference | fail | -0.107142857143 | 12 | 12 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/44 versus 7/89. Score -0.055924412666. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 12 eligible of 18 units. Score -0.107142857143. |
| Can | Can all four conditions be affirmed? | No. Follow 29164, 29165. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29164

turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29163](#phase-29163) · Follow [29166](#phase-29166)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00105844849965 | 68 | Reference 0.068487683, candidate 0.067429234; minimum fitted bin 8. |
| Odd to even Log | pass | 0.00828144166934 | 68 | Reference 0.26633303, candidate 0.25805159; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00934535358714 | 65 | Reference 0.045164835, candidate 0.054510189; minimum fitted bin 12. |
| Even to odd Log | fail | -0.0422040737567 | 65 | Reference 0.18985952, candidate 0.23206359; minimum fitted bin 12. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.068487683, candidate 0.067429234; minimum fitted bin 8. Score 0.00105844849965. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.18985952, candidate 0.23206359; minimum fitted bin 12. Score -0.0422040737567. |
| Can | Can all four conditions be affirmed? | No. Follow 29166. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29165

turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29163](#phase-29163) · Follow [29167](#phase-29167)

**Conclusion** · Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000543889831947 | 68 | Reference 0.066885344, candidate 0.067429234; minimum fitted bin 8. |
| Odd to even Log | fail | -0.00630382721864 | 68 | Reference 0.25174776, candidate 0.25805159; minimum fitted bin 8. |
| Even to odd Brier | fail | -0.00168444306909 | 65 | Reference 0.052825746, candidate 0.054510189; minimum fitted bin 12. |
| Even to odd Log | pass | 0.00513175562197 | 65 | Reference 0.23719535, candidate 0.23206359; minimum fitted bin 12. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Log. Failed: Odd to even Brier, Odd to even Log, Even to odd Brier. Fail. Reference 0.066885344, candidate 0.067429234; minimum fitted bin 8. Score -0.000543889831947. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.23719535, candidate 0.23206359; minimum fitted bin 12. Score 0.00513175562197. |
| Can | Can all four conditions be affirmed? | No. Follow 29167. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29166

turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29164](#phase-29164)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0227272727273 | 22 | 1/44 versus 1/22. |
| 11 versus 01 | fail | -0.0227272727273 | 22 | 1/44 versus 1/22. |
| 11 versus 00 | fail | -0.0883838383838 | 44 | 1/44 versus 5/45. |
| Worst across both unit halves | fail | -0.138009049774 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/44 versus 1/22. Score -0.0227272727273. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.138009049774. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29167

turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29165](#phase-29165)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.37013482547e-06 | 68 | Reference 0.068425721, candidate 0.068427091; minimum fitted bin 24. |
| Odd to even Log | fail | -1.2944921485e-05 | 68 | Reference 0.26529142, candidate 0.26530436; minimum fitted bin 24. |
| Even to odd Brier | pass | 0.000135358995736 | 65 | Reference 0.045329183, candidate 0.045193824; minimum fitted bin 22. |
| Even to odd Log | pass | 0.00119991811932 | 65 | Reference 0.19550292, candidate 0.194303; minimum fitted bin 22. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, impression without recalled content, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.068425721, candidate 0.068427091; minimum fitted bin 24. Score -1.37013482547e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19550292, candidate 0.194303; minimum fitted bin 22. Score 0.00119991811932. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29168

turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [29169](#phase-29169) / [29170](#phase-29170)

**Conclusion** · Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0342185903984 | 44 | 2/44 versus 1/89. |
| Odd units | pass | 0.0898345153664 | 18 | 2/18 versus 1/47. |
| Even units | fail | 0 | 26 | 0/26 versus 0/42. |
| Equal-unit matched difference | pass | 0.00694444444444 | 12 | 12 eligible of 18 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Pass. 2/44 versus 1/89. Score 0.0342185903984. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 12 eligible of 18 units. Score 0.00694444444444. |
| Can | Can all four conditions be affirmed? | No. Follow 29169, 29170. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29169

turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 29168](#phase-29168) · Follow [29171](#phase-29171)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00284344482683 | 68 | Reference 0.0071927532, candidate 0.010036198; minimum fitted bin 8. |
| Odd to even Log | fail | -0.0171060214315 | 68 | Reference 0.076344426, candidate 0.093450447; minimum fitted bin 8. |
| Even to odd Brier | pass | 0.000624281224786 | 65 | Reference 0.045039246, candidate 0.044414965; minimum fitted bin 12. |
| Even to odd Log | pass | 0.0158757165901 | 65 | Reference 0.20980904, candidate 0.19393332; minimum fitted bin 12. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0071927532, candidate 0.010036198; minimum fitted bin 8. Score -0.00284344482683. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19393332; minimum fitted bin 12. Score 0.0158757165901. |
| Can | Can all four conditions be affirmed? | No. Follow 29171. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29170

turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 29168](#phase-29168) · Follow [29172](#phase-29172)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00574719260474 | 68 | Reference 0.0042890054, candidate 0.010036198; minimum fitted bin 8. |
| Odd to even Log | fail | -0.0275397387358 | 68 | Reference 0.065910709, candidate 0.093450447; minimum fitted bin 8. |
| Even to odd Brier | pass | 0.000624281224786 | 65 | Reference 0.045039246, candidate 0.044414965; minimum fitted bin 12. |
| Even to odd Log | pass | 0.0158757165901 | 65 | Reference 0.20980904, candidate 0.19393332; minimum fitted bin 12. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.0042890054, candidate 0.010036198; minimum fitted bin 8. Score -0.00574719260474. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.20980904, candidate 0.19393332; minimum fitted bin 12. Score 0.0158757165901. |
| Can | Can all four conditions be affirmed? | No. Follow 29172. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29171

turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 29169](#phase-29169)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | 0 | 22 | 2/44 versus 1/22. |
| 11 versus 01 | pass | 0.0454545454545 | 22 | 2/44 versus 0/22. |
| 11 versus 00 | pass | 0.0454545454545 | 44 | 2/44 versus 0/45. |
| Worst across both unit halves | fail | 0 | 9 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 2/44 versus 1/22. Score 0. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score 0. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 29172

turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 29170](#phase-29170)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000136650742256 | 68 | Reference 0.0037403079, candidate 0.0036036572; minimum fitted bin 24. |
| Odd to even Log | pass | 0.00106869715806 | 68 | Reference 0.060984437, candidate 0.05991574; minimum fitted bin 24. |
| Even to odd Brier | fail | -5.48853095885e-05 | 65 | Reference 0.045092816, candidate 0.045147701; minimum fitted bin 22. |
| Even to odd Log | fail | -0.00201410945485 | 65 | Reference 0.21236721, candidate 0.21438132; minimum fitted bin 22. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the turku awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | turku, report of no experience, using [C3_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.0037403079, candidate 0.0036036572; minimum fitted bin 24. Score 0.000136650742256. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.21236721, candidate 0.21438132; minimum fitted bin 22. Score -0.00201410945485. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
