# Ion hydration and experience · individual phases

## Phase 28323

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28324](#phase-28324) / [28325](#phase-28325)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0865442065107 | 1325 | 149/1325 versus 873/4387. |
| Odd units | fail | -0.0611133212113 | 669 | 89/669 versus 418/2153. |
| Even units | fail | -0.112207131471 | 656 | 60/656 versus 455/2234. |
| Equal-unit matched difference | fail | -0.0463458252613 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 149/1325 versus 873/4387. Score -0.0865442065107. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 84 eligible of 91 units. Score -0.0463458252613. |
| Can | Can all four conditions be affirmed? | No. Follow 28324, 28325. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28324

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28323](#phase-28323) · Follow [28326](#phase-28326)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00493218590735 | 2890 | Reference 0.13813322, candidate 0.13320104; minimum fitted bin 502. |
| Odd to even Log | pass | 0.0119673841274 | 2890 | Reference 0.43921699, candidate 0.42724961; minimum fitted bin 502. |
| Even to odd Brier | pass | 0.00928971117242 | 2822 | Reference 0.1419385, candidate 0.13264879; minimum fitted bin 550. |
| Even to odd Log | pass | 0.0241708569447 | 2822 | Reference 0.45281387, candidate 0.42864301; minimum fitted bin 550. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13813322, candidate 0.13320104; minimum fitted bin 502. Score 0.00493218590735. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45281387, candidate 0.42864301; minimum fitted bin 550. Score 0.0241708569447. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28326. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28325

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28323](#phase-28323) · Follow [28327](#phase-28327)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0116079443447 | 2890 | Reference 0.14480898, candidate 0.13320104; minimum fitted bin 502. |
| Odd to even Log | pass | 0.0358418700562 | 2890 | Reference 0.46309148, candidate 0.42724961; minimum fitted bin 502. |
| Even to odd Brier | pass | 0.0100364705558 | 2822 | Reference 0.14268526, candidate 0.13264879; minimum fitted bin 550. |
| Even to odd Log | pass | 0.0264849013574 | 2822 | Reference 0.45512791, candidate 0.42864301; minimum fitted bin 550. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14480898, candidate 0.13320104; minimum fitted bin 502. Score 0.0116079443447. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.45512791, candidate 0.42864301; minimum fitted bin 550. Score 0.0264849013574. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28327. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28326

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28324](#phase-28324)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.035427597785 | 1325 | 149/1325 versus 116/1506. |
| 11 versus 01 | fail | -0.311501542435 | 1052 | 149/1325 versus 446/1052. |
| 11 versus 00 | fail | -0.0575854420913 | 1325 | 149/1325 versus 311/1829. |
| Worst across both unit halves | fail | -0.31399113082 | 502 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 149/1325 versus 116/1506. Score 0.035427597785. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.31399113082. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28327

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28325](#phase-28325)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.91461239563e-05 | 2890 | Reference 0.1454154, candidate 0.14539625; minimum fitted bin 669. |
| Odd to even Log | pass | 7.32854837716e-05 | 2890 | Reference 0.46503059, candidate 0.4649573; minimum fitted bin 669. |
| Even to odd Brier | pass | 1.61311017016e-07 | 2822 | Reference 0.14671506, candidate 0.1467149; minimum fitted bin 656. |
| Even to odd Log | pass | 1.5178944095e-06 | 2822 | Reference 0.46848734, candidate 0.46848582; minimum fitted bin 656. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.1454154, candidate 0.14539625; minimum fitted bin 669. Score 1.91461239563e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46848734, candidate 0.46848582; minimum fitted bin 656. Score 1.5178944095e-06. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28328

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28329](#phase-28329) / [28330](#phase-28330)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.288307735978 | 1325 | 36/1325 versus 1384/4387. |
| Odd units | fail | -0.289819121232 | 669 | 23/669 versus 698/2153. |
| Even units | fail | -0.287255442496 | 656 | 13/656 versus 686/2234. |
| Equal-unit matched difference | fail | -0.305480404837 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 36/1325 versus 1384/4387. Score -0.288307735978. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 84 eligible of 91 units. Score -0.305480404837. |
| Can | Can all four conditions be affirmed? | No. Follow 28329, 28330. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28329

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28328](#phase-28328) · Follow [28331](#phase-28331)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0253782971194 | 2890 | Reference 0.18334841, candidate 0.15797012; minimum fitted bin 502. |
| Odd to even Log | pass | 0.0817402150495 | 2890 | Reference 0.55317258, candidate 0.47143236; minimum fitted bin 502. |
| Even to odd Brier | pass | 0.0321033512499 | 2822 | Reference 0.19047464, candidate 0.15837128; minimum fitted bin 550. |
| Even to odd Log | pass | 0.0983148212493 | 2822 | Reference 0.56902647, candidate 0.47071165; minimum fitted bin 550. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18334841, candidate 0.15797012; minimum fitted bin 502. Score 0.0253782971194. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56902647, candidate 0.47071165; minimum fitted bin 550. Score 0.0983148212493. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28331. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28330

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28328](#phase-28328) · Follow [28332](#phase-28332)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000696348591708 | 2890 | Reference 0.15866646, candidate 0.15797012; minimum fitted bin 502. |
| Odd to even Log | pass | 0.00384994485901 | 2890 | Reference 0.47528231, candidate 0.47143236; minimum fitted bin 502. |
| Even to odd Brier | pass | 7.71396921407e-05 | 2822 | Reference 0.15844842, candidate 0.15837128; minimum fitted bin 550. |
| Even to odd Log | fail | -0.00143871748321 | 2822 | Reference 0.46927293, candidate 0.47071165; minimum fitted bin 550. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log, Even to odd Brier. Failed: Even to odd Log. Pass. Reference 0.15866646, candidate 0.15797012; minimum fitted bin 502. Score 0.000696348591708. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.46927293, candidate 0.47071165; minimum fitted bin 550. Score -0.00143871748321. |
| Can | Can all four conditions be affirmed? | No. Follow 28332. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28331

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28329](#phase-28329)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.391820892531 | 1325 | 36/1325 versus 631/1506. |
| 11 versus 01 | fail | -0.0469746753713 | 1052 | 36/1325 versus 78/1052. |
| 11 versus 00 | fail | -0.341884316618 | 1325 | 36/1325 versus 675/1829. |
| Worst across both unit halves | fail | -0.396389559618 | 502 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 36/1325 versus 631/1506. Score -0.391820892531. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.396389559618. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28332

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28330](#phase-28330)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00111571453232 | 2890 | Reference 0.17269236, candidate 0.17157665; minimum fitted bin 669. |
| Odd to even Log | pass | 0.00482284924142 | 2890 | Reference 0.52090593, candidate 0.51608308; minimum fitted bin 669. |
| Even to odd Brier | pass | 0.0010155824121 | 2822 | Reference 0.17912901, candidate 0.17811342; minimum fitted bin 656. |
| Even to odd Log | pass | 0.00498320601624 | 2822 | Reference 0.53396375, candidate 0.52898054; minimum fitted bin 656. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17269236, candidate 0.17157665; minimum fitted bin 669. Score 0.00111571453232. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.53396375, candidate 0.52898054; minimum fitted bin 656. Score 0.00498320601624. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28333

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28334](#phase-28334) / [28335](#phase-28335)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.335468822374 | 1189 | 1121/1189 versus 2747/4523. |
| Odd units | pass | 0.324889416894 | 634 | 596/634 versus 1346/2188. |
| Even units | pass | 0.345945945946 | 555 | 525/555 versus 1401/2335. |
| Equal-unit matched difference | pass | 0.245765870699 | 81 | 81 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1121/1189 versus 2747/4523. Score 0.335468822374. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 81 eligible of 91 units. Score 0.245765870699. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28334, 28335. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28334

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28333](#phase-28333) · Follow [28336](#phase-28336)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00221204138359 | 2890 | Reference 0.15947662, candidate 0.15726458; minimum fitted bin 567. |
| Odd to even Log | pass | 0.00488425038616 | 2890 | Reference 0.4796348, candidate 0.47475055; minimum fitted bin 567. |
| Even to odd Brier | pass | 0.0016891802018 | 2822 | Reference 0.16094399, candidate 0.15925481; minimum fitted bin 555. |
| Even to odd Log | pass | 0.00447400524251 | 2822 | Reference 0.48607402, candidate 0.48160001; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15947662, candidate 0.15726458; minimum fitted bin 567. Score 0.00221204138359. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.48607402, candidate 0.48160001; minimum fitted bin 555. Score 0.00447400524251. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28336. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28335

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28333](#phase-28333) · Follow [28337](#phase-28337)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0643148237071 | 2890 | Reference 0.2215794, candidate 0.15726458; minimum fitted bin 567. |
| Odd to even Log | pass | 0.160396992981 | 2890 | Reference 0.63514754, candidate 0.47475055; minimum fitted bin 567. |
| Even to odd Brier | pass | 0.0538661254534 | 2822 | Reference 0.21312093, candidate 0.15925481; minimum fitted bin 555. |
| Even to odd Log | pass | 0.135527438885 | 2822 | Reference 0.61712745, candidate 0.48160001; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.2215794, candidate 0.15726458; minimum fitted bin 567. Score 0.0643148237071. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61712745, candidate 0.48160001; minimum fitted bin 555. Score 0.135527438885. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28337. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28336

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28334](#phase-28334)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0365971466006 | 1189 | 1121/1189 versus 1488/1642. |
| 11 versus 01 | pass | 0.433703122998 | 1189 | 1121/1189 versus 615/1208. |
| 11 versus 00 | pass | 0.55787184477 | 1189 | 1121/1189 versus 644/1673. |
| Worst across both unit halves | pass | 0.0281708552567 | 555 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1121/1189 versus 1488/1642. Score 0.0365971466006. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0281708552567. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28337

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28335](#phase-28335)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000879617433511 | 2890 | Reference 0.20923846, candidate 0.20835884; minimum fitted bin 634. |
| Odd to even Log | pass | 0.00307097788059 | 2890 | Reference 0.60329834, candidate 0.60022736; minimum fitted bin 634. |
| Even to odd Brier | pass | 0.00128038123724 | 2822 | Reference 0.20051118, candidate 0.1992308; minimum fitted bin 555. |
| Even to odd Log | pass | 0.00429908188397 | 2822 | Reference 0.58488136, candidate 0.58058228; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20923846, candidate 0.20835884; minimum fitted bin 634. Score 0.000879617433511. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58488136, candidate 0.58058228; minimum fitted bin 555. Score 0.00429908188397. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28338

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28339](#phase-28339) / [28340](#phase-28340)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0655738253617 | 1189 | 151/1189 versus 871/4523. |
| Odd units | fail | -0.0526978240936 | 634 | 88/634 versus 419/2188. |
| Even units | fail | -0.0800625036171 | 555 | 63/555 versus 452/2335. |
| Equal-unit matched difference | fail | -0.0244210939276 | 81 | 81 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 151/1189 versus 871/4523. Score -0.0655738253617. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 81 eligible of 91 units. Score -0.0244210939276. |
| Can | Can all four conditions be affirmed? | No. Follow 28339, 28340. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28339

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28338](#phase-28338) · Follow [28341](#phase-28341)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00762087190253 | 2890 | Reference 0.13813322, candidate 0.13051235; minimum fitted bin 567. |
| Odd to even Log | pass | 0.0208374526939 | 2890 | Reference 0.43921699, candidate 0.41837954; minimum fitted bin 567. |
| Even to odd Brier | pass | 0.00695711811006 | 2822 | Reference 0.1419385, candidate 0.13498139; minimum fitted bin 555. |
| Even to odd Log | pass | 0.0193635784597 | 2822 | Reference 0.45281387, candidate 0.43345029; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13813322, candidate 0.13051235; minimum fitted bin 567. Score 0.00762087190253. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45281387, candidate 0.43345029; minimum fitted bin 555. Score 0.0193635784597. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28341. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28340

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28338](#phase-28338) · Follow [28342](#phase-28342)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0101433397305 | 2890 | Reference 0.14065569, candidate 0.13051235; minimum fitted bin 567. |
| Odd to even Log | pass | 0.0307786088367 | 2890 | Reference 0.44915815, candidate 0.41837954; minimum fitted bin 567. |
| Even to odd Brier | pass | 0.00770552398285 | 2822 | Reference 0.14268691, candidate 0.13498139; minimum fitted bin 555. |
| Even to odd Log | pass | 0.0216501017017 | 2822 | Reference 0.45510039, candidate 0.43345029; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14065569, candidate 0.13051235; minimum fitted bin 567. Score 0.0101433397305. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.45510039, candidate 0.43345029; minimum fitted bin 555. Score 0.0216501017017. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28342. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28341

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28339](#phase-28339)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0575699494657 | 1189 | 151/1189 versus 114/1642. |
| 11 versus 01 | fail | -0.272836960215 | 1189 | 151/1189 versus 483/1208. |
| 11 versus 00 | fail | -0.0367801680779 | 1189 | 151/1189 versus 274/1673. |
| Worst across both unit halves | fail | -0.290542648733 | 555 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 151/1189 versus 114/1642. Score 0.0575699494657. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.290542648733. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28342

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28340](#phase-28340)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 8.68999457951e-06 | 2890 | Reference 0.14590804, candidate 0.14589935; minimum fitted bin 634. |
| Odd to even Log | pass | 3.26408980399e-05 | 2890 | Reference 0.46677067, candidate 0.46673803; minimum fitted bin 634. |
| Even to odd Brier | pass | 3.93294108994e-06 | 2822 | Reference 0.14693429, candidate 0.14693036; minimum fitted bin 555. |
| Even to odd Log | pass | 1.61899560443e-05 | 2822 | Reference 0.46928376, candidate 0.46926757; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14590804, candidate 0.14589935; minimum fitted bin 634. Score 8.68999457951e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46928376, candidate 0.46926757; minimum fitted bin 555. Score 1.61899560443e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28343

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28344](#phase-28344) / [28345](#phase-28345)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.347759242686 | 1189 | 623/1189 versus 797/4523. |
| Odd units | pass | 0.354008673637 | 634 | 336/634 versus 385/2188. |
| Even units | pass | 0.340671720972 | 555 | 287/555 versus 412/2335. |
| Equal-unit matched difference | pass | 0.352784225918 | 81 | 81 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 623/1189 versus 797/4523. Score 0.347759242686. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 81 eligible of 91 units. Score 0.352784225918. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28344, 28345. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28344

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28343](#phase-28343) · Follow [28346](#phase-28346)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.052811418022 | 2890 | Reference 0.18334841, candidate 0.13053699; minimum fitted bin 567. |
| Odd to even Log | pass | 0.154414831615 | 2890 | Reference 0.55317258, candidate 0.39875774; minimum fitted bin 567. |
| Even to odd Brier | pass | 0.0524011894029 | 2822 | Reference 0.19047464, candidate 0.13807345; minimum fitted bin 555. |
| Even to odd Log | pass | 0.148860727517 | 2822 | Reference 0.56902647, candidate 0.42016574; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18334841, candidate 0.13053699; minimum fitted bin 567. Score 0.052811418022. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56902647, candidate 0.42016574; minimum fitted bin 555. Score 0.148860727517. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28346. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28345

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28343](#phase-28343) · Follow [28347](#phase-28347)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000222825450859 | 2890 | Reference 0.13075982, candidate 0.13053699; minimum fitted bin 567. |
| Odd to even Log | pass | 0.00322905390818 | 2890 | Reference 0.4019868, candidate 0.39875774; minimum fitted bin 567. |
| Even to odd Brier | pass | 0.000548708953161 | 2822 | Reference 0.13862215, candidate 0.13807345; minimum fitted bin 555. |
| Even to odd Log | pass | 0.00528251044245 | 2822 | Reference 0.42544825, candidate 0.42016574; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13075982, candidate 0.13053699; minimum fitted bin 567. Score 0.000222825450859. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42544825, candidate 0.42016574; minimum fitted bin 555. Score 0.00528251044245. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28347. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28346

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28344](#phase-28344)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.497173132931 | 1189 | 623/1189 versus 44/1642. |
| 11 versus 01 | pass | 0.0132081330519 | 1189 | 623/1189 versus 617/1208. |
| 11 versus 00 | pass | 0.442678628612 | 1189 | 623/1189 versus 136/1673. |
| Worst across both unit halves | pass | 0.0038565866959 | 555 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 623/1189 versus 44/1642. Score 0.497173132931. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0038565866959. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28347

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28345](#phase-28345)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000135851757881 | 2890 | Reference 0.16958497, candidate 0.16972082; minimum fitted bin 634. |
| Odd to even Log | fail | -0.000213240737813 | 2890 | Reference 0.51943164, candidate 0.51964488; minimum fitted bin 634. |
| Even to odd Brier | fail | -0.000308258003985 | 2822 | Reference 0.17433167, candidate 0.17463993; minimum fitted bin 555. |
| Even to odd Log | fail | -0.00061304374398 | 2822 | Reference 0.52915968, candidate 0.52977273; minimum fitted bin 555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.16958497, candidate 0.16972082; minimum fitted bin 634. Score -0.000135851757881. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.52915968, candidate 0.52977273; minimum fitted bin 555. Score -0.00061304374398. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28348

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28349](#phase-28349) / [28350](#phase-28350)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.345777686881 | 1289 | 1218/1289 versus 2650/4423. |
| Odd units | pass | 0.313018087999 | 670 | 621/670 versus 1321/2152. |
| Even units | pass | 0.379254048909 | 619 | 597/619 versus 1329/2271. |
| Equal-unit matched difference | pass | 0.258648228453 | 83 | 83 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1218/1289 versus 2650/4423. Score 0.345777686881. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 83 eligible of 91 units. Score 0.258648228453. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28349, 28350. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28349

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28348](#phase-28348) · Follow [28351](#phase-28351)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0120859908666 | 2890 | Reference 0.16524754, candidate 0.15316155; minimum fitted bin 329. |
| Odd to even Log | pass | 0.0277617174079 | 2890 | Reference 0.49615502, candidate 0.4683933; minimum fitted bin 329. |
| Even to odd Brier | pass | 0.00833840848801 | 2822 | Reference 0.16515131, candidate 0.1568129; minimum fitted bin 372. |
| Even to odd Log | pass | 0.0163008222324 | 2822 | Reference 0.49988166, candidate 0.48358084; minimum fitted bin 372. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16524754, candidate 0.15316155; minimum fitted bin 329. Score 0.0120859908666. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.49988166, candidate 0.48358084; minimum fitted bin 372. Score 0.0163008222324. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28351. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28350

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28348](#phase-28348) · Follow [28352](#phase-28352)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0499316089004 | 2890 | Reference 0.20309316, candidate 0.15316155; minimum fitted bin 329. |
| Odd to even Log | pass | 0.120804579222 | 2890 | Reference 0.58919788, candidate 0.4683933; minimum fitted bin 329. |
| Even to odd Brier | pass | 0.0454272291565 | 2822 | Reference 0.20224013, candidate 0.1568129; minimum fitted bin 372. |
| Even to odd Log | pass | 0.105840503333 | 2822 | Reference 0.58942134, candidate 0.48358084; minimum fitted bin 372. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20309316, candidate 0.15316155; minimum fitted bin 329. Score 0.0499316089004. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.58942134, candidate 0.48358084; minimum fitted bin 372. Score 0.105840503333. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28352. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28351

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28349](#phase-28349)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0703867062991 | 1289 | 1218/1289 versus 1401/1602. |
| 11 versus 01 | pass | 0.25732938316 | 701 | 1218/1289 versus 482/701. |
| 11 versus 00 | pass | 0.583126088675 | 1289 | 1218/1289 versus 767/2120. |
| Worst across both unit halves | pass | 0.0554371002132 | 329 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1218/1289 versus 1401/1602. Score 0.0703867062991. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0554371002132. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28352

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28350](#phase-28350)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00098511700526 | 2890 | Reference 0.2067859, candidate 0.20580079; minimum fitted bin 670. |
| Odd to even Log | pass | 0.00332331622585 | 2890 | Reference 0.59728877, candidate 0.59396546; minimum fitted bin 670. |
| Even to odd Brier | pass | 0.00139518260937 | 2822 | Reference 0.1999318, candidate 0.19853661; minimum fitted bin 619. |
| Even to odd Log | pass | 0.00495624435068 | 2822 | Reference 0.58317601, candidate 0.57821977; minimum fitted bin 619. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.2067859, candidate 0.20580079; minimum fitted bin 670. Score 0.00098511700526. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58317601, candidate 0.57821977; minimum fitted bin 619. Score 0.00495624435068. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28353

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28354](#phase-28354) / [28355](#phase-28355)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0737687737437 | 1289 | 157/1289 versus 865/4423. |
| Odd units | fail | -0.0398726627088 | 670 | 100/670 versus 407/2152. |
| Even units | fail | -0.109589265224 | 619 | 57/619 versus 458/2271. |
| Equal-unit matched difference | fail | -0.028188884154 | 83 | 83 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 157/1289 versus 865/4423. Score -0.0737687737437. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 83 eligible of 91 units. Score -0.028188884154. |
| Can | Can all four conditions be affirmed? | No. Follow 28354, 28355. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28354

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28353](#phase-28353) · Follow [28356](#phase-28356)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00134754860355 | 2890 | Reference 0.13790181, candidate 0.13924936; minimum fitted bin 329. |
| Odd to even Log | fail | -0.00325493937149 | 2890 | Reference 0.43845651, candidate 0.44171145; minimum fitted bin 329. |
| Even to odd Brier | pass | 0.00176138453294 | 2822 | Reference 0.14150032, candidate 0.13973893; minimum fitted bin 372. |
| Even to odd Log | pass | 0.00594901003297 | 2822 | Reference 0.45169841, candidate 0.4457494; minimum fitted bin 372. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.13790181, candidate 0.13924936; minimum fitted bin 329. Score -0.00134754860355. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45169841, candidate 0.4457494; minimum fitted bin 372. Score 0.00594901003297. |
| Can | Can all four conditions be affirmed? | No. Follow 28356. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28355

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28353](#phase-28353) · Follow [28357](#phase-28357)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00877036100725 | 2890 | Reference 0.14801972, candidate 0.13924936; minimum fitted bin 329. |
| Odd to even Log | pass | 0.0320301551764 | 2890 | Reference 0.4737416, candidate 0.44171145; minimum fitted bin 329. |
| Even to odd Brier | pass | 0.00789793990278 | 2822 | Reference 0.14763687, candidate 0.13973893; minimum fitted bin 372. |
| Even to odd Log | pass | 0.0260011205037 | 2822 | Reference 0.47175052, candidate 0.4457494; minimum fitted bin 372. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14801972, candidate 0.13924936; minimum fitted bin 329. Score 0.00877036100725. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.47175052, candidate 0.4457494; minimum fitted bin 372. Score 0.0260011205037. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28357. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28356

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28354](#phase-28354)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0512630158772 | 1289 | 157/1289 versus 113/1602. |
| 11 versus 01 | fail | -0.226274334902 | 701 | 157/1289 versus 244/701. |
| 11 versus 00 | fail | -0.117822796668 | 1289 | 157/1289 versus 508/2120. |
| Worst across both unit halves | fail | -0.242843533094 | 329 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 157/1289 versus 113/1602. Score 0.0512630158772. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.242843533094. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28357

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28355](#phase-28355)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 7.89910625917e-06 | 2890 | Reference 0.14578674, candidate 0.14577884; minimum fitted bin 670. |
| Odd to even Log | pass | 2.89166431867e-05 | 2890 | Reference 0.46636762, candidate 0.4663387; minimum fitted bin 670. |
| Even to odd Brier | fail | -2.09977374733e-05 | 2822 | Reference 0.14713972, candidate 0.14716072; minimum fitted bin 619. |
| Even to odd Log | fail | -9.06633312335e-05 | 2822 | Reference 0.47005565, candidate 0.47014631; minimum fitted bin 619. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.14578674, candidate 0.14577884; minimum fitted bin 670. Score 7.89910625917e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.47005565, candidate 0.47014631; minimum fitted bin 619. Score -9.06633312335e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28358

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28359](#phase-28359) / [28360](#phase-28360)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.271956643871 | 1289 | 49/1289 versus 1371/4423. |
| Odd units | fail | -0.2782777562 | 670 | 29/670 versus 692/2152. |
| Even units | fail | -0.266677052589 | 619 | 20/619 versus 679/2271. |
| Equal-unit matched difference | fail | -0.283881257335 | 83 | 83 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 49/1289 versus 1371/4423. Score -0.271956643871. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 83 eligible of 91 units. Score -0.283881257335. |
| Can | Can all four conditions be affirmed? | No. Follow 28359, 28360. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28359

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28358](#phase-28358) · Follow [28361](#phase-28361)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0303289388248 | 2890 | Reference 0.18172391, candidate 0.15139497; minimum fitted bin 329. |
| Odd to even Log | pass | 0.0948852045085 | 2890 | Reference 0.54874102, candidate 0.45385581; minimum fitted bin 329. |
| Even to odd Brier | pass | 0.0331073047669 | 2822 | Reference 0.1885815, candidate 0.15547419; minimum fitted bin 372. |
| Even to odd Log | pass | 0.101902020707 | 2822 | Reference 0.56396227, candidate 0.46206025; minimum fitted bin 372. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18172391, candidate 0.15139497; minimum fitted bin 329. Score 0.0303289388248. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56396227, candidate 0.46206025; minimum fitted bin 372. Score 0.101902020707. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28361. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28360

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28358](#phase-28358) · Follow [28362](#phase-28362)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00856658931238 | 2890 | Reference 0.15996156, candidate 0.15139497; minimum fitted bin 329. |
| Odd to even Log | pass | 0.0179869882777 | 2890 | Reference 0.4718428, candidate 0.45385581; minimum fitted bin 329. |
| Even to odd Brier | pass | 0.00777034993826 | 2822 | Reference 0.16324454, candidate 0.15547419; minimum fitted bin 372. |
| Even to odd Log | pass | 0.0173516695127 | 2822 | Reference 0.47941192, candidate 0.46206025; minimum fitted bin 372. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15996156, candidate 0.15139497; minimum fitted bin 329. Score 0.00856658931238. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.47941192, candidate 0.46206025; minimum fitted bin 372. Score 0.0173516695127. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28362. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28361

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28359](#phase-28359)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.454495398982 | 1289 | 49/1289 versus 789/1602. |
| 11 versus 01 | pass | 0.0223220955545 | 701 | 49/1289 versus 11/701. |
| 11 versus 00 | fail | -0.231325658328 | 1289 | 49/1289 versus 571/2120. |
| Worst across both unit halves | fail | -0.458503470588 | 329 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 49/1289 versus 789/1602. Score -0.454495398982. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.458503470588. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28362

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28360](#phase-28360)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000851515253367 | 2890 | Reference 0.17443821, candidate 0.17358669; minimum fitted bin 670. |
| Odd to even Log | pass | 0.00354100053431 | 2890 | Reference 0.52632199, candidate 0.52278099; minimum fitted bin 670. |
| Even to odd Brier | pass | 0.000792774758126 | 2822 | Reference 0.18029068, candidate 0.1794979; minimum fitted bin 619. |
| Even to odd Log | pass | 0.00364317519702 | 2822 | Reference 0.53777804, candidate 0.53413486; minimum fitted bin 619. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17443821, candidate 0.17358669; minimum fitted bin 670. Score 0.000851515253367. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.53777804, candidate 0.53413486; minimum fitted bin 619. Score 0.00364317519702. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28363

Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28364](#phase-28364) / [28365](#phase-28365)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.31187947367 | 1367 | 1250/1367 versus 2618/4345. |
| Odd units | pass | 0.301210806903 | 714 | 652/714 versus 1290/2108. |
| Even units | pass | 0.322121140967 | 653 | 598/653 versus 1328/2237. |
| Equal-unit matched difference | pass | 0.218443489983 | 82 | 82 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1250/1367 versus 2618/4345. Score 0.31187947367. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 82 eligible of 91 units. Score 0.218443489983. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28364, 28365. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28364

Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28363](#phase-28363) · Follow [28366](#phase-28366)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00537109463385 | 2890 | Reference 0.16524754, candidate 0.15987644; minimum fitted bin 300. |
| Odd to even Log | pass | 0.0104466056022 | 2890 | Reference 0.49615502, candidate 0.48570841; minimum fitted bin 300. |
| Even to odd Brier | pass | 0.00778133231606 | 2822 | Reference 0.16515131, candidate 0.15736998; minimum fitted bin 317. |
| Even to odd Log | pass | 0.0157604415335 | 2822 | Reference 0.49988166, candidate 0.48412122; minimum fitted bin 317. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16524754, candidate 0.15987644; minimum fitted bin 300. Score 0.00537109463385. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.49988166, candidate 0.48412122; minimum fitted bin 317. Score 0.0157604415335. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28366. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28365

Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28363](#phase-28363) · Follow [28367](#phase-28367)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0498570710458 | 2890 | Reference 0.20973351, candidate 0.15987644; minimum fitted bin 300. |
| Odd to even Log | pass | 0.120956190242 | 2890 | Reference 0.6066646, candidate 0.48570841; minimum fitted bin 300. |
| Even to odd Brier | pass | 0.0433292887769 | 2822 | Reference 0.20069926, candidate 0.15736998; minimum fitted bin 317. |
| Even to odd Log | pass | 0.101815724327 | 2822 | Reference 0.58593695, candidate 0.48412122; minimum fitted bin 317. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20973351, candidate 0.15987644; minimum fitted bin 300. Score 0.0498570710458. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.58593695, candidate 0.48412122; minimum fitted bin 317. Score 0.101815724327. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28367. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28366

Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28364](#phase-28364)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0161171559846 | 1367 | 1250/1367 versus 1369/1524. |
| 11 versus 01 | pass | 0.24990544663 | 617 | 1250/1367 versus 410/617. |
| 11 versus 00 | pass | 0.533739612887 | 1367 | 1250/1367 versus 839/2204. |
| Worst across both unit halves | fail | -0.0018090638305 | 300 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 1250/1367 versus 1369/1524. Score 0.0161171559846. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0018090638305. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28367

Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28365](#phase-28365)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000612320921361 | 2890 | Reference 0.20961961, candidate 0.20900729; minimum fitted bin 714. |
| Odd to even Log | pass | 0.0020079017629 | 2890 | Reference 0.60490138, candidate 0.60289347; minimum fitted bin 714. |
| Even to odd Brier | pass | 0.000892914865931 | 2822 | Reference 0.20148096, candidate 0.20058804; minimum fitted bin 653. |
| Even to odd Log | pass | 0.00278424308283 | 2822 | Reference 0.58801318, candidate 0.58522894; minimum fitted bin 653. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20961961, candidate 0.20900729; minimum fitted bin 714. Score 0.000612320921361. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58801318, candidate 0.58522894; minimum fitted bin 653. Score 0.00278424308283. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28368

Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28369](#phase-28369) / [28370](#phase-28370)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0698041876452 | 1367 | 172/1367 versus 850/4345. |
| Odd units | fail | -0.0548929249119 | 714 | 99/714 versus 408/2108. |
| Even units | fail | -0.0857943222745 | 653 | 73/653 versus 442/2237. |
| Equal-unit matched difference | fail | -0.0312183904314 | 82 | 82 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 172/1367 versus 850/4345. Score -0.0698041876452. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 82 eligible of 91 units. Score -0.0312183904314. |
| Can | Can all four conditions be affirmed? | No. Follow 28369, 28370. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28369

Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28368](#phase-28368) · Follow [28371](#phase-28371)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00240773134549 | 2890 | Reference 0.13790181, candidate 0.13549408; minimum fitted bin 300. |
| Odd to even Log | pass | 0.00759562847221 | 2890 | Reference 0.43845651, candidate 0.43086088; minimum fitted bin 300. |
| Even to odd Brier | pass | 0.00245262117329 | 2822 | Reference 0.14150032, candidate 0.1390477; minimum fitted bin 317. |
| Even to odd Log | pass | 0.00724608675272 | 2822 | Reference 0.45169841, candidate 0.44445232; minimum fitted bin 317. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13790181, candidate 0.13549408; minimum fitted bin 300. Score 0.00240773134549. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45169841, candidate 0.44445232; minimum fitted bin 317. Score 0.00724608675272. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28371. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28370

Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28368](#phase-28368) · Follow [28372](#phase-28372)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.010702426385 | 2890 | Reference 0.14619651, candidate 0.13549408; minimum fitted bin 300. |
| Odd to even Log | pass | 0.0369508237229 | 2890 | Reference 0.4678117, candidate 0.43086088; minimum fitted bin 300. |
| Even to odd Brier | pass | 0.00782070229 | 2822 | Reference 0.1468684, candidate 0.1390477; minimum fitted bin 317. |
| Even to odd Log | pass | 0.0247077707591 | 2822 | Reference 0.46916009, candidate 0.44445232; minimum fitted bin 317. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14619651, candidate 0.13549408; minimum fitted bin 300. Score 0.010702426385. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.46916009, candidate 0.44445232; minimum fitted bin 317. Score 0.0247077707591. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28372. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28371

Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28369](#phase-28369)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0615185080651 | 1367 | 172/1367 versus 98/1524. |
| 11 versus 01 | fail | -0.259914469215 | 617 | 172/1367 versus 238/617. |
| 11 versus 00 | fail | -0.107389371191 | 1367 | 172/1367 versus 514/2204. |
| Worst across both unit halves | fail | -0.276220887822 | 300 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 172/1367 versus 98/1524. Score 0.0615185080651. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.276220887822. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28372

Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28370](#phase-28370)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.04371281375e-05 | 2890 | Reference 0.14576258, candidate 0.14575215; minimum fitted bin 714. |
| Odd to even Log | pass | 3.9358275387e-05 | 2890 | Reference 0.46626553, candidate 0.46622617; minimum fitted bin 714. |
| Even to odd Brier | pass | 3.90551026902e-06 | 2822 | Reference 0.14684687, candidate 0.14684296; minimum fitted bin 653. |
| Even to odd Log | pass | 1.64034765595e-05 | 2822 | Reference 0.46897741, candidate 0.46896101; minimum fitted bin 653. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14576258, candidate 0.14575215; minimum fitted bin 714. Score 1.04371281375e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46897741, candidate 0.46896101; minimum fitted bin 653. Score 1.64034765595e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
