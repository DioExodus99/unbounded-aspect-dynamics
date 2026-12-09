# Ion hydration and experience · individual phases

## Phase 28673

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28674](#phase-28674) / [28675](#phase-28675)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.185547731309 | 875 | 130/875 versus 1559/4666. |
| Odd units | fail | -0.20216544725 | 446 | 63/446 versus 783/2280. |
| Even units | fail | -0.169053355139 | 429 | 67/429 versus 776/2386. |
| Equal-unit matched difference | fail | -0.191047737097 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 130/875 versus 1559/4666. Score -0.185547731309. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.191047737097. |
| Can | Can all four conditions be affirmed? | No. Follow 28674, 28675. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28674

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28673](#phase-28673) · Follow [28676](#phase-28676)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0506850680948 | 2815 | Reference 0.15848984, candidate 0.10780477; minimum fitted bin 446. |
| Odd to even Log | pass | 0.133905246054 | 2815 | Reference 0.47031203, candidate 0.33640678; minimum fitted bin 446. |
| Even to odd Brier | pass | 0.0456895841831 | 2726 | Reference 0.16008922, candidate 0.11439964; minimum fitted bin 429. |
| Even to odd Log | pass | 0.121252453551 | 2726 | Reference 0.47414986, candidate 0.35289741; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15848984, candidate 0.10780477; minimum fitted bin 446. Score 0.0506850680948. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47414986, candidate 0.35289741; minimum fitted bin 429. Score 0.121252453551. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28676. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28675

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28673](#phase-28673) · Follow [28677](#phase-28677)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0601699393899 | 2815 | Reference 0.16797471, candidate 0.10780477; minimum fitted bin 446. |
| Odd to even Log | pass | 0.176318075566 | 2815 | Reference 0.51272486, candidate 0.33640678; minimum fitted bin 446. |
| Even to odd Brier | pass | 0.0668212316592 | 2726 | Reference 0.18122087, candidate 0.11439964; minimum fitted bin 429. |
| Even to odd Log | pass | 0.191602369482 | 2726 | Reference 0.54449978, candidate 0.35289741; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16797471, candidate 0.10780477; minimum fitted bin 446. Score 0.0601699393899. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.54449978, candidate 0.35289741; minimum fitted bin 429. Score 0.191602369482. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28677. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28676

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28674](#phase-28674)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.148571428571 | 875 | 130/875 versus 0/1628. |
| 11 versus 01 | fail | -0.749702867523 | 875 | 130/875 versus 989/1101. |
| 11 versus 00 | fail | -0.145698060329 | 875 | 130/875 versus 570/1937. |
| Worst across both unit halves | fail | -0.759307246401 | 429 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 130/875 versus 0/1628. Score 0.148571428571. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.759307246401. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28677

K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28675](#phase-28675)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000119530001512 | 2815 | Reference 0.20684546, candidate 0.20672593; minimum fitted bin 446. |
| Odd to even Log | pass | 0.000344349513653 | 2815 | Reference 0.60298642, candidate 0.60264207; minimum fitted bin 446. |
| Even to odd Brier | pass | 0.000109072542451 | 2726 | Reference 0.21048027, candidate 0.2103712; minimum fitted bin 429. |
| Even to odd Log | pass | 0.000313528896375 | 2726 | Reference 0.61041628, candidate 0.61010276; minimum fitted bin 429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20684546, candidate 0.20672593; minimum fitted bin 446. Score 0.000119530001512. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.61041628, candidate 0.61010276; minimum fitted bin 429. Score 0.000313528896375. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28678

K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28679](#phase-28679) / [28680](#phase-28680)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.19890643632 | 942 | 910/942 versus 3528/4599. |
| Odd units | pass | 0.183993634671 | 483 | 467/483 versus 1756/2243. |
| Even units | pass | 0.213019371114 | 459 | 443/459 versus 1772/2356. |
| Equal-unit matched difference | pass | 0.183585588712 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 910/942 versus 3528/4599. Score 0.19890643632. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.183585588712. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28679, 28680. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28679

K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28678](#phase-28678) · Follow [28681](#phase-28681)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00177020825663 | 2815 | Reference 0.15866342, candidate 0.15689321; minimum fitted bin 483. |
| Odd to even Log | pass | 0.00908045154714 | 2815 | Reference 0.4896145, candidate 0.48053405; minimum fitted bin 483. |
| Even to odd Brier | pass | 0.00136617398672 | 2726 | Reference 0.14244366, candidate 0.14107748; minimum fitted bin 459. |
| Even to odd Log | pass | 0.00738829227269 | 2726 | Reference 0.44985863, candidate 0.44247034; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866342, candidate 0.15689321; minimum fitted bin 483. Score 0.00177020825663. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.44985863, candidate 0.44247034; minimum fitted bin 459. Score 0.00738829227269. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28681. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28680

K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28678](#phase-28678) · Follow [28682](#phase-28682)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0100043108828 | 2815 | Reference 0.16689752, candidate 0.15689321; minimum fitted bin 483. |
| Odd to even Log | pass | 0.0353028231947 | 2815 | Reference 0.51583687, candidate 0.48053405; minimum fitted bin 483. |
| Even to odd Brier | pass | 0.00857033545465 | 2726 | Reference 0.14964782, candidate 0.14107748; minimum fitted bin 459. |
| Even to odd Log | pass | 0.0326248573503 | 2726 | Reference 0.4750952, candidate 0.44247034; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16689752, candidate 0.15689321; minimum fitted bin 483. Score 0.0100043108828. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4750952, candidate 0.44247034; minimum fitted bin 459. Score 0.0326248573503. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28682. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28681

K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28679](#phase-28679)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0974300941334 | 942 | 910/942 versus 1408/1621. |
| 11 versus 01 | pass | 0.208115385072 | 942 | 910/942 versus 814/1074. |
| 11 versus 00 | pass | 0.280105354244 | 942 | 910/942 versus 1306/1904. |
| Worst across both unit halves | pass | 0.0853922245227 | 459 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 910/942 versus 1408/1621. Score 0.0974300941334. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0853922245227. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28682

K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28680](#phase-28680)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000277143268882 | 2815 | Reference 0.16427, candidate 0.16399285; minimum fitted bin 483. |
| Odd to even Log | pass | 0.00154850984368 | 2815 | Reference 0.50493198, candidate 0.50338348; minimum fitted bin 483. |
| Even to odd Brier | pass | 0.000486032241642 | 2726 | Reference 0.14716757, candidate 0.14668154; minimum fitted bin 459. |
| Even to odd Log | pass | 0.00235106452706 | 2726 | Reference 0.46597297, candidate 0.4636219; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16427, candidate 0.16399285; minimum fitted bin 483. Score 0.000277143268882. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46597297, candidate 0.4636219; minimum fitted bin 459. Score 0.00235106452706. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28683

K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28684](#phase-28684) / [28685](#phase-28685)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0342112588862 | 942 | 82/942 versus 243/4599. |
| Odd units | pass | 0.0339634972018 | 483 | 36/483 versus 91/2243. |
| Even units | pass | 0.0357017358915 | 459 | 46/459 versus 152/2356. |
| Equal-unit matched difference | pass | 0.0554654442695 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 82/942 versus 243/4599. Score 0.0342112588862. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.0554654442695. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28684, 28685. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28684

K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28683](#phase-28683) · Follow [28686](#phase-28686)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0016788481523 | 2815 | Reference 0.065847166, candidate 0.064168318; minimum fitted bin 483. |
| Odd to even Log | pass | 0.0122335339535 | 2815 | Reference 0.25902412, candidate 0.24679058; minimum fitted bin 483. |
| Even to odd Brier | pass | 0.000971988816639 | 2726 | Reference 0.044950855, candidate 0.043978866; minimum fitted bin 459. |
| Even to odd Log | pass | 0.0104457648017 | 2726 | Reference 0.19274591, candidate 0.18230015; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065847166, candidate 0.064168318; minimum fitted bin 483. Score 0.0016788481523. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19274591, candidate 0.18230015; minimum fitted bin 459. Score 0.0104457648017. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28686. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28685

K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28683](#phase-28683) · Follow [28687](#phase-28687)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000189012582739 | 2815 | Reference 0.064357331, candidate 0.064168318; minimum fitted bin 483. |
| Odd to even Log | pass | 0.00106561970494 | 2815 | Reference 0.2478562, candidate 0.24679058; minimum fitted bin 483. |
| Even to odd Brier | pass | 9.39561190388e-05 | 2726 | Reference 0.044072822, candidate 0.043978866; minimum fitted bin 459. |
| Even to odd Log | pass | 0.00063442786538 | 2726 | Reference 0.18293457, candidate 0.18230015; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064357331, candidate 0.064168318; minimum fitted bin 483. Score 0.000189012582739. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.18293457, candidate 0.18230015; minimum fitted bin 459. Score 0.00063442786538. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28687. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28686

K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28684](#phase-28684)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0586712875463 | 942 | 82/942 versus 46/1621. |
| 11 versus 01 | fail | -0.0358561956612 | 942 | 82/942 versus 132/1074. |
| 11 versus 00 | pass | 0.0529101768096 | 942 | 82/942 versus 65/1904. |
| Worst across both unit halves | fail | -0.0409181075375 | 459 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 82/942 versus 46/1621. Score 0.0586712875463. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0409181075375. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28687

K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28685](#phase-28685)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.19785963606e-05 | 2815 | Reference 0.065826281, candidate 0.065838259; minimum fitted bin 483. |
| Odd to even Log | fail | -0.000110472263544 | 2815 | Reference 0.2589175, candidate 0.25902797; minimum fitted bin 483. |
| Even to odd Brier | pass | 3.69604892844e-06 | 2726 | Reference 0.044873136, candidate 0.04486944; minimum fitted bin 459. |
| Even to odd Log | pass | 2.56069777758e-05 | 2726 | Reference 0.19233054, candidate 0.19230493; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065826281, candidate 0.065838259; minimum fitted bin 483. Score -1.19785963606e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19233054, candidate 0.19230493; minimum fitted bin 459. Score 2.56069777758e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28688

K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28689](#phase-28689) / [28690](#phase-28690)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.189471402673 | 942 | 139/942 versus 1550/4599. |
| Odd units | fail | -0.211102588315 | 483 | 66/483 versus 780/2243. |
| Even units | fail | -0.167783732999 | 459 | 73/459 versus 770/2356. |
| Equal-unit matched difference | fail | -0.182197370974 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 139/942 versus 1550/4599. Score -0.189471402673. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.182197370974. |
| Can | Can all four conditions be affirmed? | No. Follow 28689, 28690. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28689

K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28688](#phase-28688) · Follow [28691](#phase-28691)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0438518595003 | 2815 | Reference 0.15236466, candidate 0.1085128; minimum fitted bin 483. |
| Odd to even Log | pass | 0.112160835321 | 2815 | Reference 0.46498638, candidate 0.35282555; minimum fitted bin 483. |
| Even to odd Brier | pass | 0.0527351591766 | 2726 | Reference 0.1571247, candidate 0.10438954; minimum fitted bin 459. |
| Even to odd Log | pass | 0.130730500286 | 2726 | Reference 0.4764857, candidate 0.3457552; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15236466, candidate 0.1085128; minimum fitted bin 483. Score 0.0438518595003. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.4764857, candidate 0.3457552; minimum fitted bin 459. Score 0.130730500286. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28691. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28690

K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28688](#phase-28688) · Follow [28692](#phase-28692)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.070565584166 | 2815 | Reference 0.17907838, candidate 0.1085128; minimum fitted bin 483. |
| Odd to even Log | pass | 0.172782162565 | 2815 | Reference 0.52560771, candidate 0.35282555; minimum fitted bin 483. |
| Even to odd Brier | pass | 0.076877948339 | 2726 | Reference 0.18126749, candidate 0.10438954; minimum fitted bin 459. |
| Even to odd Log | pass | 0.184233384949 | 2726 | Reference 0.52998859, candidate 0.3457552; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17907838, candidate 0.1085128; minimum fitted bin 483. Score 0.070565584166. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.52998859, candidate 0.3457552; minimum fitted bin 459. Score 0.184233384949. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28692. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28691

K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28689](#phase-28689)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.656266413095 | 942 | 139/942 versus 1303/1621. |
| 11 versus 01 | pass | 0.147558386412 | 942 | 139/942 versus 0/1074. |
| 11 versus 00 | pass | 0.0178314956556 | 942 | 139/942 versus 247/1904. |
| Worst across both unit halves | fail | -0.678168852082 | 459 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 139/942 versus 1303/1621. Score -0.656266413095. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.678168852082. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28692

K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28690](#phase-28690)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000126822562815 | 2815 | Reference 0.20663523, candidate 0.2065084; minimum fitted bin 483. |
| Odd to even Log | pass | 0.000368239928531 | 2815 | Reference 0.60244842, candidate 0.60208018; minimum fitted bin 483. |
| Even to odd Brier | pass | 0.000119853283318 | 2726 | Reference 0.21004793, candidate 0.20992808; minimum fitted bin 459. |
| Even to odd Log | pass | 0.000343133718914 | 2726 | Reference 0.60934483, candidate 0.60900169; minimum fitted bin 459. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20663523, candidate 0.2065084; minimum fitted bin 483. Score 0.000126822562815. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.60934483, candidate 0.60900169; minimum fitted bin 459. Score 0.000343133718914. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28693

K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28694](#phase-28694) / [28695](#phase-28695)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.143400667008 | 1793 | 1610/1793 versus 2828/3748. |
| Odd units | pass | 0.13687426815 | 896 | 813/896 versus 1410/1830. |
| Even units | pass | 0.149205496714 | 897 | 797/897 versus 1418/1918. |
| Equal-unit matched difference | pass | 0.129288354014 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1610/1793 versus 2828/3748. Score 0.143400667008. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.129288354014. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28694, 28695. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28694

K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28693](#phase-28693) · Follow [28696](#phase-28696)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00499426106453 | 2815 | Reference 0.15866342, candidate 0.15366916; minimum fitted bin 83. |
| Odd to even Log | pass | 0.0107219662155 | 2815 | Reference 0.4896145, candidate 0.47889253; minimum fitted bin 83. |
| Even to odd Brier | pass | 0.0067381615972 | 2726 | Reference 0.14244366, candidate 0.1357055; minimum fitted bin 100. |
| Even to odd Log | pass | 0.0147567177213 | 2726 | Reference 0.44985863, candidate 0.43510191; minimum fitted bin 100. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866342, candidate 0.15366916; minimum fitted bin 83. Score 0.00499426106453. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.44985863, candidate 0.43510191; minimum fitted bin 100. Score 0.0147567177213. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28696. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28695

K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28693](#phase-28693) · Follow [28697](#phase-28697)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0137270161722 | 2815 | Reference 0.16739617, candidate 0.15366916; minimum fitted bin 83. |
| Odd to even Log | pass | 0.0382570799114 | 2815 | Reference 0.51714961, candidate 0.47889253; minimum fitted bin 83. |
| Even to odd Brier | pass | 0.0148263908406 | 2726 | Reference 0.15053189, candidate 0.1357055; minimum fitted bin 100. |
| Even to odd Log | pass | 0.0429343853353 | 2726 | Reference 0.4780363, candidate 0.43510191; minimum fitted bin 100. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16739617, candidate 0.15366916; minimum fitted bin 83. Score 0.0137270161722. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4780363, candidate 0.43510191; minimum fitted bin 100. Score 0.0429343853353. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28697. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28696

K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28694](#phase-28694)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0215441000717 | 770 | 1610/1793 versus 708/770. |
| 11 versus 01 | pass | 0.597389971321 | 183 | 1610/1793 versus 55/183. |
| 11 versus 00 | pass | 0.159117099194 | 1793 | 1610/1793 versus 2065/2795. |
| Worst across both unit halves | fail | -0.0230108703124 | 83 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 1610/1793 versus 708/770. Score -0.0215441000717. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0230108703124. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28697

K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28695](#phase-28695)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 2.04455507474e-05 | 2815 | Reference 0.16507232, candidate 0.16505187; minimum fitted bin 896. |
| Odd to even Log | pass | 0.000125397520987 | 2815 | Reference 0.50901813, candidate 0.50889274; minimum fitted bin 896. |
| Even to odd Brier | pass | 0.000151377634265 | 2726 | Reference 0.14798429, candidate 0.14783291; minimum fitted bin 897. |
| Even to odd Log | pass | 0.000556683686942 | 2726 | Reference 0.46995684, candidate 0.46940015; minimum fitted bin 897. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16507232, candidate 0.16505187; minimum fitted bin 896. Score 2.04455507474e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46995684, candidate 0.46940015; minimum fitted bin 897. Score 0.000556683686942. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28698

K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28699](#phase-28699) / [28700](#phase-28700)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.00893296651689 | 1793 | 116/1793 versus 209/3748. |
| Odd units | pass | 0.0104020296643 | 896 | 48/896 versus 79/1830. |
| Even units | pass | 0.00802931332922 | 897 | 68/897 versus 130/1918. |
| Equal-unit matched difference | pass | 0.0216841609914 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 116/1793 versus 209/3748. Score 0.00893296651689. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.0216841609914. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28699, 28700. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28699

K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28698](#phase-28698) · Follow [28701](#phase-28701)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0050191255531 | 2815 | Reference 0.065847166, candidate 0.060828041; minimum fitted bin 83. |
| Odd to even Log | pass | 0.018655202212 | 2815 | Reference 0.25902412, candidate 0.24036891; minimum fitted bin 83. |
| Even to odd Brier | pass | 0.00664862549321 | 2726 | Reference 0.044950855, candidate 0.038302229; minimum fitted bin 100. |
| Even to odd Log | pass | 0.0302831380538 | 2726 | Reference 0.19274591, candidate 0.16246277; minimum fitted bin 100. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065847166, candidate 0.060828041; minimum fitted bin 83. Score 0.0050191255531. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.19274591, candidate 0.16246277; minimum fitted bin 100. Score 0.0302831380538. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28701. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28700

K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28698](#phase-28698) · Follow [28702](#phase-28702)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00416785073326 | 2815 | Reference 0.064995892, candidate 0.060828041; minimum fitted bin 83. |
| Odd to even Log | pass | 0.0155886085044 | 2815 | Reference 0.25595752, candidate 0.24036891; minimum fitted bin 83. |
| Even to odd Brier | pass | 0.00556468258416 | 2726 | Reference 0.043866912, candidate 0.038302229; minimum fitted bin 100. |
| Even to odd Log | pass | 0.0205119254204 | 2726 | Reference 0.1829747, candidate 0.16246277; minimum fitted bin 100. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064995892, candidate 0.060828041; minimum fitted bin 83. Score 0.00416785073326. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.1829747, candidate 0.16246277; minimum fitted bin 100. Score 0.0205119254204. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28702. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28701

K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28699](#phase-28699)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0491116245717 | 770 | 116/1793 versus 12/770. |
| 11 versus 01 | fail | -0.405249315035 | 183 | 116/1793 versus 86/183. |
| 11 versus 00 | pass | 0.0249822655587 | 1793 | 116/1793 versus 111/2795. |
| Worst across both unit halves | fail | -0.452452667814 | 83 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 116/1793 versus 12/770. Score 0.0491116245717. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.452452667814. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28702

K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28700](#phase-28700)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.4740107024e-06 | 2815 | Reference 0.065932491, candidate 0.065933965; minimum fitted bin 896. |
| Odd to even Log | fail | -1.59343162146e-05 | 2815 | Reference 0.25982743, candidate 0.25984336; minimum fitted bin 896. |
| Even to odd Brier | pass | 5.23171016183e-07 | 2726 | Reference 0.044979617, candidate 0.044979094; minimum fitted bin 897. |
| Even to odd Log | pass | 3.92047650516e-06 | 2726 | Reference 0.19317684, candidate 0.19317292; minimum fitted bin 897. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065932491, candidate 0.065933965; minimum fitted bin 896. Score -1.4740107024e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19317684, candidate 0.19317292; minimum fitted bin 897. Score 3.92047650516e-06. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28703

K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28704](#phase-28704) / [28705](#phase-28705)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.437382182935 | 1793 | 1077/1793 versus 612/3748. |
| Odd units | pass | 0.408865144418 | 896 | 524/896 versus 322/1830. |
| Even units | pass | 0.465300276789 | 897 | 553/897 versus 290/1918. |
| Equal-unit matched difference | pass | 0.441658976153 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1077/1793 versus 612/3748. Score 0.437382182935. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.441658976153. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28704, 28705. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28704

K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28703](#phase-28703) · Follow [28706](#phase-28706)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00283953333634 | 2815 | Reference 0.15236466, candidate 0.14952513; minimum fitted bin 83. |
| Odd to even Log | pass | 0.00802047356842 | 2815 | Reference 0.46498638, candidate 0.45696591; minimum fitted bin 83. |
| Even to odd Brier | pass | 0.000188952706132 | 2726 | Reference 0.1571247, candidate 0.15693574; minimum fitted bin 100. |
| Even to odd Log | pass | 0.00219910679122 | 2726 | Reference 0.4764857, candidate 0.4742866; minimum fitted bin 100. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15236466, candidate 0.14952513; minimum fitted bin 83. Score 0.00283953333634. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.4764857, candidate 0.4742866; minimum fitted bin 100. Score 0.00219910679122. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28706. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28705

K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28703](#phase-28703) · Follow [28707](#phase-28707)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0184495850808 | 2815 | Reference 0.16797471, candidate 0.14952513; minimum fitted bin 83. |
| Odd to even Log | pass | 0.0557589496328 | 2815 | Reference 0.51272486, candidate 0.45696591; minimum fitted bin 83. |
| Even to odd Brier | pass | 0.0242851240996 | 2726 | Reference 0.18122087, candidate 0.15693574; minimum fitted bin 100. |
| Even to odd Log | pass | 0.0702131827817 | 2726 | Reference 0.54449978, candidate 0.4742866; minimum fitted bin 100. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16797471, candidate 0.14952513; minimum fitted bin 83. Score 0.0184495850808. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.54449978, candidate 0.4742866; minimum fitted bin 100. Score 0.0702131827817. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28707. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28706

K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28704](#phase-28704)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.126643295355 | 770 | 1077/1793 versus 365/770. |
| 11 versus 01 | pass | 0.37116107266 | 183 | 1077/1793 versus 42/183. |
| 11 versus 00 | pass | 0.527324009989 | 1793 | 1077/1793 versus 205/2795. |
| Worst across both unit halves | pass | 0.0760053076646 | 83 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1077/1793 versus 365/770. Score 0.126643295355. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0760053076646. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28707

K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28705](#phase-28705)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00016894239109 | 2815 | Reference 0.17765044, candidate 0.1774815; minimum fitted bin 896. |
| Odd to even Log | pass | 0.000622742346542 | 2815 | Reference 0.5372838, candidate 0.53666106; minimum fitted bin 896. |
| Even to odd Brier | pass | 9.06447882442e-05 | 2726 | Reference 0.18407984, candidate 0.18398919; minimum fitted bin 897. |
| Even to odd Log | pass | 0.000429691187431 | 2726 | Reference 0.55098286, candidate 0.55055316; minimum fitted bin 897. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17765044, candidate 0.1774815; minimum fitted bin 896. Score 0.00016894239109. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.55098286, candidate 0.55055316; minimum fitted bin 897. Score 0.000429691187431. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28708

K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28709](#phase-28709) / [28710](#phase-28710)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0730375482303 | 771 | 666/771 versus 3772/4770. |
| Odd units | pass | 0.0584505182873 | 387 | 335/387 versus 1888/2339. |
| Even units | pass | 0.0869894505005 | 384 | 331/384 versus 1884/2431. |
| Equal-unit matched difference | pass | 0.0972725774601 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 666/771 versus 3772/4770. Score 0.0730375482303. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.0972725774601. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28709, 28710. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28709

K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28708](#phase-28708) · Follow [28711](#phase-28711)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00106540414664 | 2815 | Reference 0.16689752, candidate 0.16583212; minimum fitted bin 387. |
| Odd to even Log | pass | 0.00281341602215 | 2815 | Reference 0.51583687, candidate 0.51302346; minimum fitted bin 387. |
| Even to odd Brier | pass | 0.00101648026293 | 2726 | Reference 0.14964782, candidate 0.14863134; minimum fitted bin 384. |
| Even to odd Log | pass | 0.0030390023392 | 2726 | Reference 0.4750952, candidate 0.47205619; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16689752, candidate 0.16583212; minimum fitted bin 387. Score 0.00106540414664. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.4750952, candidate 0.47205619; minimum fitted bin 384. Score 0.0030390023392. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28711. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28710

K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28708](#phase-28708) · Follow [28712](#phase-28712)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0015640566282 | 2815 | Reference 0.16739617, candidate 0.16583212; minimum fitted bin 387. |
| Odd to even Log | pass | 0.00412615807046 | 2815 | Reference 0.51714961, candidate 0.51302346; minimum fitted bin 387. |
| Even to odd Brier | pass | 0.00190054803836 | 2726 | Reference 0.15053189, candidate 0.14863134; minimum fitted bin 384. |
| Even to odd Log | pass | 0.00598010487571 | 2726 | Reference 0.4780363, candidate 0.47205619; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16739617, candidate 0.16583212; minimum fitted bin 387. Score 0.0015640566282. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4780363, candidate 0.47205619; minimum fitted bin 384. Score 0.00598010487571. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28712. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28711

K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28709](#phase-28709)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0140140327848 | 771 | 666/771 versus 1058/1245. |
| 11 versus 01 | pass | 0.0347675864185 | 771 | 666/771 versus 999/1205. |
| 11 versus 00 | pass | 0.124589091641 | 771 | 666/771 versus 1715/2320. |
| Worst across both unit halves | fail | -0.00873025273862 | 384 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 666/771 versus 1058/1245. Score 0.0140140327848. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.00873025273862. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28712

K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28710](#phase-28710)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 3.46208437871e-06 | 2815 | Reference 0.16802068, candidate 0.16801722; minimum fitted bin 387. |
| Odd to even Log | pass | 1.34156227842e-05 | 2815 | Reference 0.5189825, candidate 0.51896908; minimum fitted bin 387. |
| Even to odd Brier | pass | 1.94716121532e-05 | 2726 | Reference 0.15089967, candidate 0.1508802; minimum fitted bin 384. |
| Even to odd Log | pass | 6.66331766417e-05 | 2726 | Reference 0.47940908, candidate 0.47934245; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16802068, candidate 0.16801722; minimum fitted bin 387. Score 3.46208437871e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.47940908, candidate 0.47934245; minimum fitted bin 384. Score 6.66331766417e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28713

K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28714](#phase-28714) / [28715](#phase-28715)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.156358237689 | 771 | 149/771 versus 176/4770. |
| Odd units | pass | 0.153497651882 | 387 | 69/387 versus 58/2339. |
| Even units | pass | 0.159793637735 | 384 | 80/384 versus 118/2431. |
| Equal-unit matched difference | pass | 0.127556885868 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 149/771 versus 176/4770. Score 0.156358237689. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.127556885868. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28714, 28715. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28714

K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28713](#phase-28713) · Follow [28716](#phase-28716)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00151707925515 | 2815 | Reference 0.064357331, candidate 0.062840252; minimum fitted bin 387. |
| Odd to even Log | pass | 0.00425581648363 | 2815 | Reference 0.2478562, candidate 0.24360038; minimum fitted bin 387. |
| Even to odd Brier | pass | 0.00183330642997 | 2726 | Reference 0.044072822, candidate 0.042239516; minimum fitted bin 384. |
| Even to odd Log | pass | 0.0105258271442 | 2726 | Reference 0.18293457, candidate 0.17240875; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064357331, candidate 0.062840252; minimum fitted bin 387. Score 0.00151707925515. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.18293457, candidate 0.17240875; minimum fitted bin 384. Score 0.0105258271442. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28716. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28715

K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28713](#phase-28713) · Follow [28717](#phase-28717)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00215564000487 | 2815 | Reference 0.064995892, candidate 0.062840252; minimum fitted bin 387. |
| Odd to even Log | pass | 0.0123571370246 | 2815 | Reference 0.25595752, candidate 0.24360038; minimum fitted bin 387. |
| Even to odd Brier | pass | 0.00162739621852 | 2726 | Reference 0.043866912, candidate 0.042239516; minimum fitted bin 384. |
| Even to odd Log | pass | 0.010565951447 | 2726 | Reference 0.1829747, candidate 0.17240875; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064995892, candidate 0.062840252; minimum fitted bin 387. Score 0.00215564000487. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.1829747, candidate 0.17240875; minimum fitted bin 384. Score 0.010565951447. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28717. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28716

K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28714](#phase-28714)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.14104667698 | 771 | 149/771 versus 65/1245. |
| 11 versus 01 | pass | 0.149272109832 | 771 | 149/771 versus 53/1205. |
| 11 versus 00 | pass | 0.168255512322 | 771 | 149/771 versus 58/2320. |
| Worst across both unit halves | pass | 0.135162601626 | 384 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 149/771 versus 65/1245. Score 0.14104667698. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.135162601626. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28717

K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28715](#phase-28715)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000277241327335 | 2815 | Reference 0.063761933, candidate 0.064039174; minimum fitted bin 387. |
| Odd to even Log | fail | -0.00161144851744 | 2815 | Reference 0.24443214, candidate 0.24604359; minimum fitted bin 387. |
| Even to odd Brier | fail | -6.59985180917e-05 | 2726 | Reference 0.042798086, candidate 0.042864084; minimum fitted bin 384. |
| Even to odd Log | fail | -0.000150649032117 | 2726 | Reference 0.17879445, candidate 0.1789451; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.063761933, candidate 0.064039174; minimum fitted bin 387. Score -0.000277241327335. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.17879445, candidate 0.1789451; minimum fitted bin 384. Score -0.000150649032117. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28718

K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28719](#phase-28719) / [28720](#phase-28720)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.146168905856 | 771 | 138/771 versus 1551/4770. |
| Odd units | fail | -0.165944721181 | 387 | 65/387 versus 781/2339. |
| Even units | fail | -0.126637914781 | 384 | 73/384 versus 770/2431. |
| Equal-unit matched difference | fail | -0.143220954791 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 138/771 versus 1551/4770. Score -0.146168905856. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.143220954791. |
| Can | Can all four conditions be affirmed? | No. Follow 28719, 28720. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28719

K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28718](#phase-28718) · Follow [28721](#phase-28721)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0524501710468 | 2815 | Reference 0.17907838, candidate 0.12662821; minimum fitted bin 387. |
| Odd to even Log | pass | 0.132285399819 | 2815 | Reference 0.52560771, candidate 0.39332231; minimum fitted bin 387. |
| Even to odd Brier | pass | 0.0448902958308 | 2726 | Reference 0.18126749, candidate 0.13637719; minimum fitted bin 384. |
| Even to odd Log | pass | 0.111281182032 | 2726 | Reference 0.52998859, candidate 0.4187074; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17907838, candidate 0.12662821; minimum fitted bin 387. Score 0.0524501710468. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.52998859, candidate 0.4187074; minimum fitted bin 384. Score 0.111281182032. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28721. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28720

K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28718](#phase-28718) · Follow [28722](#phase-28722)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0413464981255 | 2815 | Reference 0.16797471, candidate 0.12662821; minimum fitted bin 387. |
| Odd to even Log | pass | 0.11940254864 | 2815 | Reference 0.51272486, candidate 0.39332231; minimum fitted bin 387. |
| Even to odd Brier | pass | 0.0448436780618 | 2726 | Reference 0.18122087, candidate 0.13637719; minimum fitted bin 384. |
| Even to odd Log | pass | 0.125792373358 | 2726 | Reference 0.54449978, candidate 0.4187074; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16797471, candidate 0.12662821; minimum fitted bin 387. Score 0.0413464981255. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.54449978, candidate 0.4187074; minimum fitted bin 384. Score 0.125792373358. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28722. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28721

K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28719](#phase-28719)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.178185113997 | 771 | 138/771 versus 1/1245. |
| 11 versus 01 | fail | -0.635119556969 | 771 | 138/771 versus 981/1205. |
| 11 versus 00 | fail | -0.0662702938414 | 771 | 138/771 versus 569/2320. |
| Worst across both unit halves | fail | -0.639473776102 | 384 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 138/771 versus 1/1245. Score 0.178185113997. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.639473776102. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28722

K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28720](#phase-28720)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 4.86110708886e-05 | 2815 | Reference 0.20825739, candidate 0.20820878; minimum fitted bin 387. |
| Odd to even Log | pass | 0.000133856457001 | 2815 | Reference 0.60658804, candidate 0.60645418; minimum fitted bin 387. |
| Even to odd Brier | pass | 4.32546143851e-05 | 2726 | Reference 0.21209187, candidate 0.21204862; minimum fitted bin 384. |
| Even to odd Log | pass | 0.000117721130759 | 2726 | Reference 0.61454837, candidate 0.61443065; minimum fitted bin 384. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [earlier cone contains ≥1/3 of full shell] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20825739, candidate 0.20820878; minimum fitted bin 387. Score 4.86110708886e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.61454837, candidate 0.61443065; minimum fitted bin 384. Score 0.000117721130759. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
