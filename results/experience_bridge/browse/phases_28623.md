# Ion hydration and experience · individual phases

## Phase 28623

K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28624](#phase-28624) / [28625](#phase-28625)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0449437543831 | 1226 | 29/1226 versus 296/4315. |
| Odd units | fail | -0.037008932978 | 614 | 11/614 versus 116/2112. |
| Even units | fail | -0.0522949987984 | 612 | 18/612 versus 180/2203. |
| Equal-unit matched difference | fail | -0.0361626090866 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 29/1226 versus 296/4315. Score -0.0449437543831. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 90 eligible of 91 units. Score -0.0361626090866. |
| Can | Can all four conditions be affirmed? | No. Follow 28624, 28625. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28624

K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28623](#phase-28623) · Follow [28626](#phase-28626)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00192088513778 | 2815 | Reference 0.062467012, candidate 0.060546127; minimum fitted bin 365. |
| Odd to even Log | pass | 0.00506815699595 | 2815 | Reference 0.2329482, candidate 0.22788004; minimum fitted bin 365. |
| Even to odd Brier | pass | 0.00239013481927 | 2726 | Reference 0.04293156, candidate 0.040541425; minimum fitted bin 385. |
| Even to odd Log | pass | 0.0108678466002 | 2726 | Reference 0.17005648, candidate 0.15918864; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.062467012, candidate 0.060546127; minimum fitted bin 365. Score 0.00192088513778. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17005648, candidate 0.15918864; minimum fitted bin 385. Score 0.0108678466002. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28626. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28625

K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28623](#phase-28623) · Follow [28627](#phase-28627)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00444976505473 | 2815 | Reference 0.064995892, candidate 0.060546127; minimum fitted bin 365. |
| Odd to even Log | pass | 0.0280774778851 | 2815 | Reference 0.25595752, candidate 0.22788004; minimum fitted bin 365. |
| Even to odd Brier | pass | 0.00332548657296 | 2726 | Reference 0.043866912, candidate 0.040541425; minimum fitted bin 385. |
| Even to odd Log | pass | 0.0237860607112 | 2726 | Reference 0.1829747, candidate 0.15918864; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064995892, candidate 0.060546127; minimum fitted bin 365. Score 0.00444976505473. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.1829747, candidate 0.15918864; minimum fitted bin 385. Score 0.0237860607112. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28627. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28626

K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28624](#phase-28624)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.00762990694615 | 1226 | 29/1226 versus 37/2309. |
| 11 versus 01 | fail | -0.207012506797 | 750 | 29/1226 versus 173/750. |
| 11 versus 00 | fail | -0.0448171777101 | 1226 | 29/1226 versus 86/1256. |
| Worst across both unit halves | fail | -0.21474407945 | 365 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 29/1226 versus 37/2309. Score 0.00762990694615. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.21474407945. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28627

K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28625](#phase-28625)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -2.24247857275e-06 | 2815 | Reference 0.065667778, candidate 0.065670021; minimum fitted bin 614. |
| Odd to even Log | fail | -1.34150385933e-05 | 2815 | Reference 0.25682366, candidate 0.25683707; minimum fitted bin 614. |
| Even to odd Brier | pass | 3.15159452002e-05 | 2726 | Reference 0.044766125, candidate 0.044734609; minimum fitted bin 612. |
| Even to odd Log | pass | 0.000324501520882 | 2726 | Reference 0.19106741, candidate 0.19074291; minimum fitted bin 612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065667778, candidate 0.065670021; minimum fitted bin 614. Score -2.24247857275e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19106741, candidate 0.19074291; minimum fitted bin 612. Score 0.000324501520882. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28628

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28629](#phase-28629) / [28630](#phase-28630)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.395179946278 | 1226 | 751/1226 versus 938/4315. |
| Odd units | pass | 0.362512029908 | 614 | 363/614 versus 483/2112. |
| Even units | pass | 0.427450387024 | 612 | 388/612 versus 455/2203. |
| Equal-unit matched difference | pass | 0.398865917514 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 751/1226 versus 938/4315. Score 0.395179946278. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.398865917514. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28629, 28630. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28629

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28628](#phase-28628) · Follow [28631](#phase-28631)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.042273501895 | 2815 | Reference 0.20660026, candidate 0.16432676; minimum fitted bin 365. |
| Odd to even Log | pass | 0.102296394729 | 2815 | Reference 0.60264846, candidate 0.50035206; minimum fitted bin 365. |
| Even to odd Brier | pass | 0.0335305218838 | 2726 | Reference 0.21145597, candidate 0.17792545; minimum fitted bin 385. |
| Even to odd Log | pass | 0.0805417846699 | 2726 | Reference 0.61324231, candidate 0.53270052; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20660026, candidate 0.16432676; minimum fitted bin 365. Score 0.042273501895. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.61324231, candidate 0.53270052; minimum fitted bin 385. Score 0.0805417846699. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28631. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28630

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28628](#phase-28628) · Follow [28632](#phase-28632)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00364795428516 | 2815 | Reference 0.16797471, candidate 0.16432676; minimum fitted bin 365. |
| Odd to even Log | pass | 0.0123727949537 | 2815 | Reference 0.51272486, candidate 0.50035206; minimum fitted bin 365. |
| Even to odd Brier | pass | 0.00329542004877 | 2726 | Reference 0.18122087, candidate 0.17792545; minimum fitted bin 385. |
| Even to odd Log | pass | 0.0117992552546 | 2726 | Reference 0.54449978, candidate 0.53270052; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16797471, candidate 0.16432676; minimum fitted bin 365. Score 0.00364795428516. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.54449978, candidate 0.53270052; minimum fitted bin 385. Score 0.0117992552546. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28632. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28631

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28629](#phase-28629)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.4081436778 | 1226 | 751/1226 versus 472/2309. |
| 11 versus 01 | pass | 0.121894507885 | 750 | 751/1226 versus 368/750. |
| 11 versus 00 | pass | 0.534535696844 | 1226 | 751/1226 versus 98/1256. |
| Worst across both unit halves | pass | 0.0980545267949 | 365 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 751/1226 versus 472/2309. Score 0.4081436778. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0980545267949. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28632

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28630](#phase-28630)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -7.09609409805e-05 | 2815 | Reference 0.18911434, candidate 0.1891853; minimum fitted bin 614. |
| Odd to even Log | fail | -9.32006485687e-05 | 2815 | Reference 0.56447363, candidate 0.56456683; minimum fitted bin 614. |
| Even to odd Brier | fail | -6.33891800397e-05 | 2726 | Reference 0.19505404, candidate 0.19511743; minimum fitted bin 612. |
| Even to odd Log | fail | -9.38626979927e-05 | 2726 | Reference 0.57720171, candidate 0.57729557; minimum fitted bin 612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.18911434, candidate 0.1891853; minimum fitted bin 614. Score -7.09609409805e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.57720171, candidate 0.57729557; minimum fitted bin 612. Score -9.38626979927e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28633

K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28634](#phase-28634) / [28635](#phase-28635)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.240590185195 | 1251 | 1235/1251 versus 3203/4290. |
| Odd units | pass | 0.221401308615 | 630 | 621/630 versus 1602/2096. |
| Even units | pass | 0.259010447172 | 621 | 614/621 versus 1601/2194. |
| Equal-unit matched difference | pass | 0.228812352251 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1235/1251 versus 3203/4290. Score 0.240590185195. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.228812352251. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28634, 28635. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28634

K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28633](#phase-28633) · Follow [28636](#phase-28636)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00872014469012 | 2815 | Reference 0.15556034, candidate 0.1468402; minimum fitted bin 588. |
| Odd to even Log | pass | 0.0335433141101 | 2815 | Reference 0.47928981, candidate 0.4457465; minimum fitted bin 588. |
| Even to odd Brier | pass | 0.00804500953288 | 2726 | Reference 0.14042613, candidate 0.13238112; minimum fitted bin 621. |
| Even to odd Log | pass | 0.0294369134067 | 2726 | Reference 0.44112126, candidate 0.41168434; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15556034, candidate 0.1468402; minimum fitted bin 588. Score 0.00872014469012. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.44112126, candidate 0.41168434; minimum fitted bin 621. Score 0.0294369134067. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28636. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28635

K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28633](#phase-28633) · Follow [28637](#phase-28637)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0118232169301 | 2815 | Reference 0.15866342, candidate 0.1468402; minimum fitted bin 588. |
| Odd to even Log | pass | 0.0438680015283 | 2815 | Reference 0.4896145, candidate 0.4457465; minimum fitted bin 588. |
| Even to odd Brier | pass | 0.0100625375569 | 2726 | Reference 0.14244366, candidate 0.13238112; minimum fitted bin 621. |
| Even to odd Log | pass | 0.0381742871857 | 2726 | Reference 0.44985863, candidate 0.41168434; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866342, candidate 0.1468402; minimum fitted bin 588. Score 0.0118232169301. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.44985863, candidate 0.41168434; minimum fitted bin 621. Score 0.0381742871857. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28637. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28636

K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28634](#phase-28634)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.130181477821 | 1251 | 1235/1251 versus 1073/1252. |
| 11 versus 01 | pass | 0.161752914741 | 1251 | 1235/1251 versus 1083/1312. |
| 11 versus 00 | pass | 0.380605365071 | 1251 | 1235/1251 versus 1047/1726. |
| Worst across both unit halves | pass | 0.109863945578 | 588 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1235/1251 versus 1073/1252. Score 0.130181477821. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.109863945578. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28637

K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28635](#phase-28635)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000685976541484 | 2815 | Reference 0.16072085, candidate 0.16003488; minimum fitted bin 630. |
| Odd to even Log | pass | 0.00439483230041 | 2815 | Reference 0.49143591, candidate 0.48704107; minimum fitted bin 630. |
| Even to odd Brier | pass | 0.00110069023104 | 2726 | Reference 0.14402663, candidate 0.14292594; minimum fitted bin 621. |
| Even to odd Log | pass | 0.00617145926827 | 2726 | Reference 0.45437404, candidate 0.44820259; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16072085, candidate 0.16003488; minimum fitted bin 630. Score 0.000685976541484. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.45437404, candidate 0.44820259; minimum fitted bin 621. Score 0.00617145926827. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28638

K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28639](#phase-28639) / [28640](#phase-28640)

**Conclusion** · Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.000644519349555 | 1251 | 74/1251 versus 251/4290. |
| Odd units | pass | 0.00753362413668 | 630 | 33/630 versus 94/2096. |
| Even units | fail | -0.00553625243491 | 621 | 41/621 versus 157/2194. |
| Equal-unit matched difference | pass | 0.0198647513901 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Pass. 74/1251 versus 251/4290. Score 0.000644519349555. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.0198647513901. |
| Can | Can all four conditions be affirmed? | No. Follow 28639, 28640. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 28639

K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28638](#phase-28638) · Follow [28641](#phase-28641)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 6.45183174175e-05 | 2815 | Reference 0.065934919, candidate 0.0658704; minimum fitted bin 588. |
| Odd to even Log | pass | 2.06623008661e-05 | 2815 | Reference 0.25982547, candidate 0.2598048; minimum fitted bin 588. |
| Even to odd Brier | pass | 8.42346758402e-05 | 2726 | Reference 0.044994824, candidate 0.044910589; minimum fitted bin 621. |
| Even to odd Log | pass | 0.000956972742033 | 2726 | Reference 0.19329216, candidate 0.19233519; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065934919, candidate 0.0658704; minimum fitted bin 588. Score 6.45183174175e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19329216, candidate 0.19233519; minimum fitted bin 621. Score 0.000956972742033. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28641. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28640

K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28638](#phase-28638) · Follow [28642](#phase-28642)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -2.32337734567e-05 | 2815 | Reference 0.065847166, candidate 0.0658704; minimum fitted bin 588. |
| Odd to even Log | fail | -0.000780688596783 | 2815 | Reference 0.25902412, candidate 0.2598048; minimum fitted bin 588. |
| Even to odd Brier | pass | 4.02657053388e-05 | 2726 | Reference 0.044950855, candidate 0.044910589; minimum fitted bin 621. |
| Even to odd Log | pass | 0.000410719642083 | 2726 | Reference 0.19274591, candidate 0.19233519; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065847166, candidate 0.0658704; minimum fitted bin 588. Score -2.32337734567e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.19274591, candidate 0.19233519; minimum fitted bin 621. Score 0.000410719642083. |
| Can | Can all four conditions be affirmed? | No. Follow 28642. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28641

K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28639](#phase-28639)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.00234891958638 | 1251 | 74/1251 versus 77/1252. |
| 11 versus 01 | pass | 0.0179941412723 | 1251 | 74/1251 versus 54/1312. |
| 11 versus 00 | fail | -0.0103722352361 | 1251 | 74/1251 versus 120/1726. |
| Worst across both unit halves | fail | -0.0134326203023 | 588 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 74/1251 versus 77/1252. Score -0.00234891958638. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0134326203023. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28642

K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28640](#phase-28640)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -4.87132040872e-07 | 2815 | Reference 0.065954783, candidate 0.06595527; minimum fitted bin 630. |
| Odd to even Log | fail | -5.26621794394e-06 | 2815 | Reference 0.26005464, candidate 0.26005991; minimum fitted bin 630. |
| Even to odd Brier | pass | 1.42301331447e-07 | 2726 | Reference 0.044999488, candidate 0.044999346; minimum fitted bin 621. |
| Even to odd Log | pass | 1.10012264959e-06 | 2726 | Reference 0.19333411, candidate 0.19333301; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065954783, candidate 0.06595527; minimum fitted bin 630. Score -4.87132040872e-07. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19333411, candidate 0.19333301; minimum fitted bin 621. Score 1.10012264959e-06. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28643

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28644](#phase-28644) / [28645](#phase-28645)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.259486396896 | 1251 | 130/1251 versus 1559/4290. |
| Odd units | fail | -0.27356870229 | 630 | 63/630 versus 783/2096. |
| Even units | fail | -0.24580138777 | 621 | 67/621 versus 776/2194. |
| Equal-unit matched difference | fail | -0.263878638021 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 130/1251 versus 1559/4290. Score -0.259486396896. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.263878638021. |
| Can | Can all four conditions be affirmed? | No. Follow 28644, 28645. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28644

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28643](#phase-28643) · Follow [28646](#phase-28646)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0986319775365 | 2815 | Reference 0.15848984, candidate 0.059857863; minimum fitted bin 588. |
| Odd to even Log | pass | 0.265328912518 | 2815 | Reference 0.47031203, candidate 0.20498312; minimum fitted bin 588. |
| Even to odd Brier | pass | 0.101501354355 | 2726 | Reference 0.16008922, candidate 0.058587866; minimum fitted bin 621. |
| Even to odd Log | pass | 0.271917633823 | 2726 | Reference 0.47414986, candidate 0.20223223; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15848984, candidate 0.059857863; minimum fitted bin 588. Score 0.0986319775365. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47414986, candidate 0.20223223; minimum fitted bin 621. Score 0.271917633823. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28646. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28645

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28643](#phase-28643) · Follow [28647](#phase-28647)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0925067970871 | 2815 | Reference 0.15236466, candidate 0.059857863; minimum fitted bin 588. |
| Odd to even Log | pass | 0.260003265965 | 2815 | Reference 0.46498638, candidate 0.20498312; minimum fitted bin 588. |
| Even to odd Brier | pass | 0.0985368304376 | 2726 | Reference 0.1571247, candidate 0.058587866; minimum fitted bin 621. |
| Even to odd Log | pass | 0.274253473764 | 2726 | Reference 0.4764857, candidate 0.20223223; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15236466, candidate 0.059857863; minimum fitted bin 588. Score 0.0925067970871. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4764857, candidate 0.20223223; minimum fitted bin 621. Score 0.274253473764. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28647. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28646

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28644](#phase-28644)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.103916866507 | 1251 | 130/1251 versus 0/1252. |
| 11 versus 01 | fail | -0.896083133493 | 1251 | 130/1251 versus 1312/1312. |
| 11 versus 00 | fail | -0.0391885796114 | 1251 | 130/1251 versus 247/1726. |
| Worst across both unit halves | fail | -0.9 | 588 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 130/1251 versus 0/1252. Score 0.103916866507. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.9. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28647

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28645](#phase-28645)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0004373298927 | 2815 | Reference 0.2016074, candidate 0.20117007; minimum fitted bin 630. |
| Odd to even Log | pass | 0.00137189137268 | 2815 | Reference 0.58954671, candidate 0.58817482; minimum fitted bin 630. |
| Even to odd Brier | pass | 0.000392663963157 | 2726 | Reference 0.20492591, candidate 0.20453325; minimum fitted bin 621. |
| Even to odd Log | pass | 0.00124708653013 | 2726 | Reference 0.59606554, candidate 0.59481846; minimum fitted bin 621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.2016074, candidate 0.20117007; minimum fitted bin 630. Score 0.0004373298927. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.59606554, candidate 0.59481846; minimum fitted bin 621. Score 0.00124708653013. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28648

K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28649](#phase-28649) / [28650](#phase-28650)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.160596673311 | 1799 | 1636/1799 versus 2802/3742. |
| Odd units | pass | 0.166130664484 | 877 | 814/877 versus 1409/1849. |
| Even units | pass | 0.155671139132 | 922 | 822/922 versus 1393/1893. |
| Equal-unit matched difference | pass | 0.143303346172 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1636/1799 versus 2802/3742. Score 0.160596673311. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.143303346172. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28649, 28650. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28649

K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28648](#phase-28648) · Follow [28651](#phase-28651)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00244736091771 | 2815 | Reference 0.15556034, candidate 0.15311298; minimum fitted bin 99. |
| Odd to even Log | pass | 0.0061843346545 | 2815 | Reference 0.47928981, candidate 0.47310548; minimum fitted bin 99. |
| Even to odd Brier | pass | 0.0043159312975 | 2726 | Reference 0.14042613, candidate 0.1361102; minimum fitted bin 118. |
| Even to odd Log | pass | 0.00832710594603 | 2726 | Reference 0.44112126, candidate 0.43279415; minimum fitted bin 118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15556034, candidate 0.15311298; minimum fitted bin 99. Score 0.00244736091771. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.44112126, candidate 0.43279415; minimum fitted bin 118. Score 0.00832710594603. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28651. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28650

K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28648](#phase-28648) · Follow [28652](#phase-28652)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0137845357838 | 2815 | Reference 0.16689752, candidate 0.15311298; minimum fitted bin 99. |
| Odd to even Log | pass | 0.0427313937203 | 2815 | Reference 0.51583687, candidate 0.47310548; minimum fitted bin 99. |
| Even to odd Brier | pass | 0.0135376207895 | 2726 | Reference 0.14964782, candidate 0.1361102; minimum fitted bin 118. |
| Even to odd Log | pass | 0.0423010448026 | 2726 | Reference 0.4750952, candidate 0.43279415; minimum fitted bin 118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16689752, candidate 0.15311298; minimum fitted bin 99. Score 0.0137845357838. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4750952, candidate 0.43279415; minimum fitted bin 118. Score 0.0423010448026. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28652. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28651

K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28649](#phase-28649)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0451513467078 | 704 | 1636/1799 versus 672/704. |
| 11 versus 01 | pass | 0.503864153921 | 217 | 1636/1799 versus 88/217. |
| 11 versus 00 | pass | 0.185537319465 | 1799 | 1636/1799 versus 2042/2821. |
| Worst across both unit halves | fail | -0.0726471976718 | 99 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 1636/1799 versus 672/704. Score -0.0451513467078. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0726471976718. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28652

K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28650](#phase-28650)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.8334929695e-05 | 2815 | Reference 0.16437914, candidate 0.16436081; minimum fitted bin 877. |
| Odd to even Log | pass | 0.000151862289006 | 2815 | Reference 0.50660292, candidate 0.50645106; minimum fitted bin 877. |
| Even to odd Brier | pass | 0.000199078016452 | 2726 | Reference 0.14701128, candidate 0.14681221; minimum fitted bin 922. |
| Even to odd Log | pass | 0.00074289307906 | 2726 | Reference 0.46683265, candidate 0.46608976; minimum fitted bin 922. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16437914, candidate 0.16436081; minimum fitted bin 877. Score 1.8334929695e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46683265, candidate 0.46608976; minimum fitted bin 922. Score 0.00074289307906. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28653

K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28654](#phase-28654) / [28655](#phase-28655)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0242667031895 | 1799 | 135/1799 versus 190/3742. |
| Odd units | pass | 0.0153684107962 | 877 | 50/877 versus 77/1849. |
| Even units | pass | 0.0324972813414 | 922 | 85/922 versus 113/1893. |
| Equal-unit matched difference | pass | 0.0366728130049 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 135/1799 versus 190/3742. Score 0.0242667031895. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.0366728130049. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28654, 28655. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28654

K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28653](#phase-28653) · Follow [28656](#phase-28656)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00437884748342 | 2815 | Reference 0.065934919, candidate 0.061556071; minimum fitted bin 99. |
| Odd to even Log | pass | 0.0209148352785 | 2815 | Reference 0.25982547, candidate 0.23891063; minimum fitted bin 99. |
| Even to odd Brier | pass | 0.00397455880514 | 2726 | Reference 0.044994824, candidate 0.041020265; minimum fitted bin 118. |
| Even to odd Log | pass | 0.0218616073403 | 2726 | Reference 0.19329216, candidate 0.17143056; minimum fitted bin 118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065934919, candidate 0.061556071; minimum fitted bin 99. Score 0.00437884748342. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19329216, candidate 0.17143056; minimum fitted bin 118. Score 0.0218616073403. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28656. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28655

K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28653](#phase-28653) · Follow [28657](#phase-28657)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00280125982298 | 2815 | Reference 0.064357331, candidate 0.061556071; minimum fitted bin 99. |
| Odd to even Log | pass | 0.00894557013223 | 2815 | Reference 0.2478562, candidate 0.23891063; minimum fitted bin 99. |
| Even to odd Brier | pass | 0.00305255713703 | 2726 | Reference 0.044072822, candidate 0.041020265; minimum fitted bin 118. |
| Even to odd Log | pass | 0.0115040173041 | 2726 | Reference 0.18293457, candidate 0.17143056; minimum fitted bin 118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064357331, candidate 0.061556071; minimum fitted bin 99. Score 0.00280125982298. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.18293457, candidate 0.17143056; minimum fitted bin 118. Score 0.0115040173041. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28657. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28656

K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28654](#phase-28654)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0523144171004 | 704 | 135/1799 versus 16/704. |
| 11 versus 01 | fail | -0.289013609711 | 217 | 135/1799 versus 79/217. |
| 11 versus 00 | pass | 0.0413656884097 | 1799 | 135/1799 versus 95/2821. |
| Worst across both unit halves | fail | -0.306623820877 | 99 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 135/1799 versus 16/704. Score 0.0523144171004. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.306623820877. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28657

K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28655](#phase-28655)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -4.11690769733e-06 | 2815 | Reference 0.065841873, candidate 0.06584599; minimum fitted bin 877. |
| Odd to even Log | fail | -4.28089898696e-05 | 2815 | Reference 0.25887429, candidate 0.2589171; minimum fitted bin 877. |
| Even to odd Brier | pass | 8.57660147323e-06 | 2726 | Reference 0.044936893, candidate 0.044928316; minimum fitted bin 922. |
| Even to odd Log | pass | 6.21925328007e-05 | 2726 | Reference 0.19273398, candidate 0.19267179; minimum fitted bin 922. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065841873, candidate 0.06584599; minimum fitted bin 877. Score -4.11690769733e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19273398, candidate 0.19267179; minimum fitted bin 922. Score 6.21925328007e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28658

K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28659](#phase-28659) / [28660](#phase-28660)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.372345198012 | 1799 | 96/1799 versus 1593/3742. |
| Odd units | fail | -0.376852599297 | 877 | 48/877 versus 798/1849. |
| Even units | fail | -0.367907566752 | 922 | 48/922 versus 795/1893. |
| Equal-unit matched difference | fail | -0.374558538504 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 96/1799 versus 1593/3742. Score -0.372345198012. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.374558538504. |
| Can | Can all four conditions be affirmed? | No. Follow 28659, 28660. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28659

K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28658](#phase-28658) · Follow [28661](#phase-28661)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00393912987123 | 2815 | Reference 0.15848984, candidate 0.15455071; minimum fitted bin 99. |
| Odd to even Log | pass | 0.00820699098355 | 2815 | Reference 0.47031203, candidate 0.46210504; minimum fitted bin 99. |
| Even to odd Brier | pass | 0.00440112869129 | 2726 | Reference 0.16008922, candidate 0.15568809; minimum fitted bin 118. |
| Even to odd Log | pass | 0.00934369774285 | 2726 | Reference 0.47414986, candidate 0.46480616; minimum fitted bin 118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15848984, candidate 0.15455071; minimum fitted bin 99. Score 0.00393912987123. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47414986, candidate 0.46480616; minimum fitted bin 118. Score 0.00934369774285. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28661. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28660

K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28658](#phase-28658) · Follow [28662](#phase-28662)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0245276740876 | 2815 | Reference 0.17907838, candidate 0.15455071; minimum fitted bin 99. |
| Odd to even Log | pass | 0.0635026716745 | 2815 | Reference 0.52560771, candidate 0.46210504; minimum fitted bin 99. |
| Even to odd Brier | pass | 0.0255793939364 | 2726 | Reference 0.18126749, candidate 0.15568809; minimum fitted bin 118. |
| Even to odd Log | pass | 0.0651824223472 | 2726 | Reference 0.52998859, candidate 0.46480616; minimum fitted bin 118. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17907838, candidate 0.15455071; minimum fitted bin 99. Score 0.0245276740876. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.52998859, candidate 0.46480616; minimum fitted bin 118. Score 0.0651824223472. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28662. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28661

K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28659](#phase-28659)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.00506752488756 | 704 | 96/1799 versus 34/704. |
| 11 versus 01 | fail | -0.144793702595 | 217 | 96/1799 versus 43/217. |
| 11 versus 00 | fail | -0.484035106352 | 1799 | 96/1799 versus 1516/2821. |
| Worst across both unit halves | fail | -0.488206213032 | 99 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 96/1799 versus 34/704. Score 0.00506752488756. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.488206213032. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28662

K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28660](#phase-28660)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00158091057897 | 2815 | Reference 0.18718584, candidate 0.18560493; minimum fitted bin 877. |
| Odd to even Log | pass | 0.00563207601463 | 2815 | Reference 0.55252699, candidate 0.54689491; minimum fitted bin 877. |
| Even to odd Brier | pass | 0.00136403591175 | 2726 | Reference 0.19127261, candidate 0.18990857; minimum fitted bin 922. |
| Even to odd Log | pass | 0.00508913710314 | 2726 | Reference 0.56065919, candidate 0.55557006; minimum fitted bin 922. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18718584, candidate 0.18560493; minimum fitted bin 877. Score 0.00158091057897. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.56065919, candidate 0.55557006; minimum fitted bin 922. Score 0.00508913710314. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28663

K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28664](#phase-28664) / [28665](#phase-28665)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.187532667932 | 875 | 839/875 versus 3599/4666. |
| Odd units | pass | 0.172360553851 | 446 | 428/446 versus 1795/2280. |
| Even units | pass | 0.201964841529 | 429 | 411/429 versus 1804/2386. |
| Equal-unit matched difference | pass | 0.175025240244 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 839/875 versus 3599/4666. Score 0.187532667932. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.175025240244. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28664, 28665. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28664

K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28663](#phase-28663) · Follow [28666](#phase-28666)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00133438399593 | 2815 | Reference 0.15556034, candidate 0.15422596; minimum fitted bin 446. |
| Odd to even Log | pass | 0.00551194273841 | 2815 | Reference 0.47928981, candidate 0.47377787; minimum fitted bin 446. |
| Even to odd Brier | pass | 0.000564676348968 | 2726 | Reference 0.14042613, candidate 0.13986145; minimum fitted bin 429. |
| Even to odd Log | pass | 0.00277009982025 | 2726 | Reference 0.44112126, candidate 0.43835116; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15556034, candidate 0.15422596; minimum fitted bin 446. Score 0.00133438399593. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.44112126, candidate 0.43835116; minimum fitted bin 429. Score 0.00277009982025. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28666. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28665

K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28663](#phase-28663) · Follow [28667](#phase-28667)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0131702113436 | 2815 | Reference 0.16739617, candidate 0.15422596; minimum fitted bin 446. |
| Odd to even Log | pass | 0.0433717438525 | 2815 | Reference 0.51714961, candidate 0.47377787; minimum fitted bin 446. |
| Even to odd Brier | pass | 0.0106704336164 | 2726 | Reference 0.15053189, candidate 0.13986145; minimum fitted bin 429. |
| Even to odd Log | pass | 0.0396851412133 | 2726 | Reference 0.4780363, candidate 0.43835116; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16739617, candidate 0.15422596; minimum fitted bin 446. Score 0.0131702113436. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4780363, candidate 0.43835116; minimum fitted bin 429. Score 0.0396851412133. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28667. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28666

K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28664](#phase-28664)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.056522990523 | 875 | 839/875 versus 1469/1628. |
| 11 versus 01 | pass | 0.208630076554 | 875 | 839/875 versus 826/1101. |
| 11 versus 00 | pass | 0.285651154215 | 875 | 839/875 versus 1304/1937. |
| Worst across both unit halves | pass | 0.0425428100095 | 429 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 839/875 versus 1469/1628. Score 0.056522990523. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0425428100095. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28667

K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28665](#phase-28665)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000211692257381 | 2815 | Reference 0.16494438, candidate 0.16473268; minimum fitted bin 446. |
| Odd to even Log | pass | 0.00113413998452 | 2815 | Reference 0.50750123, candidate 0.50636709; minimum fitted bin 446. |
| Even to odd Brier | pass | 0.0003771229803 | 2726 | Reference 0.1478792, candidate 0.14750207; minimum fitted bin 429. |
| Even to odd Log | pass | 0.00176195206414 | 2726 | Reference 0.46857024, candidate 0.46680829; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16494438, candidate 0.16473268; minimum fitted bin 446. Score 0.000211692257381. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46857024, candidate 0.46680829; minimum fitted bin 429. Score 0.00176195206414. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28668

K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28669](#phase-28669) / [28670](#phase-28670)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0457069377258 | 875 | 85/875 versus 240/4666. |
| Odd units | pass | 0.0461667060027 | 446 | 38/446 versus 89/2280. |
| Even units | pass | 0.0462712755253 | 429 | 47/429 versus 151/2386. |
| Equal-unit matched difference | pass | 0.0625228016209 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 85/875 versus 240/4666. Score 0.0457069377258. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.0625228016209. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28669, 28670. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28669

K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28668](#phase-28668) · Follow [28671](#phase-28671)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000985516263702 | 2815 | Reference 0.065934919, candidate 0.064949402; minimum fitted bin 446. |
| Odd to even Log | pass | 0.00449698178885 | 2815 | Reference 0.25982547, candidate 0.25532848; minimum fitted bin 446. |
| Even to odd Brier | pass | 0.00114483490309 | 2726 | Reference 0.044994824, candidate 0.043849989; minimum fitted bin 429. |
| Even to odd Log | pass | 0.0106155172452 | 2726 | Reference 0.19329216, candidate 0.18267665; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065934919, candidate 0.064949402; minimum fitted bin 446. Score 0.000985516263702. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19329216, candidate 0.18267665; minimum fitted bin 429. Score 0.0106155172452. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28671. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28670

K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28668](#phase-28668) · Follow [28672](#phase-28672)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.64893529905e-05 | 2815 | Reference 0.064995892, candidate 0.064949402; minimum fitted bin 446. |
| Odd to even Log | pass | 0.000629037183576 | 2815 | Reference 0.25595752, candidate 0.25532848; minimum fitted bin 446. |
| Even to odd Brier | pass | 1.69230235378e-05 | 2726 | Reference 0.043866912, candidate 0.043849989; minimum fitted bin 429. |
| Even to odd Log | pass | 0.000298051511801 | 2726 | Reference 0.1829747, candidate 0.18267665; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064995892, candidate 0.064949402; minimum fitted bin 446. Score 4.64893529905e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.1829747, candidate 0.18267665; minimum fitted bin 429. Score 0.000298051511801. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28672. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28671

K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28669](#phase-28669)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0566023166023 | 875 | 85/875 versus 66/1628. |
| 11 versus 01 | fail | -0.00912417282989 | 875 | 85/875 versus 117/1101. |
| 11 versus 00 | pass | 0.0677159082528 | 875 | 85/875 versus 57/1937. |
| Worst across both unit halves | fail | -0.0123591818878 | 429 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 85/875 versus 66/1628. Score 0.0566023166023. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0123591818878. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28672

K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28670](#phase-28670)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -2.1244231678e-05 | 2815 | Reference 0.065745787, candidate 0.065767031; minimum fitted bin 446. |
| Odd to even Log | fail | -0.000183837301812 | 2815 | Reference 0.25828326, candidate 0.2584671; minimum fitted bin 446. |
| Even to odd Brier | pass | 3.5696078213e-06 | 2726 | Reference 0.044783948, candidate 0.044780379; minimum fitted bin 429. |
| Even to odd Log | pass | 2.55820888005e-05 | 2726 | Reference 0.19166962, candidate 0.19164403; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065745787, candidate 0.065767031; minimum fitted bin 446. Score -2.1244231678e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19166962, candidate 0.19164403; minimum fitted bin 429. Score 2.55820888005e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).
