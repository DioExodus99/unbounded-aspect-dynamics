# Ion hydration and experience · individual phases

## Phase 28523

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28524](#phase-28524) / [28525](#phase-28525)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.391061384219 | 1970 | 104/1970 versus 1585/3571. |
| Odd units | fail | -0.403169449406 | 959 | 47/959 versus 799/1767. |
| Even units | fail | -0.379318625935 | 1011 | 57/1011 versus 786/1804. |
| Equal-unit matched difference | fail | -0.397781218171 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 104/1970 versus 1585/3571. Score -0.391061384219. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.397781218171. |
| Can | Can all four conditions be affirmed? | No. Follow 28524, 28525. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28524

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28523](#phase-28523) · Follow [28526](#phase-28526)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0484544442214 | 2815 | Reference 0.20766517, candidate 0.15921073; minimum fitted bin 259. |
| Odd to even Log | pass | 0.133039458549 | 2815 | Reference 0.60522116, candidate 0.4721817; minimum fitted bin 259. |
| Even to odd Brier | pass | 0.0475759700064 | 2726 | Reference 0.20841707, candidate 0.1608411; minimum fitted bin 274. |
| Even to odd Log | pass | 0.130118671733 | 2726 | Reference 0.60634707, candidate 0.4762284; minimum fitted bin 274. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20766517, candidate 0.15921073; minimum fitted bin 259. Score 0.0484544442214. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.60634707, candidate 0.4762284; minimum fitted bin 274. Score 0.130118671733. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28526. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28525

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28523](#phase-28523) · Follow [28527](#phase-28527)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000720887527871 | 2815 | Reference 0.15848984, candidate 0.15921073; minimum fitted bin 259. |
| Odd to even Log | fail | -0.00186967397043 | 2815 | Reference 0.47031203, candidate 0.4721817; minimum fitted bin 259. |
| Even to odd Brier | fail | -0.000751875729132 | 2726 | Reference 0.16008922, candidate 0.1608411; minimum fitted bin 274. |
| Even to odd Log | fail | -0.0020785392321 | 2726 | Reference 0.47414986, candidate 0.4762284; minimum fitted bin 274. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.15848984, candidate 0.15921073; minimum fitted bin 259. Score -0.000720887527871. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.47414986, candidate 0.4762284; minimum fitted bin 274. Score -0.0020785392321. |
| Can | Can all four conditions be affirmed? | No. Follow 28527. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28526

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28524](#phase-28524)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.461399540969 | 1515 | 104/1970 versus 779/1515. |
| 11 versus 01 | pass | 0.00401139036771 | 533 | 104/1970 versus 26/533. |
| 11 versus 00 | fail | -0.459355199963 | 1523 | 104/1970 versus 780/1523. |
| Worst across both unit halves | fail | -0.490074173176 | 259 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 104/1970 versus 779/1515. Score -0.461399540969. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.490074173176. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28527

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28525](#phase-28525)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00174514014557 | 2815 | Reference 0.18404991, candidate 0.18230477; minimum fitted bin 959. |
| Odd to even Log | pass | 0.00635396834215 | 2815 | Reference 0.54480651, candidate 0.53845254; minimum fitted bin 959. |
| Even to odd Brier | pass | 0.00147896983363 | 2726 | Reference 0.18746726, candidate 0.18598829; minimum fitted bin 1011. |
| Even to odd Log | pass | 0.00548614520598 | 2726 | Reference 0.55142722, candidate 0.54594107; minimum fitted bin 1011. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18404991, candidate 0.18230477; minimum fitted bin 959. Score 0.00174514014557. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.55142722, candidate 0.54594107; minimum fitted bin 1011. Score 0.00548614520598. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28528

K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28529](#phase-28529) / [28530](#phase-28530)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.245848056618 | 1722 | 1671/1722 versus 2767/3819. |
| Odd units | pass | 0.229846335697 | 846 | 824/846 versus 1399/1880. |
| Even units | pass | 0.261376668763 | 876 | 847/876 versus 1368/1939. |
| Equal-unit matched difference | pass | 0.231292593064 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1671/1722 versus 2767/3819. Score 0.245848056618. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.231292593064. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28529, 28530. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28529

K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28528](#phase-28528) · Follow [28531](#phase-28531)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00881789311126 | 2815 | Reference 0.1405173, candidate 0.13169941; minimum fitted bin 447. |
| Odd to even Log | pass | 0.0250045177333 | 2815 | Reference 0.43625367, candidate 0.41124915; minimum fitted bin 447. |
| Even to odd Brier | pass | 0.0102660242596 | 2726 | Reference 0.13471911, candidate 0.12445308; minimum fitted bin 394. |
| Even to odd Log | pass | 0.0320193124397 | 2726 | Reference 0.42495271, candidate 0.3929334; minimum fitted bin 394. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.1405173, candidate 0.13169941; minimum fitted bin 447. Score 0.00881789311126. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42495271, candidate 0.3929334; minimum fitted bin 394. Score 0.0320193124397. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28531. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28530

K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28528](#phase-28528) · Follow [28532](#phase-28532)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0269640066451 | 2815 | Reference 0.15866342, candidate 0.13169941; minimum fitted bin 447. |
| Odd to even Log | pass | 0.0783653475533 | 2815 | Reference 0.4896145, candidate 0.41124915; minimum fitted bin 447. |
| Even to odd Brier | pass | 0.0179905775052 | 2726 | Reference 0.14244366, candidate 0.12445308; minimum fitted bin 394. |
| Even to odd Log | pass | 0.056925234191 | 2726 | Reference 0.44985863, candidate 0.3929334; minimum fitted bin 394. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866342, candidate 0.13169941; minimum fitted bin 447. Score 0.0269640066451. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.44985863, candidate 0.3929334; minimum fitted bin 394. Score 0.056925234191. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28532. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28531

K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28529](#phase-28529)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.103111579289 | 1722 | 1671/1722 versus 1529/1763. |
| 11 versus 01 | pass | 0.201061039827 | 841 | 1671/1722 versus 647/841. |
| 11 versus 00 | pass | 0.483963522175 | 1215 | 1671/1722 versus 591/1215. |
| Worst across both unit halves | pass | 0.0947230314676 | 394 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1671/1722 versus 1529/1763. Score 0.103111579289. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0947230314676. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28532

K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28530](#phase-28530)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000535848623409 | 2815 | Reference 0.1584947, candidate 0.15795885; minimum fitted bin 846. |
| Odd to even Log | pass | 0.00333595513185 | 2815 | Reference 0.4845205, candidate 0.48118454; minimum fitted bin 846. |
| Even to odd Brier | pass | 0.000938111393502 | 2726 | Reference 0.14211388, candidate 0.14117577; minimum fitted bin 876. |
| Even to odd Log | pass | 0.00461836207972 | 2726 | Reference 0.44890311, candidate 0.44428475; minimum fitted bin 876. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.1584947, candidate 0.15795885; minimum fitted bin 846. Score 0.000535848623409. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.44890311, candidate 0.44428475; minimum fitted bin 876. Score 0.00461836207972. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28533

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28534](#phase-28534) / [28535](#phase-28535)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0505554932106 | 1722 | 41/1722 versus 284/3819. |
| Odd units | fail | -0.0435579196217 | 846 | 14/846 versus 113/1880. |
| Even units | fail | -0.0573678707426 | 876 | 27/876 versus 171/1939. |
| Equal-unit matched difference | fail | -0.0330925733124 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 41/1722 versus 284/3819. Score -0.0505554932106. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.0330925733124. |
| Can | Can all four conditions be affirmed? | No. Follow 28534, 28535. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28534

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28533](#phase-28533) · Follow [28536](#phase-28536)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000152630300431 | 2815 | Reference 0.062998867, candidate 0.062846237; minimum fitted bin 447. |
| Odd to even Log | pass | 0.000864826347925 | 2815 | Reference 0.2361232, candidate 0.23525837; minimum fitted bin 447. |
| Even to odd Brier | pass | 0.000101653856012 | 2726 | Reference 0.043632184, candidate 0.04353053; minimum fitted bin 394. |
| Even to odd Log | pass | 0.000403786626999 | 2726 | Reference 0.17588873, candidate 0.17548494; minimum fitted bin 394. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.062998867, candidate 0.062846237; minimum fitted bin 447. Score 0.000152630300431. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17588873, candidate 0.17548494; minimum fitted bin 394. Score 0.000403786626999. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28536. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28535

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28533](#phase-28533) · Follow [28537](#phase-28537)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00300092960475 | 2815 | Reference 0.065847166, candidate 0.062846237; minimum fitted bin 447. |
| Odd to even Log | pass | 0.0237657452751 | 2815 | Reference 0.25902412, candidate 0.23525837; minimum fitted bin 447. |
| Even to odd Brier | pass | 0.00142032437449 | 2726 | Reference 0.044950855, candidate 0.04353053; minimum fitted bin 394. |
| Even to odd Log | pass | 0.0172609690296 | 2726 | Reference 0.19274591, candidate 0.17548494; minimum fitted bin 394. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065847166, candidate 0.062846237; minimum fitted bin 447. Score 0.00300092960475. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.19274591, candidate 0.17548494; minimum fitted bin 394. Score 0.0172609690296. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28537. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28536

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28534](#phase-28534)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.00452421467736 | 1722 | 41/1722 versus 34/1763. |
| 11 versus 01 | fail | -0.0796387520525 | 841 | 41/1722 versus 87/841. |
| 11 versus 00 | fail | -0.110346854791 | 1215 | 41/1722 versus 163/1215. |
| Worst across both unit halves | fail | -0.123489731208 | 394 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 41/1722 versus 34/1763. Score 0.00452421467736. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.123489731208. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28537

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28535](#phase-28535)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -9.5146542603e-06 | 2815 | Reference 0.065511694, candidate 0.065521209; minimum fitted bin 846. |
| Odd to even Log | fail | -9.2468842554e-05 | 2815 | Reference 0.25520232, candidate 0.25529479; minimum fitted bin 846. |
| Even to odd Brier | pass | 4.46210674629e-05 | 2726 | Reference 0.044636512, candidate 0.044591891; minimum fitted bin 876. |
| Even to odd Log | pass | 0.000447114457568 | 2726 | Reference 0.18988753, candidate 0.18944042; minimum fitted bin 876. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065511694, candidate 0.065521209; minimum fitted bin 846. Score -9.5146542603e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.18988753, candidate 0.18944042; minimum fitted bin 876. Score 0.000447114457568. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28538

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28539](#phase-28539) / [28540](#phase-28540)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.258754822988 | 1722 | 832/1722 versus 857/3819. |
| Odd units | pass | 0.235579196217 | 846 | 400/846 versus 446/1880. |
| Even units | pass | 0.281185754555 | 876 | 432/876 versus 411/1939. |
| Equal-unit matched difference | pass | 0.254472410852 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 832/1722 versus 857/3819. Score 0.258754822988. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.254472410852. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28539, 28540. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28539

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28538](#phase-28538) · Follow [28541](#phase-28541)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0626395634195 | 2815 | Reference 0.20766517, candidate 0.14502561; minimum fitted bin 447. |
| Odd to even Log | pass | 0.167101470352 | 2815 | Reference 0.60522116, candidate 0.43811969; minimum fitted bin 447. |
| Even to odd Brier | pass | 0.0602332067386 | 2726 | Reference 0.20841707, candidate 0.14818386; minimum fitted bin 394. |
| Even to odd Log | pass | 0.15689753324 | 2726 | Reference 0.60634707, candidate 0.44944954; minimum fitted bin 394. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20766517, candidate 0.14502561; minimum fitted bin 447. Score 0.0626395634195. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.60634707, candidate 0.44944954; minimum fitted bin 394. Score 0.15689753324. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28541. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28540

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28538](#phase-28538) · Follow [28542](#phase-28542)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00733905122083 | 2815 | Reference 0.15236466, candidate 0.14502561; minimum fitted bin 447. |
| Odd to even Log | pass | 0.0268666912804 | 2815 | Reference 0.46498638, candidate 0.43811969; minimum fitted bin 447. |
| Even to odd Brier | pass | 0.00894083708566 | 2726 | Reference 0.1571247, candidate 0.14818386; minimum fitted bin 394. |
| Even to odd Log | pass | 0.027036162215 | 2726 | Reference 0.4764857, candidate 0.44944954; minimum fitted bin 394. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15236466, candidate 0.14502561; minimum fitted bin 447. Score 0.00733905122083. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4764857, candidate 0.44944954; minimum fitted bin 394. Score 0.027036162215. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28542. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28541

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28539](#phase-28539)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.454231153607 | 1722 | 832/1722 versus 51/1763. |
| 11 versus 01 | fail | -0.242167874371 | 841 | 832/1722 versus 610/841. |
| 11 versus 00 | pass | 0.321842244877 | 1215 | 832/1722 versus 196/1215. |
| Worst across both unit halves | fail | -0.256493248925 | 394 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 832/1722 versus 51/1763. Score 0.454231153607. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.256493248925. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28542

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28540](#phase-28540)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -3.29447672366e-05 | 2815 | Reference 0.19868784, candidate 0.19872079; minimum fitted bin 846. |
| Odd to even Log | fail | -4.22450230975e-05 | 2815 | Reference 0.58505511, candidate 0.58509736; minimum fitted bin 846. |
| Even to odd Brier | fail | -7.01240113566e-05 | 2726 | Reference 0.20420565, candidate 0.20427578; minimum fitted bin 876. |
| Even to odd Log | fail | -0.000130138020905 | 2726 | Reference 0.59685935, candidate 0.59698949; minimum fitted bin 876. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.19868784, candidate 0.19872079; minimum fitted bin 846. Score -3.29447672366e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.59685935, candidate 0.59698949; minimum fitted bin 876. Score -0.000130138020905. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28543

K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28544](#phase-28544) / [28545](#phase-28545)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.187368975361 | 1266 | 1197/1266 versus 3241/4275. |
| Odd units | pass | 0.180024624945 | 618 | 590/618 versus 1633/2108. |
| Even units | pass | 0.19468870886 | 648 | 607/648 versus 1608/2167. |
| Equal-unit matched difference | pass | 0.172663708962 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1197/1266 versus 3241/4275. Score 0.187368975361. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.172663708962. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28544, 28545. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28544

K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28543](#phase-28543) · Follow [28546](#phase-28546)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00260322541583 | 2815 | Reference 0.1405173, candidate 0.13791408; minimum fitted bin 358. |
| Odd to even Log | pass | 0.00520466546317 | 2815 | Reference 0.43625367, candidate 0.43104901; minimum fitted bin 358. |
| Even to odd Brier | pass | 0.00151398904375 | 2726 | Reference 0.13471911, candidate 0.13320512; minimum fitted bin 392. |
| Even to odd Log | pass | 0.00515760748537 | 2726 | Reference 0.42495271, candidate 0.4197951; minimum fitted bin 392. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.1405173, candidate 0.13791408; minimum fitted bin 358. Score 0.00260322541583. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42495271, candidate 0.4197951; minimum fitted bin 392. Score 0.00515760748537. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28546. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28545

K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28543](#phase-28543) · Follow [28547](#phase-28547)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0289834415758 | 2815 | Reference 0.16689752, candidate 0.13791408; minimum fitted bin 358. |
| Odd to even Log | pass | 0.0847878669308 | 2815 | Reference 0.51583687, candidate 0.43104901; minimum fitted bin 358. |
| Even to odd Brier | pass | 0.0164427037573 | 2726 | Reference 0.14964782, candidate 0.13320512; minimum fitted bin 392. |
| Even to odd Log | pass | 0.0553000943143 | 2726 | Reference 0.4750952, candidate 0.4197951; minimum fitted bin 392. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16689752, candidate 0.13791408; minimum fitted bin 358. Score 0.0289834415758. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4750952, candidate 0.4197951; minimum fitted bin 392. Score 0.0553000943143. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28547. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28546

K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28544](#phase-28544)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0428387749915 | 1266 | 1197/1266 versus 2003/2219. |
| 11 versus 01 | pass | 0.242830963665 | 750 | 1197/1266 versus 527/750. |
| 11 versus 00 | pass | 0.401087216855 | 1266 | 1197/1266 versus 711/1306. |
| Worst across both unit halves | pass | 0.0275557331912 | 358 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1197/1266 versus 2003/2219. Score 0.0428387749915. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0275557331912. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28547

K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28545](#phase-28545)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000189820946169 | 2815 | Reference 0.16377605, candidate 0.16358623; minimum fitted bin 618. |
| Odd to even Log | pass | 0.00102944659883 | 2815 | Reference 0.50361561, candidate 0.50258616; minimum fitted bin 618. |
| Even to odd Brier | pass | 0.000379209394345 | 2726 | Reference 0.1468458, candidate 0.1464666; minimum fitted bin 648. |
| Even to odd Log | pass | 0.0016252679756 | 2726 | Reference 0.46542956, candidate 0.46380429; minimum fitted bin 648. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16377605, candidate 0.16358623; minimum fitted bin 618. Score 0.000189820946169. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46542956, candidate 0.46380429; minimum fitted bin 648. Score 0.0016252679756. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28548

K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28549](#phase-28549) / [28550](#phase-28550)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0350710900474 | 1266 | 40/1266 versus 285/4275. |
| Odd units | fail | -0.0372291102473 | 618 | 11/618 versus 116/2108. |
| Even units | fail | -0.0332349154261 | 648 | 29/648 versus 169/2167. |
| Equal-unit matched difference | fail | -0.0197002599887 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 40/1266 versus 285/4275. Score -0.0350710900474. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.0197002599887. |
| Can | Can all four conditions be affirmed? | No. Follow 28549, 28550. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28549

K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28548](#phase-28548) · Follow [28551](#phase-28551)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00276619281853 | 2815 | Reference 0.062998867, candidate 0.060232674; minimum fitted bin 358. |
| Odd to even Log | pass | 0.0100110736828 | 2815 | Reference 0.2361232, candidate 0.22611212; minimum fitted bin 358. |
| Even to odd Brier | pass | 0.00246822864969 | 2726 | Reference 0.043632184, candidate 0.041163956; minimum fitted bin 392. |
| Even to odd Log | pass | 0.0116612824238 | 2726 | Reference 0.17588873, candidate 0.16422745; minimum fitted bin 392. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.062998867, candidate 0.060232674; minimum fitted bin 358. Score 0.00276619281853. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17588873, candidate 0.16422745; minimum fitted bin 392. Score 0.0116612824238. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28551. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28550

K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28548](#phase-28548) · Follow [28552](#phase-28552)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00412465655329 | 2815 | Reference 0.064357331, candidate 0.060232674; minimum fitted bin 358. |
| Odd to even Log | pass | 0.0217440783614 | 2815 | Reference 0.2478562, candidate 0.22611212; minimum fitted bin 358. |
| Even to odd Brier | pass | 0.00290886647057 | 2726 | Reference 0.044072822, candidate 0.041163956; minimum fitted bin 392. |
| Even to odd Log | pass | 0.0187071278901 | 2726 | Reference 0.18293457, candidate 0.16422745; minimum fitted bin 392. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064357331, candidate 0.060232674; minimum fitted bin 358. Score 0.00412465655329. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.18293457, candidate 0.16422745; minimum fitted bin 392. Score 0.0187071278901. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28552. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28551

K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28549](#phase-28549)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0158227059568 | 1266 | 40/1266 versus 35/2219. |
| 11 versus 01 | fail | -0.200404423381 | 750 | 40/1266 versus 174/750. |
| 11 versus 00 | fail | -0.0265973789703 | 1266 | 40/1266 versus 76/1306. |
| Worst across both unit halves | fail | -0.207797933988 | 358 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 40/1266 versus 35/2219. Score 0.0158227059568. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.207797933988. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28552

K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28550](#phase-28550)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.26325012506e-05 | 2815 | Reference 0.065788822, candidate 0.065801455; minimum fitted bin 618. |
| Odd to even Log | fail | -0.000184283694237 | 2815 | Reference 0.25836692, candidate 0.2585512; minimum fitted bin 618. |
| Even to odd Brier | pass | 1.29700180933e-05 | 2726 | Reference 0.0448291, candidate 0.04481613; minimum fitted bin 648. |
| Even to odd Log | pass | 0.000116725442184 | 2726 | Reference 0.19183743, candidate 0.1917207; minimum fitted bin 648. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065788822, candidate 0.065801455; minimum fitted bin 618. Score -1.26325012506e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19183743, candidate 0.1917207; minimum fitted bin 648. Score 0.000116725442184. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28553

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28554](#phase-28554) / [28555](#phase-28555)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.323421191209 | 1266 | 70/1266 versus 1619/4275. |
| Odd units | fail | -0.334368072315 | 618 | 32/618 versus 814/2108. |
| Even units | fail | -0.312839335259 | 648 | 38/648 versus 805/2167. |
| Equal-unit matched difference | fail | -0.327545020126 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 70/1266 versus 1619/4275. Score -0.323421191209. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.327545020126. |
| Can | Can all four conditions be affirmed? | No. Follow 28554, 28555. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28554

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28553](#phase-28553) · Follow [28556](#phase-28556)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0317502334993 | 2815 | Reference 0.20766517, candidate 0.17591494; minimum fitted bin 358. |
| Odd to even Log | pass | 0.0863806752141 | 2815 | Reference 0.60522116, candidate 0.51884049; minimum fitted bin 358. |
| Even to odd Brier | pass | 0.0347020283102 | 2726 | Reference 0.20841707, candidate 0.17371504; minimum fitted bin 392. |
| Even to odd Log | pass | 0.0924568872754 | 2726 | Reference 0.60634707, candidate 0.51389019; minimum fitted bin 392. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20766517, candidate 0.17591494; minimum fitted bin 358. Score 0.0317502334993. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.60634707, candidate 0.51389019; minimum fitted bin 392. Score 0.0924568872754. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28556. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28555

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28553](#phase-28553) · Follow [28557](#phase-28557)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00316344596637 | 2815 | Reference 0.17907838, candidate 0.17591494; minimum fitted bin 358. |
| Odd to even Log | pass | 0.00676722338591 | 2815 | Reference 0.52560771, candidate 0.51884049; minimum fitted bin 358. |
| Even to odd Brier | pass | 0.00755244781978 | 2726 | Reference 0.18126749, candidate 0.17371504; minimum fitted bin 392. |
| Even to odd Log | pass | 0.0160984009142 | 2726 | Reference 0.52998859, candidate 0.51389019; minimum fitted bin 392. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17907838, candidate 0.17591494; minimum fitted bin 358. Score 0.00316344596637. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.52998859, candidate 0.51389019; minimum fitted bin 392. Score 0.0160984009142. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28557. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28556

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28554](#phase-28554)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.311088993733 | 1266 | 70/1266 versus 813/2219. |
| 11 versus 01 | fail | -0.0367077409163 | 750 | 70/1266 versus 69/750. |
| 11 versus 00 | fail | -0.509026270778 | 1266 | 70/1266 versus 737/1306. |
| Worst across both unit halves | fail | -0.542310266902 | 358 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 70/1266 versus 813/2219. Score -0.311088993733. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.542310266902. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28557

K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28555](#phase-28555)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00110525886165 | 2815 | Reference 0.19632941, candidate 0.19522415; minimum fitted bin 618. |
| Odd to even Log | pass | 0.0039273709713 | 2815 | Reference 0.57520086, candidate 0.57127349; minimum fitted bin 618. |
| Even to odd Brier | pass | 0.000962569590795 | 2726 | Reference 0.20010553, candidate 0.19914296; minimum fitted bin 648. |
| Even to odd Log | pass | 0.00345720705426 | 2726 | Reference 0.58280338, candidate 0.57934618; minimum fitted bin 648. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.19632941, candidate 0.19522415; minimum fitted bin 618. Score 0.00110525886165. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58280338, candidate 0.57934618; minimum fitted bin 648. Score 0.00345720705426. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28558

K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28559](#phase-28559) / [28560](#phase-28560)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.211204205811 | 1196 | 1156/1196 versus 3282/4345. |
| Odd units | pass | 0.193745016108 | 586 | 567/586 versus 1656/2140. |
| Even units | pass | 0.228158804505 | 610 | 589/610 versus 1626/2205. |
| Equal-unit matched difference | pass | 0.202634149877 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1156/1196 versus 3282/4345. Score 0.211204205811. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.202634149877. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28559, 28560. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28559

K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28558](#phase-28558) · Follow [28561](#phase-28561)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00147298847898 | 2815 | Reference 0.1405173, candidate 0.13904431; minimum fitted bin 393. |
| Odd to even Log | pass | 0.00702295773615 | 2815 | Reference 0.43625367, candidate 0.42923071; minimum fitted bin 393. |
| Even to odd Brier | pass | 0.00131694478451 | 2726 | Reference 0.13471911, candidate 0.13340216; minimum fitted bin 387. |
| Even to odd Log | pass | 0.00733542050852 | 2726 | Reference 0.42495271, candidate 0.41761729; minimum fitted bin 387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.1405173, candidate 0.13904431; minimum fitted bin 393. Score 0.00147298847898. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42495271, candidate 0.41761729; minimum fitted bin 387. Score 0.00733542050852. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28561. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28560

K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28558](#phase-28558) · Follow [28562](#phase-28562)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0283518571205 | 2815 | Reference 0.16739617, candidate 0.13904431; minimum fitted bin 393. |
| Odd to even Log | pass | 0.087918901252 | 2815 | Reference 0.51714961, candidate 0.42923071; minimum fitted bin 393. |
| Even to odd Brier | pass | 0.0171297272734 | 2726 | Reference 0.15053189, candidate 0.13340216; minimum fitted bin 387. |
| Even to odd Log | pass | 0.0604190098739 | 2726 | Reference 0.4780363, candidate 0.41761729; minimum fitted bin 387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16739617, candidate 0.13904431; minimum fitted bin 393. Score 0.0283518571205. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4780363, candidate 0.41761729; minimum fitted bin 387. Score 0.0604190098739. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28562. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28561

K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28559](#phase-28559)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0735888230902 | 1196 | 1156/1196 versus 2044/2289. |
| 11 versus 01 | pass | 0.313991081382 | 780 | 1156/1196 versus 509/780. |
| 11 versus 00 | pass | 0.395238569526 | 1196 | 1156/1196 versus 729/1276. |
| Worst across both unit halves | pass | 0.0707911617962 | 387 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1156/1196 versus 2044/2289. Score 0.0735888230902. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0707911617962. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28562

K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28560](#phase-28560)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000366259798666 | 2815 | Reference 0.16263594, candidate 0.16226968; minimum fitted bin 586. |
| Odd to even Log | pass | 0.00208077277344 | 2815 | Reference 0.4990124, candidate 0.49693163; minimum fitted bin 586. |
| Even to odd Brier | pass | 0.000601616910542 | 2726 | Reference 0.14605805, candidate 0.14545644; minimum fitted bin 610. |
| Even to odd Log | pass | 0.00291584133352 | 2726 | Reference 0.46211277, candidate 0.45919693; minimum fitted bin 610. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16263594, candidate 0.16226968; minimum fitted bin 586. Score 0.000366259798666. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46211277, candidate 0.45919693; minimum fitted bin 610. Score 0.00291584133352. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28563

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28564](#phase-28564) / [28565](#phase-28565)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.040677979148 | 1196 | 32/1196 versus 293/4345. |
| Odd units | fail | -0.0332605020574 | 586 | 12/586 versus 115/2140. |
| Even units | fail | -0.0479387383369 | 610 | 20/610 versus 178/2205. |
| Equal-unit matched difference | fail | -0.0251979596819 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 32/1196 versus 293/4345. Score -0.040677979148. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.0251979596819. |
| Can | Can all four conditions be affirmed? | No. Follow 28564, 28565. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28564

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28563](#phase-28563) · Follow [28566](#phase-28566)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00180762908101 | 2815 | Reference 0.062998867, candidate 0.061191238; minimum fitted bin 393. |
| Odd to even Log | pass | 0.00395572945298 | 2815 | Reference 0.2361232, candidate 0.23216747; minimum fitted bin 393. |
| Even to odd Brier | pass | 0.00219431920713 | 2726 | Reference 0.043632184, candidate 0.041437865; minimum fitted bin 387. |
| Even to odd Log | pass | 0.0106857267847 | 2726 | Reference 0.17588873, candidate 0.165203; minimum fitted bin 387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.062998867, candidate 0.061191238; minimum fitted bin 393. Score 0.00180762908101. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17588873, candidate 0.165203; minimum fitted bin 387. Score 0.0106857267847. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28566. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28565

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28563](#phase-28563) · Follow [28567](#phase-28567)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00380465356549 | 2815 | Reference 0.064995892, candidate 0.061191238; minimum fitted bin 393. |
| Odd to even Log | pass | 0.0237900546725 | 2815 | Reference 0.25595752, candidate 0.23216747; minimum fitted bin 393. |
| Even to odd Brier | pass | 0.00242904681655 | 2726 | Reference 0.043866912, candidate 0.041437865; minimum fitted bin 387. |
| Even to odd Log | pass | 0.0177716965539 | 2726 | Reference 0.1829747, candidate 0.165203; minimum fitted bin 387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064995892, candidate 0.061191238; minimum fitted bin 393. Score 0.00380465356549. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.1829747, candidate 0.165203; minimum fitted bin 387. Score 0.0177716965539. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28567. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28566

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28564](#phase-28564)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.00797035699309 | 1196 | 32/1196 versus 43/2289. |
| 11 versus 01 | fail | -0.191192865106 | 780 | 32/1196 versus 170/780. |
| 11 versus 00 | fail | -0.0359400719221 | 1196 | 32/1196 versus 80/1276. |
| Worst across both unit halves | fail | -0.204939212945 | 387 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 32/1196 versus 43/2289. Score 0.00797035699309. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.204939212945. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28567

K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28565](#phase-28565)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -2.56855211452e-06 | 2815 | Reference 0.065723072, candidate 0.06572564; minimum fitted bin 586. |
| Odd to even Log | fail | -2.52393476698e-05 | 2815 | Reference 0.25746129, candidate 0.25748653; minimum fitted bin 586. |
| Even to odd Brier | pass | 2.40459143085e-05 | 2726 | Reference 0.044823856, candidate 0.04479981; minimum fitted bin 610. |
| Even to odd Log | pass | 0.000238483698067 | 2726 | Reference 0.19162047, candidate 0.19138199; minimum fitted bin 610. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065723072, candidate 0.06572564; minimum fitted bin 586. Score -2.56855211452e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19162047, candidate 0.19138199; minimum fitted bin 610. Score 0.000238483698067. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28568

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28569](#phase-28569) / [28570](#phase-28570)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.286226239363 | 1196 | 633/1196 versus 1056/4345. |
| Odd units | pass | 0.250283882492 | 586 | 297/586 versus 549/2140. |
| Even units | pass | 0.320887699342 | 610 | 336/610 versus 507/2205. |
| Equal-unit matched difference | pass | 0.283982933967 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 633/1196 versus 1056/4345. Score 0.286226239363. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.283982933967. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28569, 28570. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28569

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28568](#phase-28568) · Follow [28571](#phase-28571)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0417621261721 | 2815 | Reference 0.20766517, candidate 0.16590305; minimum fitted bin 393. |
| Odd to even Log | pass | 0.100883421563 | 2815 | Reference 0.60522116, candidate 0.50433774; minimum fitted bin 393. |
| Even to odd Brier | pass | 0.0317368391038 | 2726 | Reference 0.20841707, candidate 0.17668023; minimum fitted bin 387. |
| Even to odd Log | pass | 0.0761592802638 | 2726 | Reference 0.60634707, candidate 0.53018779; minimum fitted bin 387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20766517, candidate 0.16590305; minimum fitted bin 393. Score 0.0417621261721. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.60634707, candidate 0.53018779; minimum fitted bin 387. Score 0.0761592802638. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28571. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28570

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28568](#phase-28568) · Follow [28572](#phase-28572)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00207166571787 | 2815 | Reference 0.16797471, candidate 0.16590305; minimum fitted bin 393. |
| Odd to even Log | pass | 0.0083871185553 | 2815 | Reference 0.51272486, candidate 0.50433774; minimum fitted bin 393. |
| Even to odd Brier | pass | 0.0045406408443 | 2726 | Reference 0.18122087, candidate 0.17668023; minimum fitted bin 387. |
| Even to odd Log | pass | 0.0143119852293 | 2726 | Reference 0.54449978, candidate 0.53018779; minimum fitted bin 387. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16797471, candidate 0.16590305; minimum fitted bin 393. Score 0.00207166571787. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.54449978, candidate 0.53018779; minimum fitted bin 387. Score 0.0143119852293. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28572. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28571

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28569](#phase-28569)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.420046214921 | 1196 | 633/1196 versus 250/2289. |
| 11 versus 01 | fail | -0.0938127090301 | 780 | 633/1196 versus 486/780. |
| 11 versus 00 | pass | 0.278480514987 | 1196 | 633/1196 versus 320/1276. |
| Worst across both unit halves | fail | -0.119128259907 | 387 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 633/1196 versus 250/2289. Score 0.420046214921. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.119128259907. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28572

K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28570](#phase-28570)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -8.44764690041e-05 | 2815 | Reference 0.1989415, candidate 0.19902598; minimum fitted bin 586. |
| Odd to even Log | fail | -0.000162256373539 | 2815 | Reference 0.58608634, candidate 0.5862486; minimum fitted bin 586. |
| Even to odd Brier | fail | -8.1649391428e-05 | 2726 | Reference 0.20494765, candidate 0.2050293; minimum fitted bin 610. |
| Even to odd Log | fail | -0.000162422274789 | 2726 | Reference 0.59902648, candidate 0.5991889; minimum fitted bin 610. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.1989415, candidate 0.19902598; minimum fitted bin 586. Score -8.44764690041e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.59902648, candidate 0.5991889; minimum fitted bin 610. Score -0.000162422274789. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).
