# Ion hydration and experience · individual phases

## Phase 28573

K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28574](#phase-28574) / [28575](#phase-28575)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.248386136219 | 1741 | 1691/1741 versus 2747/3800. |
| Odd units | pass | 0.237120678808 | 859 | 840/859 versus 1383/1867. |
| Even units | pass | 0.259213704451 | 882 | 851/882 versus 1364/1933. |
| Equal-unit matched difference | pass | 0.220128430976 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1691/1741 versus 2747/3800. Score 0.248386136219. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.220128430976. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28574, 28575. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28574

K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28573](#phase-28573) · Follow [28576](#phase-28576)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0110632674695 | 2815 | Reference 0.15057683, candidate 0.13951356; minimum fitted bin 359. |
| Odd to even Log | pass | 0.035862447071 | 2815 | Reference 0.4689243, candidate 0.43306185; minimum fitted bin 359. |
| Even to odd Brier | pass | 0.00988073889715 | 2726 | Reference 0.13408078, candidate 0.12420004; minimum fitted bin 403. |
| Even to odd Log | pass | 0.0350354727352 | 2726 | Reference 0.42645724, candidate 0.39142176; minimum fitted bin 403. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15057683, candidate 0.13951356; minimum fitted bin 359. Score 0.0110632674695. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42645724, candidate 0.39142176; minimum fitted bin 403. Score 0.0350354727352. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28576. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28575

K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28573](#phase-28573) · Follow [28577](#phase-28577)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0160467867211 | 2815 | Reference 0.15556034, candidate 0.13951356; minimum fitted bin 359. |
| Odd to even Log | pass | 0.0462279616756 | 2815 | Reference 0.47928981, candidate 0.43306185; minimum fitted bin 359. |
| Even to odd Brier | pass | 0.0162260889464 | 2726 | Reference 0.14042613, candidate 0.12420004; minimum fitted bin 403. |
| Even to odd Log | pass | 0.0496994940636 | 2726 | Reference 0.44112126, candidate 0.39142176; minimum fitted bin 403. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15556034, candidate 0.13951356; minimum fitted bin 359. Score 0.0160467867211. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.44112126, candidate 0.39142176; minimum fitted bin 403. Score 0.0496994940636. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28577. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28576

K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28574](#phase-28574)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.140177194132 | 1741 | 1691/1741 versus 1491/1794. |
| 11 versus 01 | pass | 0.161569586972 | 762 | 1691/1741 versus 617/762. |
| 11 versus 00 | pass | 0.457615278206 | 1244 | 1691/1741 versus 639/1244. |
| Worst across both unit halves | pass | 0.130126602292 | 359 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1691/1741 versus 1491/1794. Score 0.140177194132. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.130126602292. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28577

K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28575](#phase-28575)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000546232560156 | 2815 | Reference 0.15832305, candidate 0.15777681; minimum fitted bin 859. |
| Odd to even Log | pass | 0.00350830906821 | 2815 | Reference 0.48390165, candidate 0.48039334; minimum fitted bin 859. |
| Even to odd Brier | pass | 0.000962250859297 | 2726 | Reference 0.14165769, candidate 0.14069544; minimum fitted bin 882. |
| Even to odd Log | pass | 0.00470018718503 | 2726 | Reference 0.44746549, candidate 0.4427653; minimum fitted bin 882. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15832305, candidate 0.15777681; minimum fitted bin 859. Score 0.000546232560156. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.44746549, candidate 0.4427653; minimum fitted bin 882. Score 0.00470018718503. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28578

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28579](#phase-28579) / [28580](#phase-28580)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0478369962816 | 1741 | 45/1741 versus 280/3800. |
| Odd units | fail | -0.0408273593253 | 859 | 16/859 versus 111/1867. |
| Even units | fail | -0.0545490484519 | 882 | 29/882 versus 169/1933. |
| Equal-unit matched difference | fail | -0.0332285575786 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 45/1741 versus 280/3800. Score -0.0478369962816. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.0332285575786. |
| Can | Can all four conditions be affirmed? | No. Follow 28579, 28580. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28579

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28578](#phase-28578) · Follow [28581](#phase-28581)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 8.74888160697e-05 | 2815 | Reference 0.062467012, candidate 0.062379523; minimum fitted bin 359. |
| Odd to even Log | pass | 0.00136008520167 | 2815 | Reference 0.2329482, candidate 0.23158812; minimum fitted bin 359. |
| Even to odd Brier | pass | 1.84448864622e-05 | 2726 | Reference 0.04293156, candidate 0.042913115; minimum fitted bin 403. |
| Even to odd Log | pass | 0.000787938890958 | 2726 | Reference 0.17005648, candidate 0.16926854; minimum fitted bin 403. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.062467012, candidate 0.062379523; minimum fitted bin 359. Score 8.74888160697e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17005648, candidate 0.16926854; minimum fitted bin 403. Score 0.000787938890958. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28581. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28580

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28578](#phase-28578) · Follow [28582](#phase-28582)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00355539564373 | 2815 | Reference 0.065934919, candidate 0.062379523; minimum fitted bin 359. |
| Odd to even Log | pass | 0.0282373506961 | 2815 | Reference 0.25982547, candidate 0.23158812; minimum fitted bin 359. |
| Even to odd Brier | pass | 0.0020817085197 | 2726 | Reference 0.044994824, candidate 0.042913115; minimum fitted bin 403. |
| Even to odd Log | pass | 0.0240236187354 | 2726 | Reference 0.19329216, candidate 0.16926854; minimum fitted bin 403. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065934919, candidate 0.062379523; minimum fitted bin 359. Score 0.00355539564373. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.19329216, candidate 0.16926854; minimum fitted bin 403. Score 0.0240236187354. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28582. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28581

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28579](#phase-28579)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.014141528626 | 1741 | 45/1741 versus 21/1794. |
| 11 versus 01 | fail | -0.113260397304 | 762 | 45/1741 versus 106/762. |
| 11 versus 00 | fail | -0.0971431394531 | 1244 | 45/1741 versus 153/1244. |
| Worst across both unit halves | fail | -0.125929114408 | 359 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 45/1741 versus 21/1794. Score 0.014141528626. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.125929114408. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28582

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28580](#phase-28580)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -9.35503251789e-06 | 2815 | Reference 0.065553401, candidate 0.065562756; minimum fitted bin 859. |
| Odd to even Log | fail | -9.66253855954e-05 | 2815 | Reference 0.25568352, candidate 0.25578014; minimum fitted bin 859. |
| Even to odd Brier | pass | 3.88922071933e-05 | 2726 | Reference 0.044671541, candidate 0.044632649; minimum fitted bin 882. |
| Even to odd Log | pass | 0.000381195478399 | 2726 | Reference 0.1902375, candidate 0.18985631; minimum fitted bin 882. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065553401, candidate 0.065562756; minimum fitted bin 859. Score -9.35503251789e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.1902375, candidate 0.18985631; minimum fitted bin 882. Score 0.000381195478399. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28583

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28584](#phase-28584) / [28585](#phase-28585)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.349831615224 | 1741 | 113/1741 versus 1576/3800. |
| Odd units | fail | -0.357946641409 | 859 | 56/859 versus 790/1867. |
| Even units | fail | -0.34199598101 | 882 | 57/882 versus 786/1933. |
| Equal-unit matched difference | fail | -0.354175651636 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 113/1741 versus 1576/3800. Score -0.349831615224. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.354175651636. |
| Can | Can all four conditions be affirmed? | No. Follow 28584, 28585. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28584

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28583](#phase-28583) · Follow [28586](#phase-28586)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0581120541933 | 2815 | Reference 0.20660026, candidate 0.1484882; minimum fitted bin 359. |
| Odd to even Log | pass | 0.154007294601 | 2815 | Reference 0.60264846, candidate 0.44864116; minimum fitted bin 359. |
| Even to odd Brier | pass | 0.0591920629533 | 2726 | Reference 0.21145597, candidate 0.15226391; minimum fitted bin 403. |
| Even to odd Log | pass | 0.156731110398 | 2726 | Reference 0.61324231, candidate 0.4565112; minimum fitted bin 403. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20660026, candidate 0.1484882; minimum fitted bin 359. Score 0.0581120541933. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.61324231, candidate 0.4565112; minimum fitted bin 403. Score 0.156731110398. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28586. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28585

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28583](#phase-28583) · Follow [28587](#phase-28587)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0100016352883 | 2815 | Reference 0.15848984, candidate 0.1484882; minimum fitted bin 359. |
| Odd to even Log | pass | 0.0216708653145 | 2815 | Reference 0.47031203, candidate 0.44864116; minimum fitted bin 359. |
| Even to odd Brier | pass | 0.00782531364213 | 2726 | Reference 0.16008922, candidate 0.15226391; minimum fitted bin 403. |
| Even to odd Log | pass | 0.0176386650513 | 2726 | Reference 0.47414986, candidate 0.4565112; minimum fitted bin 403. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15848984, candidate 0.1484882; minimum fitted bin 359. Score 0.0100016352883. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.47414986, candidate 0.4565112; minimum fitted bin 403. Score 0.0176386650513. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28587. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28586

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28584](#phase-28584)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.553823870109 | 1741 | 113/1741 versus 1110/1794. |
| 11 versus 01 | pass | 0.042595515595 | 762 | 113/1741 versus 17/762. |
| 11 versus 00 | fail | -0.296027249003 | 1244 | 113/1741 versus 449/1244. |
| Worst across both unit halves | fail | -0.558529654768 | 359 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 113/1741 versus 1110/1794. Score -0.553823870109. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.558529654768. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28587

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28585](#phase-28585)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00123897150097 | 2815 | Reference 0.19048476, candidate 0.18924579; minimum fitted bin 859. |
| Odd to even Log | pass | 0.00427641264497 | 2815 | Reference 0.56112581, candidate 0.5568494; minimum fitted bin 859. |
| Even to odd Brier | pass | 0.00108085749376 | 2726 | Reference 0.1940621, candidate 0.19298124; minimum fitted bin 882. |
| Even to odd Log | pass | 0.00387900988744 | 2726 | Reference 0.56802688, candidate 0.56414787; minimum fitted bin 882. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.19048476, candidate 0.18924579; minimum fitted bin 859. Score 0.00123897150097. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.56802688, candidate 0.56414787; minimum fitted bin 882. Score 0.00387900988744. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28588

K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28589](#phase-28589) / [28590](#phase-28590)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.196028304847 | 1996 | 1849/1996 versus 2589/3545. |
| Odd units | pass | 0.187956386455 | 1011 | 944/1011 versus 1279/1715. |
| Even units | pass | 0.202934731353 | 985 | 905/985 versus 1310/1830. |
| Equal-unit matched difference | pass | 0.171747713819 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1849/1996 versus 2589/3545. Score 0.196028304847. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.171747713819. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28589, 28590. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28589

K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28588](#phase-28588) · Follow [28591](#phase-28591)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00627511247941 | 2815 | Reference 0.15057683, candidate 0.14430171; minimum fitted bin 282. |
| Odd to even Log | pass | 0.0161818043948 | 2815 | Reference 0.4689243, candidate 0.45274249; minimum fitted bin 282. |
| Even to odd Brier | pass | 0.00651185643394 | 2726 | Reference 0.13408078, candidate 0.12756892; minimum fitted bin 285. |
| Even to odd Log | pass | 0.0170145279461 | 2726 | Reference 0.42645724, candidate 0.40944271; minimum fitted bin 285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15057683, candidate 0.14430171; minimum fitted bin 282. Score 0.00627511247941. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42645724, candidate 0.40944271; minimum fitted bin 285. Score 0.0170145279461. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28591. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28590

K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28588](#phase-28588) · Follow [28592](#phase-28592)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.014361703971 | 2815 | Reference 0.15866342, candidate 0.14430171; minimum fitted bin 282. |
| Odd to even Log | pass | 0.0368720064175 | 2815 | Reference 0.4896145, candidate 0.45274249; minimum fitted bin 282. |
| Even to odd Brier | pass | 0.0148747345073 | 2726 | Reference 0.14244366, candidate 0.12756892; minimum fitted bin 285. |
| Even to odd Log | pass | 0.0404159230535 | 2726 | Reference 0.44985863, candidate 0.40944271; minimum fitted bin 285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866342, candidate 0.14430171; minimum fitted bin 282. Score 0.014361703971. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.44985863, candidate 0.40944271; minimum fitted bin 285. Score 0.0404159230535. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28592. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28591

K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28589](#phase-28589)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0602058568078 | 1539 | 1849/1996 versus 1333/1539. |
| 11 versus 01 | pass | 0.0991922115837 | 567 | 1849/1996 versus 469/567. |
| 11 versus 00 | pass | 0.379445130706 | 1439 | 1849/1996 versus 787/1439. |
| Worst across both unit halves | pass | 0.0533084818638 | 282 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1849/1996 versus 1333/1539. Score 0.0602058568078. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0533084818638. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28592

K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28590](#phase-28590)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 9.84196356711e-05 | 2815 | Reference 0.1617541, candidate 0.16165568; minimum fitted bin 1011. |
| Odd to even Log | pass | 0.000604482338177 | 2815 | Reference 0.49756244, candidate 0.49695796; minimum fitted bin 1011. |
| Even to odd Brier | pass | 0.000368091621355 | 2726 | Reference 0.1446917, candidate 0.14432361; minimum fitted bin 985. |
| Even to odd Log | pass | 0.00149985523678 | 2726 | Reference 0.45901216, candidate 0.4575123; minimum fitted bin 985. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.1617541, candidate 0.16165568; minimum fitted bin 1011. Score 9.84196356711e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.45901216, candidate 0.4575123; minimum fitted bin 985. Score 0.00149985523678. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28593

K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28594](#phase-28594) / [28595](#phase-28595)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0595717528145 | 1996 | 41/1996 versus 284/3545. |
| Odd units | fail | -0.0504693271968 | 1011 | 15/1011 versus 112/1715. |
| Even units | fail | -0.067593131952 | 985 | 26/985 versus 172/1830. |
| Equal-unit matched difference | fail | -0.0467429570096 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 41/1996 versus 284/3545. Score -0.0595717528145. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 90 eligible of 91 units. Score -0.0467429570096. |
| Can | Can all four conditions be affirmed? | No. Follow 28594, 28595. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28594

K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28593](#phase-28593) · Follow [28596](#phase-28596)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000101566106735 | 2815 | Reference 0.062467012, candidate 0.062365446; minimum fitted bin 282. |
| Odd to even Log | pass | 0.000512668066195 | 2815 | Reference 0.2329482, candidate 0.23243553; minimum fitted bin 282. |
| Even to odd Brier | pass | 3.0674881631e-05 | 2726 | Reference 0.04293156, candidate 0.042900885; minimum fitted bin 285. |
| Even to odd Log | pass | 0.000204623884257 | 2726 | Reference 0.17005648, candidate 0.16985186; minimum fitted bin 285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.062467012, candidate 0.062365446; minimum fitted bin 282. Score 0.000101566106735. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17005648, candidate 0.16985186; minimum fitted bin 285. Score 0.000204623884257. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28596. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28595

K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28593](#phase-28593) · Follow [28597](#phase-28597)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00348172084352 | 2815 | Reference 0.065847166, candidate 0.062365446; minimum fitted bin 282. |
| Odd to even Log | pass | 0.026588582663 | 2815 | Reference 0.25902412, candidate 0.23243553; minimum fitted bin 282. |
| Even to odd Brier | pass | 0.00204996954437 | 2726 | Reference 0.044950855, candidate 0.042900885; minimum fitted bin 285. |
| Even to odd Log | pass | 0.0228940506287 | 2726 | Reference 0.19274591, candidate 0.16985186; minimum fitted bin 285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.065847166, candidate 0.062365446; minimum fitted bin 282. Score 0.00348172084352. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.19274591, candidate 0.16985186; minimum fitted bin 285. Score 0.0228940506287. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28597. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28596

K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28594](#phase-28594)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0042967676744 | 1539 | 41/1996 versus 25/1539. |
| 11 versus 01 | fail | -0.132898071275 | 567 | 41/1996 versus 87/567. |
| 11 versus 00 | fail | -0.0989863674535 | 1439 | 41/1996 versus 172/1439. |
| Worst across both unit halves | fail | -0.149042657405 | 282 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 41/1996 versus 25/1539. Score 0.0042967676744. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.149042657405. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28597

K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28595](#phase-28595)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.32061680299e-05 | 2815 | Reference 0.065288808, candidate 0.065302015; minimum fitted bin 1011. |
| Odd to even Log | fail | -8.48593023901e-05 | 2815 | Reference 0.25280267, candidate 0.25288753; minimum fitted bin 1011. |
| Even to odd Brier | pass | 6.76545370051e-05 | 2726 | Reference 0.044431241, candidate 0.044363586; minimum fitted bin 985. |
| Even to odd Log | pass | 0.000711539330682 | 2726 | Reference 0.18798406, candidate 0.18727252; minimum fitted bin 985. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065288808, candidate 0.065302015; minimum fitted bin 1011. Score -1.32061680299e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.18798406, candidate 0.18727252; minimum fitted bin 985. Score 0.000711539330682. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28598

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28599](#phase-28599) / [28600](#phase-28600)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.39748212928 | 1996 | 1116/1996 versus 573/3545. |
| Odd units | pass | 0.395004224666 | 1011 | 565/1011 versus 281/1715. |
| Even units | pass | 0.399828021414 | 985 | 551/985 versus 292/1830. |
| Equal-unit matched difference | pass | 0.402465651745 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1116/1996 versus 573/3545. Score 0.39748212928. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.402465651745. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28599, 28600. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28599

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28598](#phase-28598) · Follow [28601](#phase-28601)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0543186517093 | 2815 | Reference 0.20660026, candidate 0.15228161; minimum fitted bin 282. |
| Odd to even Log | pass | 0.138113198386 | 2815 | Reference 0.60264846, candidate 0.46453526; minimum fitted bin 282. |
| Even to odd Brier | pass | 0.0544676126047 | 2726 | Reference 0.21145597, candidate 0.15698836; minimum fitted bin 285. |
| Even to odd Log | pass | 0.137614597598 | 2726 | Reference 0.61324231, candidate 0.47562771; minimum fitted bin 285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20660026, candidate 0.15228161; minimum fitted bin 282. Score 0.0543186517093. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.61324231, candidate 0.47562771; minimum fitted bin 285. Score 0.137614597598. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28601. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28600

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28598](#phase-28598) · Follow [28602](#phase-28602)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 8.30523550026e-05 | 2815 | Reference 0.15236466, candidate 0.15228161; minimum fitted bin 282. |
| Odd to even Log | pass | 0.00045112254615 | 2815 | Reference 0.46498638, candidate 0.46453526; minimum fitted bin 282. |
| Even to odd Brier | pass | 0.000136339376162 | 2726 | Reference 0.1571247, candidate 0.15698836; minimum fitted bin 285. |
| Even to odd Log | pass | 0.000857992192169 | 2726 | Reference 0.4764857, candidate 0.47562771; minimum fitted bin 285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15236466, candidate 0.15228161; minimum fitted bin 282. Score 8.30523550026e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4764857, candidate 0.47562771; minimum fitted bin 285. Score 0.000857992192169. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28602. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28601

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28599](#phase-28599)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.489592570456 | 1539 | 1116/1996 versus 107/1539. |
| 11 versus 01 | fail | -0.0158376718163 | 567 | 1116/1996 versus 326/567. |
| 11 versus 00 | pass | 0.4618284519 | 1439 | 1116/1996 versus 140/1439. |
| Worst across both unit halves | fail | -0.0195565054769 | 282 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 1116/1996 versus 107/1539. Score 0.489592570456. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0195565054769. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28602

K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28600](#phase-28600)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00020601667748 | 2815 | Reference 0.18279221, candidate 0.1825862; minimum fitted bin 1011. |
| Odd to even Log | pass | 0.000713837373038 | 2815 | Reference 0.54821816, candidate 0.54750433; minimum fitted bin 1011. |
| Even to odd Brier | pass | 6.12400560737e-05 | 2726 | Reference 0.18656068, candidate 0.18649944; minimum fitted bin 985. |
| Even to odd Log | pass | 0.000373410093521 | 2726 | Reference 0.5559052, candidate 0.55553179; minimum fitted bin 985. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18279221, candidate 0.1825862; minimum fitted bin 1011. Score 0.00020601667748. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.5559052, candidate 0.55553179; minimum fitted bin 985. Score 0.000373410093521. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28603

K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28604](#phase-28604) / [28605](#phase-28605)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.217300711556 | 1244 | 1206/1244 versus 3232/4297. |
| Odd units | pass | 0.215492123366 | 632 | 620/632 versus 1603/2094. |
| Even units | pass | 0.218070130155 | 612 | 586/612 versus 1629/2203. |
| Equal-unit matched difference | pass | 0.193310357737 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1206/1244 versus 3232/4297. Score 0.217300711556. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.193310357737. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28604, 28605. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28604

K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28603](#phase-28603) · Follow [28606](#phase-28606)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00216737211371 | 2815 | Reference 0.15057683, candidate 0.14840945; minimum fitted bin 344. |
| Odd to even Log | pass | 0.00913912664892 | 2815 | Reference 0.4689243, candidate 0.45978517; minimum fitted bin 344. |
| Even to odd Brier | pass | 0.00168686395335 | 2726 | Reference 0.13408078, candidate 0.13239392; minimum fitted bin 428. |
| Even to odd Log | pass | 0.0123102958219 | 2726 | Reference 0.42645724, candidate 0.41414694; minimum fitted bin 428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15057683, candidate 0.14840945; minimum fitted bin 344. Score 0.00216737211371. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42645724, candidate 0.41414694; minimum fitted bin 428. Score 0.0123102958219. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28606. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28605

K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28603](#phase-28603) · Follow [28607](#phase-28607)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0184880662314 | 2815 | Reference 0.16689752, candidate 0.14840945; minimum fitted bin 344. |
| Odd to even Log | pass | 0.0560517003193 | 2815 | Reference 0.51583687, candidate 0.45978517; minimum fitted bin 344. |
| Even to odd Brier | pass | 0.0172539034946 | 2726 | Reference 0.14964782, candidate 0.13239392; minimum fitted bin 428. |
| Even to odd Log | pass | 0.0609482560069 | 2726 | Reference 0.4750952, candidate 0.41414694; minimum fitted bin 428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16689752, candidate 0.14840945; minimum fitted bin 344. Score 0.0184880662314. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4750952, candidate 0.41414694; minimum fitted bin 428. Score 0.0609482560069. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28607. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28606

K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28604](#phase-28604)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.106947920073 | 1244 | 1206/1244 versus 1976/2291. |
| 11 versus 01 | pass | 0.298468920247 | 772 | 1206/1244 versus 518/772. |
| 11 versus 00 | pass | 0.371398270857 | 1234 | 1206/1244 versus 738/1234. |
| Worst across both unit halves | pass | 0.104345184352 | 344 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1206/1244 versus 1976/2291. Score 0.106947920073. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.104345184352. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28607

K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28605](#phase-28605)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000370866718389 | 2815 | Reference 0.16242782, candidate 0.16205695; minimum fitted bin 632. |
| Odd to even Log | pass | 0.00232734656974 | 2815 | Reference 0.49823539, candidate 0.49590804; minimum fitted bin 632. |
| Even to odd Brier | pass | 0.000666734805098 | 2726 | Reference 0.14497392, candidate 0.14430719; minimum fitted bin 612. |
| Even to odd Log | pass | 0.0031261949664 | 2726 | Reference 0.45863187, candidate 0.45550568; minimum fitted bin 612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16242782, candidate 0.16205695; minimum fitted bin 632. Score 0.000370866718389. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.45863187, candidate 0.45550568; minimum fitted bin 612. Score 0.0031261949664. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28608

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28609](#phase-28609) / [28610](#phase-28610)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0403904765682 | 1244 | 34/1244 versus 291/4297. |
| Odd units | fail | -0.0400511406913 | 632 | 10/632 versus 117/2094. |
| Even units | fail | -0.0397675184463 | 612 | 24/612 versus 174/2203. |
| Equal-unit matched difference | fail | -0.0286695461919 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 34/1244 versus 291/4297. Score -0.0403904765682. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.0286695461919. |
| Can | Can all four conditions be affirmed? | No. Follow 28609, 28610. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28609

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28608](#phase-28608) · Follow [28611](#phase-28611)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00257150068147 | 2815 | Reference 0.062467012, candidate 0.059895511; minimum fitted bin 344. |
| Odd to even Log | pass | 0.0100138107163 | 2815 | Reference 0.2329482, candidate 0.22293439; minimum fitted bin 344. |
| Even to odd Brier | pass | 0.0025757188836 | 2726 | Reference 0.04293156, candidate 0.040355841; minimum fitted bin 428. |
| Even to odd Log | pass | 0.0116105383543 | 2726 | Reference 0.17005648, candidate 0.15844595; minimum fitted bin 428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.062467012, candidate 0.059895511; minimum fitted bin 344. Score 0.00257150068147. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.17005648, candidate 0.15844595; minimum fitted bin 428. Score 0.0116105383543. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28611. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28610

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28608](#phase-28608) · Follow [28612](#phase-28612)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0044618198487 | 2815 | Reference 0.064357331, candidate 0.059895511; minimum fitted bin 344. |
| Odd to even Log | pass | 0.0249218110646 | 2815 | Reference 0.2478562, candidate 0.22293439; minimum fitted bin 344. |
| Even to odd Brier | pass | 0.00371698084873 | 2726 | Reference 0.044072822, candidate 0.040355841; minimum fitted bin 428. |
| Even to odd Log | pass | 0.0244886281625 | 2726 | Reference 0.18293457, candidate 0.15844595; minimum fitted bin 428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.064357331, candidate 0.059895511; minimum fitted bin 344. Score 0.0044618198487. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.18293457, candidate 0.15844595; minimum fitted bin 428. Score 0.0244886281625. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28612. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28611

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28609](#phase-28609)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0133634900162 | 1244 | 34/1244 versus 32/2291. |
| 11 versus 01 | fail | -0.205829432051 | 772 | 34/1244 versus 180/772. |
| 11 versus 00 | fail | -0.0366882592359 | 1234 | 34/1244 versus 79/1234. |
| Worst across both unit halves | fail | -0.205107447748 | 344 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 34/1244 versus 32/2291. Score 0.0133634900162. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.205107447748. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28612

K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28610](#phase-28610)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -1.11586593198e-05 | 2815 | Reference 0.065727968, candidate 0.065739127; minimum fitted bin 632. |
| Odd to even Log | fail | -0.000159122323556 | 2815 | Reference 0.25764611, candidate 0.25780523; minimum fitted bin 632. |
| Even to odd Brier | pass | 1.99670943457e-05 | 2726 | Reference 0.04476835, candidate 0.044748383; minimum fitted bin 612. |
| Even to odd Log | pass | 0.000188886954232 | 2726 | Reference 0.19126731, candidate 0.19107842; minimum fitted bin 612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.065727968, candidate 0.065739127; minimum fitted bin 632. Score -1.11586593198e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.19126731, candidate 0.19107842; minimum fitted bin 612. Score 0.000188886954232. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28613

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28614](#phase-28614) / [28615](#phase-28615)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.300809395922 | 1244 | 89/1244 versus 1600/4297. |
| Odd units | fail | -0.307199291526 | 632 | 47/632 versus 799/2094. |
| Even units | fail | -0.294967646614 | 612 | 42/612 versus 801/2203. |
| Equal-unit matched difference | fail | -0.303302496416 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 89/1244 versus 1600/4297. Score -0.300809395922. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.303302496416. |
| Can | Can all four conditions be affirmed? | No. Follow 28614, 28615. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28614

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28613](#phase-28613) · Follow [28616](#phase-28616)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0311549374618 | 2815 | Reference 0.20660026, candidate 0.17544532; minimum fitted bin 344. |
| Odd to even Log | pass | 0.0842536816425 | 2815 | Reference 0.60264846, candidate 0.51839478; minimum fitted bin 344. |
| Even to odd Brier | pass | 0.0337153353924 | 2726 | Reference 0.21145597, candidate 0.17774063; minimum fitted bin 428. |
| Even to odd Log | pass | 0.0903947248076 | 2726 | Reference 0.61324231, candidate 0.52284758; minimum fitted bin 428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20660026, candidate 0.17544532; minimum fitted bin 344. Score 0.0311549374618. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.61324231, candidate 0.52284758; minimum fitted bin 428. Score 0.0903947248076. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28616. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28615

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28613](#phase-28613) · Follow [28617](#phase-28617)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00363306277318 | 2815 | Reference 0.17907838, candidate 0.17544532; minimum fitted bin 344. |
| Odd to even Log | pass | 0.00721293304672 | 2815 | Reference 0.52560771, candidate 0.51839478; minimum fitted bin 344. |
| Even to odd Brier | pass | 0.00352685132635 | 2726 | Reference 0.18126749, candidate 0.17774063; minimum fitted bin 428. |
| Even to odd Log | pass | 0.00714100406563 | 2726 | Reference 0.52998859, candidate 0.52284758; minimum fitted bin 428. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17907838, candidate 0.17544532; minimum fitted bin 344. Score 0.00363306277318. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.52998859, candidate 0.52284758; minimum fitted bin 428. Score 0.00714100406563. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28617. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28616

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28614](#phase-28614)

**Conclusion** · Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.423436949562 | 1244 | 89/1244 versus 1134/2291. |
| 11 versus 01 | pass | 0.00677656898189 | 772 | 89/1244 versus 50/772. |
| 11 versus 00 | fail | -0.265571664573 | 1234 | 89/1244 versus 416/1234. |
| Worst across both unit halves | fail | -0.425632911392 | 344 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01. Failed: 11 versus 10, 11 versus 00, Worst across both unit halves. Fail. 89/1244 versus 1134/2291. Score -0.423436949562. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.425632911392. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28617

K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28615](#phase-28615)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000783421026786 | 2815 | Reference 0.19857327, candidate 0.19778985; minimum fitted bin 632. |
| Odd to even Log | pass | 0.00261226272345 | 2815 | Reference 0.5814043, candidate 0.57879204; minimum fitted bin 632. |
| Even to odd Brier | pass | 0.000730562459948 | 2726 | Reference 0.20195094, candidate 0.20122038; minimum fitted bin 612. |
| Even to odd Log | pass | 0.00254918978427 | 2726 | Reference 0.58781748, candidate 0.58526829; minimum fitted bin 612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.19857327, candidate 0.19778985; minimum fitted bin 632. Score 0.000783421026786. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58781748, candidate 0.58526829; minimum fitted bin 612. Score 0.00254918978427. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28618

K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28619](#phase-28619) / [28620](#phase-28620)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.16659004686 | 1226 | 1141/1226 versus 3297/4315. |
| Odd units | pass | 0.158281203731 | 614 | 576/614 versus 1647/2112. |
| Even units | pass | 0.174223948923 | 612 | 565/612 versus 1650/2203. |
| Equal-unit matched difference | pass | 0.152012909031 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1141/1226 versus 3297/4315. Score 0.16659004686. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.152012909031. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28619, 28620. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28619

K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28618](#phase-28618) · Follow [28621](#phase-28621)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0015641027231 | 2815 | Reference 0.15057683, candidate 0.14901272; minimum fitted bin 365. |
| Odd to even Log | pass | 0.00461288568484 | 2815 | Reference 0.4689243, candidate 0.46431141; minimum fitted bin 365. |
| Even to odd Brier | pass | 0.00136343466716 | 2726 | Reference 0.13408078, candidate 0.13271735; minimum fitted bin 385. |
| Even to odd Log | pass | 0.00409044669111 | 2726 | Reference 0.42645724, candidate 0.42236679; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15057683, candidate 0.14901272; minimum fitted bin 365. Score 0.0015641027231. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.42645724, candidate 0.42236679; minimum fitted bin 385. Score 0.00409044669111. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28621. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28620

K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28618](#phase-28618) · Follow [28622](#phase-28622)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0183834493223 | 2815 | Reference 0.16739617, candidate 0.14901272; minimum fitted bin 365. |
| Odd to even Log | pass | 0.0528382014035 | 2815 | Reference 0.51714961, candidate 0.46431141; minimum fitted bin 365. |
| Even to odd Brier | pass | 0.0178145419839 | 2726 | Reference 0.15053189, candidate 0.13271735; minimum fitted bin 385. |
| Even to odd Log | pass | 0.0556695094126 | 2726 | Reference 0.4780363, candidate 0.42236679; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16739617, candidate 0.14901272; minimum fitted bin 365. Score 0.0183834493223. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.4780363, candidate 0.42236679; minimum fitted bin 385. Score 0.0556695094126. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28622. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28621

K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28619](#phase-28619)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0467364034769 | 1226 | 1141/1226 versus 2041/2309. |
| 11 versus 01 | pass | 0.232002175095 | 750 | 1141/1226 versus 524/750. |
| 11 versus 00 | pass | 0.347866293991 | 1226 | 1141/1226 versus 732/1256. |
| Worst across both unit halves | pass | 0.0417376921908 | 365 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1141/1226 versus 2041/2309. Score 0.0467364034769. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0417376921908. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28622

K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28620](#phase-28620)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000109303205951 | 2815 | Reference 0.16487053, candidate 0.16476123; minimum fitted bin 614. |
| Odd to even Log | pass | 0.00055336574801 | 2815 | Reference 0.5077553, candidate 0.50720193; minimum fitted bin 614. |
| Even to odd Brier | pass | 0.000259261909477 | 2726 | Reference 0.14778163, candidate 0.14752237; minimum fitted bin 612. |
| Even to odd Log | pass | 0.00105839106597 | 2726 | Reference 0.46878723, candidate 0.46772884; minimum fitted bin 612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated K ions identified by topology index. |
| What | What is being tested? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | K, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16487053, candidate 0.16476123; minimum fitted bin 614. Score 0.000109303205951. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46878723, candidate 0.46772884; minimum fitted bin 612. Score 0.00105839106597. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
