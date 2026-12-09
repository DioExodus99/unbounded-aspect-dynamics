# Ion hydration and experience · individual phases

## Phase 28873

oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28874](#phase-28874) / [28875](#phase-28875)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.012153759186 | 61 | 55/61 versus 159/174. |
| Odd units | fail | -0.00889877641824 | 29 | 25/29 versus 81/93. |
| Even units | fail | -0.025462962963 | 32 | 30/32 versus 78/81. |
| Equal-unit matched difference | fail | -0.166666666667 | 6 | 6 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 55/61 versus 159/174. Score -0.012153759186. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 6 eligible of 62 units. Score -0.166666666667. |
| Can | Can all four conditions be affirmed? | No. Follow 28874, 28875. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28874

oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28873](#phase-28873) · Follow [28876](#phase-28876)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00028894837504 | 113 | Reference 0.051302225, candidate 0.051591173; minimum fitted bin 29. |
| Odd to even Log | pass | 0.00289585419623 | 113 | Reference 0.22799605, candidate 0.22510019; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00329254530165 | 122 | Reference 0.11975163, candidate 0.11645908; minimum fitted bin 24. |
| Even to odd Log | pass | 0.0201230160107 | 122 | Reference 0.43043677, candidate 0.41031375; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.051302225, candidate 0.051591173; minimum fitted bin 29. Score -0.00028894837504. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.43043677, candidate 0.41031375; minimum fitted bin 24. Score 0.0201230160107. |
| Can | Can all four conditions be affirmed? | No. Follow 28876. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28875

oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28873](#phase-28873) · Follow [28877](#phase-28877)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000556000579142 | 113 | Reference 0.051035173, candidate 0.051591173; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00159139164419 | 113 | Reference 0.2235088, candidate 0.22510019; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00178297355817 | 122 | Reference 0.11824206, candidate 0.11645908; minimum fitted bin 24. |
| Even to odd Log | pass | 0.0141357524551 | 122 | Reference 0.42444951, candidate 0.41031375; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051035173, candidate 0.051591173; minimum fitted bin 29. Score -0.000556000579142. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42444951, candidate 0.41031375; minimum fitted bin 24. Score 0.0141357524551. |
| Can | Can all four conditions be affirmed? | No. Follow 28877. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28876

oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28874](#phase-28874)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0626463700234 | 56 | 55/61 versus 54/56. |
| 11 versus 01 | pass | 0.0623536299766 | 56 | 55/61 versus 47/56. |
| 11 versus 00 | fail | -0.0338445267054 | 61 | 55/61 versus 58/62. |
| Worst across both unit halves | fail | -0.0734149054505 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 55/61 versus 54/56. Score -0.0626463700234. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0734149054505. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28877

oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28875](#phase-28875)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.69568297266e-06 | 113 | Reference 0.05067161, candidate 0.050666914; minimum fitted bin 29. |
| Odd to even Log | pass | 1.92831306252e-05 | 113 | Reference 0.22780279, candidate 0.22778351; minimum fitted bin 29. |
| Even to odd Brier | fail | -3.13609406155e-05 | 122 | Reference 0.12062752, candidate 0.12065888; minimum fitted bin 32. |
| Even to odd Log | fail | -0.000285994309067 | 122 | Reference 0.43919217, candidate 0.43947817; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.05067161, candidate 0.050666914; minimum fitted bin 29. Score 4.69568297266e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43919217, candidate 0.43947817; minimum fitted bin 32. Score -0.000285994309067. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28878

oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28879](#phase-28879) / [28880](#phase-28880)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0302430751837 | 61 | 5/61 versus 9/174. |
| Odd units | pass | 0.0174267704857 | 29 | 3/29 versus 8/93. |
| Even units | pass | 0.0501543209877 | 32 | 2/32 versus 1/81. |
| Equal-unit matched difference | pass | 0.166666666667 | 6 | 6 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 5/61 versus 9/174. Score 0.0302430751837. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 6 eligible of 62 units. Score 0.166666666667. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28879, 28880. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28879

oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28878](#phase-28878) · Follow [28881](#phase-28881)

**Conclusion** · Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000649096190097 | 113 | Reference 0.031747557, candidate 0.032396654; minimum fitted bin 29. |
| Odd to even Log | pass | 0.00837139090055 | 113 | Reference 0.16454794, candidate 0.15617655; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.00316642300984 | 122 | Reference 0.0855958, candidate 0.082429377; minimum fitted bin 24. |
| Even to odd Log | pass | 0.0375898487501 | 122 | Reference 0.34447542, candidate 0.30688557; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log, Even to odd Brier, Even to odd Log. Failed: Odd to even Brier. Fail. Reference 0.031747557, candidate 0.032396654; minimum fitted bin 29. Score -0.000649096190097. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.34447542, candidate 0.30688557; minimum fitted bin 24. Score 0.0375898487501. |
| Can | Can all four conditions be affirmed? | No. Follow 28881. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 28880

oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28878](#phase-28878) · Follow [28882](#phase-28882)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00114176146318 | 113 | Reference 0.031254892, candidate 0.032396654; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00538992218742 | 113 | Reference 0.15078662, candidate 0.15617655; minimum fitted bin 29. |
| Even to odd Brier | pass | 0.000314731067125 | 122 | Reference 0.082744108, candidate 0.082429377; minimum fitted bin 24. |
| Even to odd Log | pass | 0.00808017045942 | 122 | Reference 0.31496574, candidate 0.30688557; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.031254892, candidate 0.032396654; minimum fitted bin 29. Score -0.00114176146318. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.31496574, candidate 0.30688557; minimum fitted bin 24. Score 0.00808017045942. |
| Can | Can all four conditions be affirmed? | No. Follow 28882. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28881

oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28879](#phase-28879)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0641100702576 | 56 | 5/61 versus 1/56. |
| 11 versus 01 | fail | -0.0430327868852 | 56 | 5/61 versus 7/56. |
| 11 versus 00 | pass | 0.0658381808567 | 61 | 5/61 versus 1/62. |
| Worst across both unit halves | fail | -0.0840517241379 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 5/61 versus 1/56. Score 0.0641100702576. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0840517241379. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28882

oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28880](#phase-28880)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 8.48678417657e-06 | 113 | Reference 0.030436012, candidate 0.030427525; minimum fitted bin 29. |
| Odd to even Log | pass | 4.56016774461e-05 | 113 | Reference 0.15902327, candidate 0.15897767; minimum fitted bin 29. |
| Even to odd Brier | fail | -9.44953528653e-05 | 122 | Reference 0.085464308, candidate 0.085558804; minimum fitted bin 32. |
| Even to odd Log | fail | -0.0013592724701 | 122 | Reference 0.3442897, candidate 0.34564897; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030436012, candidate 0.030427525; minimum fitted bin 29. Score 8.48678417657e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.3442897, candidate 0.34564897; minimum fitted bin 32. Score -0.0013592724701. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28883

oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28884](#phase-28884) / [28885](#phase-28885)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0180893159977 | 61 | 1/61 versus 6/174. |
| Odd units | fail | -0.00852799406748 | 29 | 1/29 versus 4/93. |
| Even units | fail | -0.0246913580247 | 32 | 0/32 versus 2/81. |
| Equal-unit matched difference | fail | 0 | 6 | 6 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/61 versus 6/174. Score -0.0180893159977. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 6 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28884, 28885. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28884

oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28883](#phase-28883) · Follow [28886](#phase-28886)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000897553253517 | 113 | Reference 0.018100269, candidate 0.018997822; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00818256185296 | 113 | Reference 0.09940323, candidate 0.10758579; minimum fitted bin 29. |
| Even to odd Brier | pass | 3.75713759396e-06 | 122 | Reference 0.039572784, candidate 0.039569027; minimum fitted bin 24. |
| Even to odd Log | pass | 0.00535886758062 | 122 | Reference 0.18074311, candidate 0.17538424; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.018100269, candidate 0.018997822; minimum fitted bin 29. Score -0.000897553253517. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.18074311, candidate 0.17538424; minimum fitted bin 24. Score 0.00535886758062. |
| Can | Can all four conditions be affirmed? | No. Follow 28886. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28885

oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28883](#phase-28883) · Follow [28887](#phase-28887)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000625896701069 | 113 | Reference 0.018371925, candidate 0.018997822; minimum fitted bin 29. |
| Odd to even Log | fail | -0.00520493144038 | 113 | Reference 0.10238086, candidate 0.10758579; minimum fitted bin 29. |
| Even to odd Brier | fail | -3.94540715337e-05 | 122 | Reference 0.039529572, candidate 0.039569027; minimum fitted bin 24. |
| Even to odd Log | fail | -0.000521368557595 | 122 | Reference 0.17486287, candidate 0.17538424; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018371925, candidate 0.018997822; minimum fitted bin 29. Score -0.000625896701069. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17486287, candidate 0.17538424; minimum fitted bin 24. Score -0.000521368557595. |
| Can | Can all four conditions be affirmed? | No. Follow 28887. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28886

oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28884](#phase-28884)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.00146370023419 | 56 | 1/61 versus 1/56. |
| 11 versus 01 | fail | -0.0193208430913 | 56 | 1/61 versus 2/56. |
| 11 versus 00 | fail | -0.0319936541512 | 61 | 1/61 versus 3/62. |
| Worst across both unit halves | fail | -0.0416666666667 | 24 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 1/61 versus 1/56. Score -0.00146370023419. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0416666666667. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28887

oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28885](#phase-28885)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.37405684145e-06 | 113 | Reference 0.018233495, candidate 0.018232121; minimum fitted bin 29. |
| Odd to even Log | pass | 1.53237262066e-05 | 113 | Reference 0.10128147, candidate 0.10126615; minimum fitted bin 29. |
| Even to odd Brier | fail | -5.57327178997e-06 | 122 | Reference 0.039566385, candidate 0.039571958; minimum fitted bin 32. |
| Even to odd Log | fail | -0.000118797861506 | 122 | Reference 0.1757552, candidate 0.175874; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018233495, candidate 0.018232121; minimum fitted bin 29. Score 1.37405684145e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.1757552, candidate 0.175874; minimum fitted bin 32. Score -0.000118797861506. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28888

oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28889](#phase-28889) / [28890](#phase-28890)

**Conclusion** · Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.024868483979 | 82 | 76/82 versus 138/153. |
| Odd units | pass | 0.0043249922768 | 39 | 34/39 versus 72/83. |
| Even units | pass | 0.0338870431894 | 43 | 42/43 versus 66/70. |
| Equal-unit matched difference | fail | 0 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Even units. Failed: Equal-unit matched difference. Pass. 76/82 versus 138/153. Score 0.024868483979. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28889, 28890. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28889

oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28888](#phase-28888) · Follow [28891](#phase-28891)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00591596207207 | 113 | Reference 0.051302225, candidate 0.057218187; minimum fitted bin 18. |
| Odd to even Log | fail | -0.0212393516378 | 113 | Reference 0.22799605, candidate 0.2492354; minimum fitted bin 18. |
| Even to odd Brier | fail | -0.00518445749057 | 122 | Reference 0.11975163, candidate 0.12493608; minimum fitted bin 15. |
| Even to odd Log | fail | -0.0484281256884 | 122 | Reference 0.43043677, candidate 0.4788649; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.051302225, candidate 0.057218187; minimum fitted bin 18. Score -0.00591596207207. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.43043677, candidate 0.4788649; minimum fitted bin 15. Score -0.0484281256884. |
| Can | Can all four conditions be affirmed? | No. Follow 28891. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28890

oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28888](#phase-28888) · Follow [28892](#phase-28892)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0058699185886 | 113 | Reference 0.051348268, candidate 0.057218187; minimum fitted bin 18. |
| Odd to even Log | fail | -0.0209670879053 | 113 | Reference 0.22826831, candidate 0.2492354; minimum fitted bin 18. |
| Even to odd Brier | fail | -0.00415860346711 | 122 | Reference 0.12077748, candidate 0.12493608; minimum fitted bin 15. |
| Even to odd Log | fail | -0.0377247921284 | 122 | Reference 0.4411401, candidate 0.4788649; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.051348268, candidate 0.057218187; minimum fitted bin 18. Score -0.0058699185886. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.4411401, candidate 0.4788649; minimum fitted bin 15. Score -0.0377247921284. |
| Can | Can all four conditions be affirmed? | No. Follow 28892. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28891

oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28889](#phase-28889)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0160278745645 | 35 | 76/82 versus 33/35. |
| 11 versus 01 | pass | 0.012543554007 | 35 | 76/82 versus 32/35. |
| 11 versus 00 | pass | 0.0473111960035 | 82 | 76/82 versus 73/83. |
| Worst across both unit halves | fail | -0.0805860805861 | 14 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 76/82 versus 33/35. Score -0.0160278745645. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0805860805861. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28892

oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28890](#phase-28890)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.29259957882e-06 | 113 | Reference 0.050421513, candidate 0.050415221; minimum fitted bin 43. |
| Odd to even Log | pass | 2.70469873952e-05 | 113 | Reference 0.22671251, candidate 0.22668546; minimum fitted bin 43. |
| Even to odd Brier | fail | -3.2802373315e-05 | 122 | Reference 0.12042602, candidate 0.12045882; minimum fitted bin 41. |
| Even to odd Log | fail | -0.000351810825239 | 122 | Reference 0.43696018, candidate 0.43731199; minimum fitted bin 41. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050421513, candidate 0.050415221; minimum fitted bin 43. Score 6.29259957882e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43696018, candidate 0.43731199; minimum fitted bin 41. Score -0.000351810825239. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28893

oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28894](#phase-28894) / [28895](#phase-28895)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0165789893193 | 82 | 4/82 versus 10/153. |
| Odd units | fail | -0.0194624652456 | 39 | 3/39 versus 8/83. |
| Even units | fail | -0.00531561461794 | 43 | 1/43 versus 2/70. |
| Equal-unit matched difference | fail | 0 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 4/82 versus 10/153. Score -0.0165789893193. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28894, 28895. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28894

oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28893](#phase-28893) · Follow [28896](#phase-28896)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0019739764727 | 113 | Reference 0.031747557, candidate 0.033721534; minimum fitted bin 18. |
| Odd to even Log | fail | -0.00851169245755 | 113 | Reference 0.16454794, candidate 0.17305963; minimum fitted bin 18. |
| Even to odd Brier | fail | -0.00185097507151 | 122 | Reference 0.0855958, candidate 0.087446775; minimum fitted bin 15. |
| Even to odd Log | fail | -0.0393626137137 | 122 | Reference 0.34447542, candidate 0.38383804; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.031747557, candidate 0.033721534; minimum fitted bin 18. Score -0.0019739764727. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.34447542, candidate 0.38383804; minimum fitted bin 15. Score -0.0393626137137. |
| Can | Can all four conditions be affirmed? | No. Follow 28896. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28895

oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28893](#phase-28893) · Follow [28897](#phase-28897)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00255412436437 | 113 | Reference 0.03116741, candidate 0.033721534; minimum fitted bin 18. |
| Odd to even Log | fail | -0.0118310705366 | 113 | Reference 0.16122856, candidate 0.17305963; minimum fitted bin 18. |
| Even to odd Brier | fail | -0.00188183135536 | 122 | Reference 0.085564944, candidate 0.087446775; minimum fitted bin 15. |
| Even to odd Log | fail | -0.0398211758557 | 122 | Reference 0.34401686, candidate 0.38383804; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.03116741, candidate 0.033721534; minimum fitted bin 18. Score -0.00255412436437. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.34401686, candidate 0.38383804; minimum fitted bin 15. Score -0.0398211758557. |
| Can | Can all four conditions be affirmed? | No. Follow 28897. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28896

oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28894](#phase-28894)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.00836236933798 | 35 | 4/82 versus 2/35. |
| 11 versus 01 | fail | -0.00836236933798 | 35 | 4/82 versus 2/35. |
| 11 versus 00 | fail | -0.0235086688216 | 82 | 4/82 versus 6/83. |
| Worst across both unit halves | fail | -0.0594405594406 | 14 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 4/82 versus 2/35. Score -0.00836236933798. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0594405594406. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28897

oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28895](#phase-28895)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.42014683687e-05 | 113 | Reference 0.03046551, candidate 0.030451308; minimum fitted bin 43. |
| Odd to even Log | pass | 8.40176520162e-05 | 113 | Reference 0.15912676, candidate 0.15904274; minimum fitted bin 43. |
| Even to odd Brier | fail | -3.32568026221e-06 | 122 | Reference 0.085341431, candidate 0.085344757; minimum fitted bin 41. |
| Even to odd Log | fail | -5.25053176421e-05 | 122 | Reference 0.33872452, candidate 0.33877703; minimum fitted bin 41. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.03046551, candidate 0.030451308; minimum fitted bin 43. Score 1.42014683687e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.33872452, candidate 0.33877703; minimum fitted bin 41. Score -5.25053176421e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28898

oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28899](#phase-28899) / [28900](#phase-28900)

**Conclusion** · Passed: Odd units. Failed: Pooled rate difference, Even units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.00828949465965 | 82 | 2/82 versus 5/153. |
| Odd units | pass | 0.0151374729688 | 39 | 2/39 versus 3/83. |
| Even units | fail | -0.0285714285714 | 43 | 0/43 versus 2/70. |
| Equal-unit matched difference | fail | 0 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd units. Failed: Pooled rate difference, Even units, Equal-unit matched difference. Fail. 2/82 versus 5/153. Score -0.00828949465965. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28899, 28900. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28899

oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28898](#phase-28898) · Follow [28901](#phase-28901)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00127261740582 | 113 | Reference 0.018100269, candidate 0.019372886; minimum fitted bin 18. |
| Odd to even Log | fail | -0.0119715067475 | 113 | Reference 0.09940323, candidate 0.11137474; minimum fitted bin 18. |
| Even to odd Brier | fail | -0.00126274405553 | 122 | Reference 0.039572784, candidate 0.040835528; minimum fitted bin 15. |
| Even to odd Log | fail | -0.0101577653789 | 122 | Reference 0.18074311, candidate 0.19090087; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018100269, candidate 0.019372886; minimum fitted bin 18. Score -0.00127261740582. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Fail. Reference 0.18074311, candidate 0.19090087; minimum fitted bin 15. Score -0.0101577653789. |
| Can | Can all four conditions be affirmed? | No. Follow 28901. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28900

oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28898](#phase-28898) · Follow [28902](#phase-28902)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00108383912362 | 113 | Reference 0.018289047, candidate 0.019372886; minimum fitted bin 18. |
| Odd to even Log | fail | -0.00989385288259 | 113 | Reference 0.10148088, candidate 0.11137474; minimum fitted bin 18. |
| Even to odd Brier | fail | -0.0013069255173 | 122 | Reference 0.039528602, candidate 0.040835528; minimum fitted bin 15. |
| Even to odd Log | fail | -0.0160570947421 | 122 | Reference 0.17484378, candidate 0.19090087; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.018289047, candidate 0.019372886; minimum fitted bin 18. Score -0.00108383912362. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.17484378, candidate 0.19090087; minimum fitted bin 15. Score -0.0160570947421. |
| Can | Can all four conditions be affirmed? | No. Follow 28902. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28901

oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28899](#phase-28899)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0243902439024 | 35 | 2/82 versus 0/35. |
| 11 versus 01 | fail | -0.00418118466899 | 35 | 2/82 versus 1/35. |
| 11 versus 00 | fail | -0.0238025271819 | 82 | 2/82 versus 4/83. |
| Worst across both unit halves | fail | -0.0588235294118 | 14 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 2/82 versus 0/35. Score 0.0243902439024. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0588235294118. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28902

oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28900](#phase-28900)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.93824182748e-06 | 113 | Reference 0.018337084, candidate 0.018330146; minimum fitted bin 43. |
| Odd to even Log | pass | 7.21364004221e-05 | 113 | Reference 0.10236293, candidate 0.1022908; minimum fitted bin 43. |
| Even to odd Brier | fail | -1.19137005524e-05 | 122 | Reference 0.039679906, candidate 0.03969182; minimum fitted bin 41. |
| Even to odd Log | fail | -0.000319476605887 | 122 | Reference 0.1786721, candidate 0.17899157; minimum fitted bin 41. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [eye_early_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.018337084, candidate 0.018330146; minimum fitted bin 43. Score 6.93824182748e-06. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.1786721, candidate 0.17899157; minimum fitted bin 41. Score -0.000319476605887. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28903

oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28904](#phase-28904) / [28905](#phase-28905)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0881481481481 | 100 | 86/100 versus 128/135. |
| Odd units | fail | -0.116666666667 | 50 | 40/50 versus 66/72. |
| Even units | fail | -0.064126984127 | 50 | 46/50 versus 62/63. |
| Equal-unit matched difference | fail | -0.111111111111 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 86/100 versus 128/135. Score -0.0881481481481. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 62 units. Score -0.111111111111. |
| Can | Can all four conditions be affirmed? | No. Follow 28904, 28905. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28904

oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28903](#phase-28903) · Follow [28906](#phase-28906)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000975347420703 | 113 | Reference 0.051739638, candidate 0.052714985; minimum fitted bin 9. |
| Odd to even Log | fail | -0.00319847809463 | 113 | Reference 0.22648935, candidate 0.22968783; minimum fitted bin 9. |
| Even to odd Brier | pass | 0.00136511645559 | 122 | Reference 0.11805963, candidate 0.11669452; minimum fitted bin 7. |
| Even to odd Log | pass | 0.012548603708 | 122 | Reference 0.42261227, candidate 0.41006367; minimum fitted bin 7. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051739638, candidate 0.052714985; minimum fitted bin 9. Score -0.000975347420703. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42261227, candidate 0.41006367; minimum fitted bin 7. Score 0.012548603708. |
| Can | Can all four conditions be affirmed? | No. Follow 28906. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28905

oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28903](#phase-28903) · Follow [28907](#phase-28907)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00167981271773 | 113 | Reference 0.051035173, candidate 0.052714985; minimum fitted bin 9. |
| Odd to even Log | fail | -0.00617902593192 | 113 | Reference 0.2235088, candidate 0.22968783; minimum fitted bin 9. |
| Even to odd Brier | pass | 0.00154753745131 | 122 | Reference 0.11824206, candidate 0.11669452; minimum fitted bin 7. |
| Even to odd Log | pass | 0.0143858406209 | 122 | Reference 0.42444951, candidate 0.41006367; minimum fitted bin 7. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051035173, candidate 0.052714985; minimum fitted bin 9. Score -0.00167981271773. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42444951, candidate 0.41006367; minimum fitted bin 7. Score 0.0143858406209. |
| Can | Can all four conditions be affirmed? | No. Follow 28907. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28906

oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28904](#phase-28904)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0811764705882 | 17 | 86/100 versus 16/17. |
| 11 versus 01 | fail | -0.0811764705882 | 17 | 86/100 versus 16/17. |
| 11 versus 00 | fail | -0.090495049505 | 100 | 86/100 versus 96/101. |
| Worst across both unit halves | fail | -0.123076923077 | 6 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 86/100 versus 16/17. Score -0.0811764705882. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.123076923077. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28907

oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28905](#phase-28905)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000195427371452 | 113 | Reference 0.050195543, candidate 0.050000116; minimum fitted bin 52. |
| Odd to even Log | pass | 0.000832844189542 | 113 | Reference 0.22414551, candidate 0.22331266; minimum fitted bin 52. |
| Even to odd Brier | fail | -0.000224469867749 | 122 | Reference 0.11901698, candidate 0.11924145; minimum fitted bin 49. |
| Even to odd Log | fail | -0.00219721936289 | 122 | Reference 0.42608687, candidate 0.42828409; minimum fitted bin 49. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050195543, candidate 0.050000116; minimum fitted bin 52. Score 0.000195427371452. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.42608687, candidate 0.42828409; minimum fitted bin 49. Score -0.00219721936289. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28908

oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28909](#phase-28909) / [28910](#phase-28910)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.105185185185 | 100 | 12/100 versus 2/135. |
| Odd units | pass | 0.152222222222 | 50 | 9/50 versus 2/72. |
| Even units | pass | 0.06 | 50 | 3/50 versus 0/63. |
| Equal-unit matched difference | pass | 0.111111111111 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 12/100 versus 2/135. Score 0.105185185185. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 9 eligible of 62 units. Score 0.111111111111. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28909, 28910. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28909

oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28908](#phase-28908) · Follow [28911](#phase-28911)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000828783915349 | 113 | Reference 0.033308431, candidate 0.034137215; minimum fitted bin 9. |
| Odd to even Log | fail | -0.0051033813297 | 113 | Reference 0.15365363, candidate 0.15875701; minimum fitted bin 9. |
| Even to odd Brier | pass | 0.000479805873196 | 122 | Reference 0.081757633, candidate 0.081277828; minimum fitted bin 7. |
| Even to odd Log | pass | 0.00215847713052 | 122 | Reference 0.29663083, candidate 0.29447235; minimum fitted bin 7. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.033308431, candidate 0.034137215; minimum fitted bin 9. Score -0.000828783915349. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.29663083, candidate 0.29447235; minimum fitted bin 7. Score 0.00215847713052. |
| Can | Can all four conditions be affirmed? | No. Follow 28911. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28910

oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28908](#phase-28908) · Follow [28912](#phase-28912)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00288232327792 | 113 | Reference 0.031254892, candidate 0.034137215; minimum fitted bin 9. |
| Odd to even Log | fail | -0.00797038412419 | 113 | Reference 0.15078662, candidate 0.15875701; minimum fitted bin 9. |
| Even to odd Brier | pass | 0.00146628076361 | 122 | Reference 0.082744108, candidate 0.081277828; minimum fitted bin 7. |
| Even to odd Log | pass | 0.0204933922757 | 122 | Reference 0.31496574, candidate 0.29447235; minimum fitted bin 7. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.031254892, candidate 0.034137215; minimum fitted bin 9. Score -0.00288232327792. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.31496574, candidate 0.29447235; minimum fitted bin 7. Score 0.0204933922757. |
| Can | Can all four conditions be affirmed? | No. Follow 28912. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28911

oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28909](#phase-28909)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0611764705882 | 17 | 12/100 versus 1/17. |
| 11 versus 01 | pass | 0.12 | 17 | 12/100 versus 0/17. |
| 11 versus 00 | pass | 0.110099009901 | 100 | 12/100 versus 1/101. |
| Worst across both unit halves | pass | 0.06 | 6 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 12/100 versus 1/17. Score 0.0611764705882. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.06. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28912

oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28910](#phase-28910)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000432096431385 | 113 | Reference 0.030229181, candidate 0.029797085; minimum fitted bin 52. |
| Odd to even Log | pass | 0.00276807762391 | 113 | Reference 0.15308649, candidate 0.15031842; minimum fitted bin 52. |
| Even to odd Brier | fail | -0.000223933911776 | 122 | Reference 0.083362217, candidate 0.083586151; minimum fitted bin 49. |
| Even to odd Log | fail | -0.00275062781071 | 122 | Reference 0.31376788, candidate 0.31651851; minimum fitted bin 49. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, impression without recalled content, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.030229181, candidate 0.029797085; minimum fitted bin 52. Score 0.000432096431385. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.31376788, candidate 0.31651851; minimum fitted bin 49. Score -0.00275062781071. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28913

oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28914](#phase-28914) / [28915](#phase-28915)

**Conclusion** · Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.017037037037 | 100 | 2/100 versus 5/135. |
| Odd units | fail | -0.0355555555556 | 50 | 1/50 versus 4/72. |
| Even units | pass | 0.00412698412698 | 50 | 1/50 versus 1/63. |
| Equal-unit matched difference | fail | 0 | 9 | 9 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even units. Failed: Pooled rate difference, Odd units, Equal-unit matched difference. Fail. 2/100 versus 5/135. Score -0.017037037037. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 9 eligible of 62 units. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 28914, 28915. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28914

oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28913](#phase-28913) · Follow [28916](#phase-28916)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000665042076417 | 113 | Reference 0.01872646, candidate 0.019391502; minimum fitted bin 9. |
| Odd to even Log | fail | -0.00428228953014 | 113 | Reference 0.10315937, candidate 0.10744166; minimum fitted bin 9. |
| Even to odd Brier | pass | 0.000187425153546 | 122 | Reference 0.039536234, candidate 0.039348809; minimum fitted bin 7. |
| Even to odd Log | pass | 0.0031055654261 | 122 | Reference 0.17499397, candidate 0.1718884; minimum fitted bin 7. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.01872646, candidate 0.019391502; minimum fitted bin 9. Score -0.000665042076417. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17499397, candidate 0.1718884; minimum fitted bin 7. Score 0.0031055654261. |
| Can | Can all four conditions be affirmed? | No. Follow 28916. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28915

oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28913](#phase-28913) · Follow [28917](#phase-28917)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.0010195768991 | 113 | Reference 0.018371925, candidate 0.019391502; minimum fitted bin 9. |
| Odd to even Log | fail | -0.00506079837608 | 113 | Reference 0.10238086, candidate 0.10744166; minimum fitted bin 9. |
| Even to odd Brier | pass | 0.000180763314542 | 122 | Reference 0.039529572, candidate 0.039348809; minimum fitted bin 7. |
| Even to odd Log | pass | 0.00297446609293 | 122 | Reference 0.17486287, candidate 0.1718884; minimum fitted bin 7. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.018371925, candidate 0.019391502; minimum fitted bin 9. Score -0.0010195768991. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.17486287, candidate 0.1718884; minimum fitted bin 7. Score 0.00297446609293. |
| Can | Can all four conditions be affirmed? | No. Follow 28917. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28916

oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28914](#phase-28914)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.02 | 17 | 2/100 versus 0/17. |
| 11 versus 01 | fail | -0.0388235294118 | 17 | 2/100 versus 1/17. |
| 11 versus 00 | fail | -0.019603960396 | 100 | 2/100 versus 4/101. |
| Worst across both unit halves | fail | -0.0709090909091 | 6 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 2/100 versus 0/17. Score 0.02. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0709090909091. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28917

oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28915](#phase-28915)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.24683352821e-05 | 113 | Reference 0.018272567, candidate 0.018250098; minimum fitted bin 52. |
| Odd to even Log | pass | 0.000253429408542 | 113 | Reference 0.10124158, candidate 0.10098815; minimum fitted bin 52. |
| Even to odd Brier | pass | 6.01752776011e-07 | 122 | Reference 0.039657483, candidate 0.039656881; minimum fitted bin 49. |
| Even to odd Log | pass | 1.15261720704e-05 | 122 | Reference 0.17757515, candidate 0.17756363; minimum fitted bin 49. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report of no experience, using [O1_late_slow] and [C3_late_slow]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.018272567, candidate 0.018250098; minimum fitted bin 52. Score 2.24683352821e-05. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.17757515, candidate 0.17756363; minimum fitted bin 49. Score 1.15261720704e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28918

oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 21373](../../question_series/browse/sleep_enrichment.md#phase-21373) · Follow [28919](#phase-28919) / [28920](#phase-28920)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.012153759186 | 61 | 55/61 versus 159/174. |
| Odd units | fail | -0.0151975683891 | 28 | 24/28 versus 82/94. |
| Even units | fail | -0.0231060606061 | 33 | 31/33 versus 77/80. |
| Equal-unit matched difference | fail | -0.142857142857 | 7 | 7 eligible of 62 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 55/61 versus 159/174. Score -0.012153759186. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 7 eligible of 62 units. Score -0.142857142857. |
| Can | Can all four conditions be affirmed? | No. Follow 28919, 28920. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28919

oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28918](#phase-28918) · Follow [28921](#phase-28921)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000941004700464 | 113 | Reference 0.051739638, candidate 0.052680643; minimum fitted bin 30. |
| Odd to even Log | fail | -0.00229633256893 | 113 | Reference 0.22648935, candidate 0.22878568; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00133428378137 | 122 | Reference 0.11805963, candidate 0.11672535; minimum fitted bin 24. |
| Even to odd Log | pass | 0.00299970246075 | 122 | Reference 0.42261227, candidate 0.41961257; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051739638, candidate 0.052680643; minimum fitted bin 30. Score -0.000941004700464. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42261227, candidate 0.41961257; minimum fitted bin 24. Score 0.00299970246075. |
| Can | Can all four conditions be affirmed? | No. Follow 28921. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28920

oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28918](#phase-28918) · Follow [28922](#phase-28922)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00133237430992 | 113 | Reference 0.051348268, candidate 0.052680643; minimum fitted bin 30. |
| Odd to even Log | fail | -0.000517370833357 | 113 | Reference 0.22826831, candidate 0.22878568; minimum fitted bin 30. |
| Even to odd Brier | pass | 0.00405213054404 | 122 | Reference 0.12077748, candidate 0.11672535; minimum fitted bin 24. |
| Even to odd Log | pass | 0.0215275364893 | 122 | Reference 0.4411401, candidate 0.41961257; minimum fitted bin 24. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.051348268, candidate 0.052680643; minimum fitted bin 30. Score -0.00133237430992. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4411401, candidate 0.41961257; minimum fitted bin 24. Score 0.0215275364893. |
| Can | Can all four conditions be affirmed? | No. Follow 28922. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28921

oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28919](#phase-28919)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0623536299766 | 56 | 55/61 versus 47/56. |
| 11 versus 01 | fail | -0.0447892271663 | 56 | 55/61 versus 53/56. |
| 11 versus 00 | fail | -0.0499735589635 | 61 | 55/61 versus 59/62. |
| Worst across both unit halves | fail | -0.0738916256158 | 25 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 55/61 versus 47/56. Score 0.0623536299766. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0738916256158. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28922

oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28920](#phase-28920)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 9.88929262875e-07 | 113 | Reference 0.050649501, candidate 0.050648512; minimum fitted bin 31. |
| Odd to even Log | pass | 4.181982629e-06 | 113 | Reference 0.22773944, candidate 0.22773526; minimum fitted bin 31. |
| Even to odd Brier | fail | -3.34596096068e-05 | 122 | Reference 0.12058382, candidate 0.12061728; minimum fitted bin 32. |
| Even to odd Log | fail | -0.000303874835464 | 122 | Reference 0.43876242, candidate 0.43906629; minimum fitted bin 32. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People in the oudiette awakening study with an EEG window and a subsequent report. |
| What | What is being tested? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | oudiette, report with recalled content, using [O1_late_slow] and [eye_late_slow]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.050649501, candidate 0.050648512; minimum fitted bin 31. Score 9.88929262875e-07. |
| When | When are the measurements or partitions defined? | One eight-second EEG setting per labeled episode; training and evaluation have disjoint people. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.43876242, candidate 0.43906629; minimum fitted bin 32. Score -0.000303874835464. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
