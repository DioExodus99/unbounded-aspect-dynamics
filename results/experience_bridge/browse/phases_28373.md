# Ion hydration and experience · individual phases

## Phase 28373

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28374](#phase-28374) / [28375](#phase-28375)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.438683652055 | 1367 | 796/1367 versus 624/4345. |
| Odd units | pass | 0.439821089726 | 714 | 417/714 versus 304/2108. |
| Even units | pass | 0.437349436355 | 653 | 379/653 versus 320/2237. |
| Equal-unit matched difference | pass | 0.45686439826 | 82 | 82 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 796/1367 versus 624/4345. Score 0.438683652055. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 82 eligible of 91 units. Score 0.45686439826. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28374, 28375. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28374

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28373](#phase-28373) · Follow [28376](#phase-28376)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0643617302635 | 2890 | Reference 0.18172391, candidate 0.11736218; minimum fitted bin 300. |
| Odd to even Log | pass | 0.177459609235 | 2890 | Reference 0.54874102, candidate 0.37128141; minimum fitted bin 300. |
| Even to odd Brier | pass | 0.0577077007771 | 2822 | Reference 0.1885815, candidate 0.1308738; minimum fitted bin 317. |
| Even to odd Log | pass | 0.155202759633 | 2822 | Reference 0.56396227, candidate 0.40875951; minimum fitted bin 317. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18172391, candidate 0.11736218; minimum fitted bin 300. Score 0.0643617302635. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56396227, candidate 0.40875951; minimum fitted bin 317. Score 0.155202759633. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28376. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28375

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28373](#phase-28373) · Follow [28377](#phase-28377)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000379658307854 | 2890 | Reference 0.11774183, candidate 0.11736218; minimum fitted bin 300. |
| Odd to even Log | pass | 0.00517078764645 | 2890 | Reference 0.3764522, candidate 0.37128141; minimum fitted bin 300. |
| Even to odd Brier | pass | 0.000257535320254 | 2822 | Reference 0.13113133, candidate 0.1308738; minimum fitted bin 317. |
| Even to odd Log | pass | 0.004352419727 | 2822 | Reference 0.41311193, candidate 0.40875951; minimum fitted bin 317. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.11774183, candidate 0.11736218; minimum fitted bin 300. Score 0.000379658307854. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.41311193, candidate 0.40875951; minimum fitted bin 317. Score 0.004352419727. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28377. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28376

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28374](#phase-28374)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.554737945613 | 1367 | 796/1367 versus 42/1524. |
| 11 versus 01 | fail | -0.0303448145035 | 617 | 796/1367 versus 378/617. |
| 11 versus 00 | pass | 0.489738017065 | 1367 | 796/1367 versus 204/2204. |
| Worst across both unit halves | fail | -0.0694441089657 | 300 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 796/1367 versus 42/1524. Score 0.554737945613. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.0694441089657. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28377

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28375](#phase-28375)

**Conclusion** · Passed: Odd to even Log. Failed: Odd to even Brier, Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000103104235292 | 2890 | Reference 0.15825504, candidate 0.15835814; minimum fitted bin 714. |
| Odd to even Log | pass | 6.54119416078e-05 | 2890 | Reference 0.49166682, candidate 0.49160141; minimum fitted bin 714. |
| Even to odd Brier | fail | -0.000342339883118 | 2822 | Reference 0.16296892, candidate 0.16331126; minimum fitted bin 653. |
| Even to odd Log | fail | -0.000507124229538 | 2822 | Reference 0.50127282, candidate 0.50177995; minimum fitted bin 653. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Log. Failed: Odd to even Brier, Even to odd Brier, Even to odd Log. Fail. Reference 0.15825504, candidate 0.15835814; minimum fitted bin 714. Score -0.000103104235292. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.50127282, candidate 0.50177995; minimum fitted bin 653. Score -0.000507124229538. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 28378

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28379](#phase-28379) / [28380](#phase-28380)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.348091029387 | 1237 | 1175/1237 versus 2693/4475. |
| Odd units | pass | 0.32246791934 | 640 | 600/640 versus 1342/2182. |
| Even units | pass | 0.373964604239 | 597 | 575/597 versus 1351/2293. |
| Equal-unit matched difference | pass | 0.261342806665 | 83 | 83 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1175/1237 versus 2693/4475. Score 0.348091029387. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 83 eligible of 91 units. Score 0.261342806665. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28379, 28380. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28379

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28378](#phase-28378) · Follow [28381](#phase-28381)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00373578536656 | 2890 | Reference 0.16524754, candidate 0.16151175; minimum fitted bin 531. |
| Odd to even Log | pass | 0.0110569978921 | 2890 | Reference 0.49615502, candidate 0.48509802; minimum fitted bin 531. |
| Even to odd Brier | pass | 0.000981166853853 | 2822 | Reference 0.16515131, candidate 0.16417014; minimum fitted bin 597. |
| Even to odd Log | pass | 0.00377439150756 | 2822 | Reference 0.49988166, candidate 0.49610727; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16524754, candidate 0.16151175; minimum fitted bin 531. Score 0.00373578536656. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.49988166, candidate 0.49610727; minimum fitted bin 597. Score 0.00377439150756. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28381. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28380

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28378](#phase-28378) · Follow [28382](#phase-28382)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0569708322489 | 2890 | Reference 0.21848258, candidate 0.16151175; minimum fitted bin 531. |
| Odd to even Log | pass | 0.142699328505 | 2890 | Reference 0.62779735, candidate 0.48509802; minimum fitted bin 531. |
| Even to odd Brier | pass | 0.0495696605105 | 2822 | Reference 0.2137398, candidate 0.16417014; minimum fitted bin 597. |
| Even to odd Log | pass | 0.122188696086 | 2822 | Reference 0.61829597, candidate 0.49610727; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21848258, candidate 0.16151175; minimum fitted bin 531. Score 0.0569708322489. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61829597, candidate 0.49610727; minimum fitted bin 597. Score 0.122188696086. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28382. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28381

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28379](#phase-28379)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.076843672379 | 1237 | 1175/1237 versus 1444/1654. |
| 11 versus 01 | pass | 0.426194528358 | 1140 | 1175/1237 versus 597/1140. |
| 11 versus 00 | pass | 0.562014372436 | 1237 | 1175/1237 versus 652/1681. |
| Worst across both unit halves | pass | 0.0719827586207 | 531 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1175/1237 versus 1444/1654. Score 0.076843672379. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0719827586207. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28382

Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28380](#phase-28380)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00105258038882 | 2890 | Reference 0.20715327, candidate 0.20610069; minimum fitted bin 640. |
| Odd to even Log | pass | 0.00364805401724 | 2890 | Reference 0.59796585, candidate 0.59431779; minimum fitted bin 640. |
| Even to odd Brier | pass | 0.00146358614605 | 2822 | Reference 0.19992295, candidate 0.19845936; minimum fitted bin 597. |
| Even to odd Log | pass | 0.00517722170477 | 2822 | Reference 0.58309518, candidate 0.57791796; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20715327, candidate 0.20610069; minimum fitted bin 640. Score 0.00105258038882. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58309518, candidate 0.57791796; minimum fitted bin 597. Score 0.00517722170477. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28383

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28384](#phase-28384) / [28385](#phase-28385)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0818541885893 | 1237 | 142/1237 versus 880/4475. |
| Odd units | fail | -0.0585672548121 | 640 | 86/640 versus 421/2182. |
| Even units | fail | -0.106372098901 | 597 | 56/597 versus 459/2293. |
| Equal-unit matched difference | fail | -0.0360529013867 | 83 | 83 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 142/1237 versus 880/4475. Score -0.0818541885893. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 83 eligible of 91 units. Score -0.0360529013867. |
| Can | Can all four conditions be affirmed? | No. Follow 28384, 28385. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28384

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28383](#phase-28383) · Follow [28386](#phase-28386)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0026877436362 | 2890 | Reference 0.13790181, candidate 0.13521407; minimum fitted bin 531. |
| Odd to even Log | pass | 0.0067245762941 | 2890 | Reference 0.43845651, candidate 0.43173193; minimum fitted bin 531. |
| Even to odd Brier | pass | 0.0074199477296 | 2822 | Reference 0.14150032, candidate 0.13408037; minimum fitted bin 597. |
| Even to odd Log | pass | 0.019584926151 | 2822 | Reference 0.45169841, candidate 0.43211348; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13790181, candidate 0.13521407; minimum fitted bin 531. Score 0.0026877436362. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45169841, candidate 0.43211348; minimum fitted bin 597. Score 0.019584926151. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28386. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28385

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28383](#phase-28383) · Follow [28387](#phase-28387)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00959491319656 | 2890 | Reference 0.14480898, candidate 0.13521407; minimum fitted bin 531. |
| Odd to even Log | pass | 0.031359544474 | 2890 | Reference 0.46309148, candidate 0.43173193; minimum fitted bin 531. |
| Even to odd Brier | pass | 0.00860489371012 | 2822 | Reference 0.14268526, candidate 0.13408037; minimum fitted bin 597. |
| Even to odd Log | pass | 0.0230144322526 | 2822 | Reference 0.45512791, candidate 0.43211348; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14480898, candidate 0.13521407; minimum fitted bin 531. Score 0.00959491319656. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.45512791, candidate 0.43211348; minimum fitted bin 597. Score 0.0230144322526. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28387. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28386

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28384](#phase-28384)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0374057061639 | 1237 | 142/1237 versus 128/1654. |
| 11 versus 01 | fail | -0.282574564949 | 1140 | 142/1237 versus 453/1140. |
| 11 versus 00 | fail | -0.063076459185 | 1237 | 142/1237 versus 299/1681. |
| Worst across both unit halves | fail | -0.291237052731 | 531 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 142/1237 versus 128/1654. Score 0.0374057061639. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.291237052731. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28387

Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28385](#phase-28385)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.60622459779e-05 | 2890 | Reference 0.14557504, candidate 0.14555898; minimum fitted bin 640. |
| Odd to even Log | pass | 6.11507073064e-05 | 2890 | Reference 0.46559274, candidate 0.46553159; minimum fitted bin 640. |
| Even to odd Brier | pass | 9.26618726471e-08 | 2822 | Reference 0.14679181, candidate 0.14679172; minimum fitted bin 597. |
| Even to odd Log | pass | 1.0910792293e-06 | 2822 | Reference 0.46876241, candidate 0.46876132; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14557504, candidate 0.14555898; minimum fitted bin 640. Score 1.60622459779e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46876241, candidate 0.46876132; minimum fitted bin 597. Score 1.0910792293e-06. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28388

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28389](#phase-28389) / [28390](#phase-28390)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.267788621778 | 1237 | 48/1237 versus 1372/4475. |
| Odd units | fail | -0.273848533456 | 640 | 28/640 versus 693/2182. |
| Even units | fail | -0.262617784372 | 597 | 20/597 versus 679/2293. |
| Equal-unit matched difference | fail | -0.2781582666 | 83 | 83 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 48/1237 versus 1372/4475. Score -0.267788621778. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 83 eligible of 91 units. Score -0.2781582666. |
| Can | Can all four conditions be affirmed? | No. Follow 28389, 28390. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28389

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28388](#phase-28388) · Follow [28391](#phase-28391)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0282246447052 | 2890 | Reference 0.18172391, candidate 0.15349926; minimum fitted bin 531. |
| Odd to even Log | pass | 0.0840378114901 | 2890 | Reference 0.54874102, candidate 0.46470321; minimum fitted bin 531. |
| Even to odd Brier | pass | 0.0333743887611 | 2822 | Reference 0.1885815, candidate 0.15520711; minimum fitted bin 597. |
| Even to odd Log | pass | 0.100148578169 | 2822 | Reference 0.56396227, candidate 0.46381369; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18172391, candidate 0.15349926; minimum fitted bin 531. Score 0.0282246447052. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56396227, candidate 0.46381369; minimum fitted bin 597. Score 0.100148578169. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28391. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28390

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28388](#phase-28388) · Follow [28392](#phase-28392)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00516720308103 | 2890 | Reference 0.15866646, candidate 0.15349926; minimum fitted bin 531. |
| Odd to even Log | pass | 0.0105790993517 | 2890 | Reference 0.47528231, candidate 0.46470321; minimum fitted bin 531. |
| Even to odd Brier | pass | 0.0032413151547 | 2822 | Reference 0.15844842, candidate 0.15520711; minimum fitted bin 597. |
| Even to odd Log | pass | 0.00545924298834 | 2822 | Reference 0.46927293, candidate 0.46381369; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866646, candidate 0.15349926; minimum fitted bin 531. Score 0.00516720308103. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.46927293, candidate 0.46381369; minimum fitted bin 597. Score 0.00545924298834. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28392. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28391

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28389](#phase-28389)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.438826430915 | 1237 | 48/1237 versus 790/1654. |
| 11 versus 01 | fail | -0.0190911798494 | 1140 | 48/1237 versus 66/1140. |
| 11 versus 00 | fail | -0.268156585779 | 1237 | 48/1237 versus 516/1681. |
| Worst across both unit halves | fail | -0.443539978806 | 531 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 48/1237 versus 790/1654. Score -0.438826430915. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.443539978806. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28392

Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28390](#phase-28390)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00080884845683 | 2890 | Reference 0.17494022, candidate 0.17413137; minimum fitted bin 640. |
| Odd to even Log | pass | 0.00335486694039 | 2890 | Reference 0.52779133, candidate 0.52443646; minimum fitted bin 640. |
| Even to odd Brier | pass | 0.00074559066766 | 2822 | Reference 0.1809053, candidate 0.18015971; minimum fitted bin 597. |
| Even to odd Log | pass | 0.0034018002767 | 2822 | Reference 0.53963765, candidate 0.53623585; minimum fitted bin 597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17494022, candidate 0.17413137; minimum fitted bin 640. Score 0.00080884845683. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.53963765, candidate 0.53623585; minimum fitted bin 597. Score 0.0034018002767. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28393

Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28394](#phase-28394) / [28395](#phase-28395)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.30616813527 | 1292 | 1181/1292 versus 2687/4420. |
| Odd units | pass | 0.29590845551 | 678 | 619/678 versus 1323/2144. |
| Even units | pass | 0.316012433952 | 614 | 562/614 versus 1364/2276. |
| Equal-unit matched difference | pass | 0.215503677727 | 82 | 82 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1181/1292 versus 2687/4420. Score 0.30616813527. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 82 eligible of 91 units. Score 0.215503677727. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28394, 28395. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28394

Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28393](#phase-28393) · Follow [28396](#phase-28396)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000688529588764 | 2890 | Reference 0.16524754, candidate 0.16455901; minimum fitted bin 523. |
| Odd to even Log | pass | 0.00103671152065 | 2890 | Reference 0.49615502, candidate 0.4951183; minimum fitted bin 523. |
| Even to odd Brier | pass | 0.00131163895489 | 2822 | Reference 0.16515131, candidate 0.16383967; minimum fitted bin 582. |
| Even to odd Log | pass | 0.0025791315498 | 2822 | Reference 0.49988166, candidate 0.49730253; minimum fitted bin 582. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16524754, candidate 0.16455901; minimum fitted bin 523. Score 0.000688529588764. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.49988166, candidate 0.49730253; minimum fitted bin 582. Score 0.0025791315498. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28396. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28395

Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28393](#phase-28393) · Follow [28397](#phase-28397)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0570203966688 | 2890 | Reference 0.2215794, candidate 0.16455901; minimum fitted bin 523. |
| Odd to even Log | pass | 0.140029234701 | 2890 | Reference 0.63514754, candidate 0.4951183; minimum fitted bin 523. |
| Even to odd Brier | pass | 0.0492812629478 | 2822 | Reference 0.21312093, candidate 0.16383967; minimum fitted bin 582. |
| Even to odd Log | pass | 0.119824917939 | 2822 | Reference 0.61712745, candidate 0.49730253; minimum fitted bin 582. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.2215794, candidate 0.16455901; minimum fitted bin 523. Score 0.0570203966688. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61712745, candidate 0.49730253; minimum fitted bin 582. Score 0.119824917939. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28397. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28396

Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28394](#phase-28394)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0147746172627 | 1292 | 1181/1292 versus 1438/1599. |
| 11 versus 01 | pass | 0.411824243868 | 1105 | 1181/1292 versus 555/1105. |
| 11 versus 00 | pass | 0.509657782878 | 1292 | 1181/1292 versus 694/1716. |
| Worst across both unit halves | fail | -0.00255235296366 | 523 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 1181/1292 versus 1438/1599. Score 0.0147746172627. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.00255235296366. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28397

Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28395](#phase-28395)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000575635748624 | 2890 | Reference 0.21063733, candidate 0.21006169; minimum fitted bin 678. |
| Odd to even Log | pass | 0.00188264369624 | 2890 | Reference 0.60738806, candidate 0.60550542; minimum fitted bin 678. |
| Even to odd Brier | pass | 0.000844772264764 | 2822 | Reference 0.20240335, candidate 0.20155858; minimum fitted bin 614. |
| Even to odd Log | pass | 0.00262942451458 | 2822 | Reference 0.59024173, candidate 0.5876123; minimum fitted bin 614. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21063733, candidate 0.21006169; minimum fitted bin 678. Score 0.000575635748624. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.59024173, candidate 0.5876123; minimum fitted bin 614. Score 0.00262942451458. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28398

Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28399](#phase-28399) / [28400](#phase-28400)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0691831388426 | 1292 | 162/1292 versus 860/4420. |
| Odd units | fail | -0.0539875291683 | 678 | 94/678 versus 413/2144. |
| Even units | fail | -0.0856480023815 | 614 | 68/614 versus 447/2276. |
| Equal-unit matched difference | fail | -0.0314238551095 | 82 | 82 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 162/1292 versus 860/4420. Score -0.0691831388426. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 82 eligible of 91 units. Score -0.0314238551095. |
| Can | Can all four conditions be affirmed? | No. Follow 28399, 28400. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28399

Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28398](#phase-28398) · Follow [28401](#phase-28401)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00955589734475 | 2890 | Reference 0.13790181, candidate 0.12834591; minimum fitted bin 523. |
| Odd to even Log | pass | 0.0254636036386 | 2890 | Reference 0.43845651, candidate 0.4129929; minimum fitted bin 523. |
| Even to odd Brier | pass | 0.00756747226644 | 2822 | Reference 0.14150032, candidate 0.13393284; minimum fitted bin 582. |
| Even to odd Log | pass | 0.0204422114872 | 2822 | Reference 0.45169841, candidate 0.4312562; minimum fitted bin 582. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13790181, candidate 0.12834591; minimum fitted bin 523. Score 0.00955589734475. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45169841, candidate 0.4312562; minimum fitted bin 582. Score 0.0204422114872. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28401. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28400

Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28398](#phase-28398) · Follow [28402](#phase-28402)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0123097762958 | 2890 | Reference 0.14065569, candidate 0.12834591; minimum fitted bin 523. |
| Odd to even Log | pass | 0.0361652420324 | 2890 | Reference 0.44915815, candidate 0.4129929; minimum fitted bin 523. |
| Even to odd Brier | pass | 0.0087540647364 | 2822 | Reference 0.14268691, candidate 0.13393284; minimum fitted bin 582. |
| Even to odd Log | pass | 0.023844196418 | 2822 | Reference 0.45510039, candidate 0.4312562; minimum fitted bin 582. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14065569, candidate 0.12834591; minimum fitted bin 523. Score 0.0123097762958. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.45510039, candidate 0.4312562; minimum fitted bin 582. Score 0.023844196418. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28402. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28401

Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28399](#phase-28399)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0578447830203 | 1292 | 162/1292 versus 108/1599. |
| 11 versus 01 | fail | -0.301762324363 | 1105 | 162/1292 versus 472/1105. |
| 11 versus 00 | fail | -0.0377831662661 | 1292 | 162/1292 versus 280/1716. |
| Worst across both unit halves | fail | -0.325676931171 | 523 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 162/1292 versus 108/1599. Score 0.0578447830203. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.325676931171. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28402

Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28400](#phase-28400)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.01327257368e-05 | 2890 | Reference 0.14580294, candidate 0.14579281; minimum fitted bin 678. |
| Odd to even Log | pass | 3.81522043691e-05 | 2890 | Reference 0.46640458, candidate 0.46636643; minimum fitted bin 678. |
| Even to odd Brier | pass | 3.54489742616e-06 | 2822 | Reference 0.14688001, candidate 0.14687647; minimum fitted bin 614. |
| Even to odd Log | pass | 1.48977518285e-05 | 2822 | Reference 0.46909225, candidate 0.46907735; minimum fitted bin 614. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14580294, candidate 0.14579281; minimum fitted bin 678. Score 1.01327257368e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46909225, candidate 0.46907735; minimum fitted bin 614. Score 1.48977518285e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28403

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28404](#phase-28404) / [28405](#phase-28405)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.431912360086 | 1292 | 753/1292 versus 667/4420. |
| Odd units | pass | 0.430543631401 | 678 | 395/678 versus 326/2144. |
| Even units | pass | 0.433237636175 | 614 | 358/614 versus 341/2276. |
| Equal-unit matched difference | pass | 0.447998205942 | 82 | 82 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 753/1292 versus 667/4420. Score 0.431912360086. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 82 eligible of 91 units. Score 0.447998205942. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28404, 28405. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28404

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28403](#phase-28403) · Follow [28406](#phase-28406)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0529826204904 | 2890 | Reference 0.18172391, candidate 0.12874129; minimum fitted bin 523. |
| Odd to even Log | pass | 0.150783956283 | 2890 | Reference 0.54874102, candidate 0.39795706; minimum fitted bin 523. |
| Even to odd Brier | pass | 0.0521547816926 | 2822 | Reference 0.1885815, candidate 0.13642672; minimum fitted bin 582. |
| Even to odd Log | pass | 0.142925019976 | 2822 | Reference 0.56396227, candidate 0.42103725; minimum fitted bin 582. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18172391, candidate 0.12874129; minimum fitted bin 523. Score 0.0529826204904. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56396227, candidate 0.42103725; minimum fitted bin 582. Score 0.142925019976. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28406. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28405

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28403](#phase-28403) · Follow [28407](#phase-28407)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00201853482283 | 2890 | Reference 0.13075982, candidate 0.12874129; minimum fitted bin 523. |
| Odd to even Log | pass | 0.00402973662801 | 2890 | Reference 0.4019868, candidate 0.39795706; minimum fitted bin 523. |
| Even to odd Brier | pass | 0.00219543919427 | 2822 | Reference 0.13862215, candidate 0.13642672; minimum fitted bin 582. |
| Even to odd Log | pass | 0.00441100645251 | 2822 | Reference 0.42544825, candidate 0.42103725; minimum fitted bin 582. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13075982, candidate 0.12874129; minimum fitted bin 523. Score 0.00201853482283. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42544825, candidate 0.42103725; minimum fitted bin 582. Score 0.00441100645251. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28407. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28406

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28404](#phase-28404)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.529659113571 | 1292 | 753/1292 versus 85/1599. |
| 11 versus 01 | pass | 0.142093355561 | 1105 | 753/1292 versus 487/1105. |
| 11 versus 00 | pass | 0.5274560321 | 1292 | 753/1292 versus 95/1716. |
| Worst across both unit halves | pass | 0.139762920179 | 523 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 753/1292 versus 85/1599. Score 0.529659113571. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.139762920179. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28407

Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28405](#phase-28405)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000136837173195 | 2890 | Reference 0.15998258, candidate 0.16011942; minimum fitted bin 678. |
| Odd to even Log | fail | -6.66822993899e-05 | 2890 | Reference 0.49615436, candidate 0.49622104; minimum fitted bin 678. |
| Even to odd Brier | fail | -0.000347190418676 | 2822 | Reference 0.1648016, candidate 0.16514879; minimum fitted bin 614. |
| Even to odd Log | fail | -0.000566479887471 | 2822 | Reference 0.50608808, candidate 0.50665456; minimum fitted bin 614. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later full shell ≥6] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.15998258, candidate 0.16011942; minimum fitted bin 678. Score -0.000136837173195. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.50608808, candidate 0.50665456; minimum fitted bin 614. Score -0.000566479887471. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28408

Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28409](#phase-28409) / [28410](#phase-28410)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.285917759831 | 870 | 800/870 versus 3068/4842. |
| Odd units | pass | 0.262430318142 | 457 | 415/457 versus 1527/2365. |
| Even units | pass | 0.310079853294 | 413 | 385/413 versus 1541/2477. |
| Equal-unit matched difference | pass | 0.226213641693 | 88 | 88 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 800/870 versus 3068/4842. Score 0.285917759831. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 88 eligible of 91 units. Score 0.226213641693. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28409, 28410. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28409

Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28408](#phase-28408) · Follow [28411](#phase-28411)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.010359886006 | 2890 | Reference 0.20309316, candidate 0.19273327; minimum fitted bin 457. |
| Odd to even Log | pass | 0.0240723549352 | 2890 | Reference 0.58919788, candidate 0.56512552; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.0120031646163 | 2822 | Reference 0.20224013, candidate 0.19023696; minimum fitted bin 413. |
| Even to odd Log | pass | 0.0280235644345 | 2822 | Reference 0.58942134, candidate 0.56139778; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20309316, candidate 0.19273327; minimum fitted bin 457. Score 0.010359886006. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.58942134, candidate 0.56139778; minimum fitted bin 413. Score 0.0280235644345. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28411. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28410

Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28408](#phase-28408) · Follow [28412](#phase-28412)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0170002443842 | 2890 | Reference 0.20973351, candidate 0.19273327; minimum fitted bin 457. |
| Odd to even Log | pass | 0.0415390777613 | 2890 | Reference 0.6066646, candidate 0.56512552; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.0104623004086 | 2822 | Reference 0.20069926, candidate 0.19023696; minimum fitted bin 413. |
| Even to odd Log | pass | 0.0245391661275 | 2822 | Reference 0.58593695, candidate 0.56139778; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20973351, candidate 0.19273327; minimum fitted bin 457. Score 0.0170002443842. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.58593695, candidate 0.56139778; minimum fitted bin 413. Score 0.0245391661275. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28412. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28411

Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28409](#phase-28409)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.115968801314 | 870 | 800/870 versus 900/1120. |
| 11 versus 01 | pass | 0.147547411214 | 870 | 800/870 versus 860/1114. |
| 11 versus 00 | pass | 0.418006487554 | 870 | 800/870 versus 1308/2608. |
| Worst across both unit halves | pass | 0.110968811506 | 413 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 800/870 versus 900/1120. Score 0.115968801314. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.110968811506. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28412

Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28410](#phase-28410)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000439456392882 | 2890 | Reference 0.21482413, candidate 0.21438467; minimum fitted bin 457. |
| Odd to even Log | pass | 0.00140521196713 | 2890 | Reference 0.61764503, candidate 0.61623982; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.000623950672173 | 2822 | Reference 0.20718473, candidate 0.20656078; minimum fitted bin 413. |
| Even to odd Log | pass | 0.00201292780393 | 2822 | Reference 0.60171937, candidate 0.59970644; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21482413, candidate 0.21438467; minimum fitted bin 457. Score 0.000439456392882. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.60171937, candidate 0.59970644; minimum fitted bin 413. Score 0.00201292780393. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28413

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28414](#phase-28414) / [28415](#phase-28415)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0872395276959 | 870 | 220/870 versus 802/4842. |
| Odd units | pass | 0.130277894717 | 457 | 132/457 versus 375/2365. |
| Even units | pass | 0.0406891097858 | 413 | 88/413 versus 427/2477. |
| Equal-unit matched difference | pass | 0.143028655136 | 88 | 88 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 220/870 versus 802/4842. Score 0.0872395276959. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 88 eligible of 91 units. Score 0.143028655136. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28414, 28415. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28414

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28413](#phase-28413) · Follow [28416](#phase-28416)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000356882340907 | 2890 | Reference 0.14801972, candidate 0.14766284; minimum fitted bin 457. |
| Odd to even Log | pass | 0.00143142111209 | 2890 | Reference 0.4737416, candidate 0.47231018; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.000918220072722 | 2822 | Reference 0.14763687, candidate 0.14671865; minimum fitted bin 413. |
| Even to odd Log | pass | 0.00285715492744 | 2822 | Reference 0.47175052, candidate 0.46889336; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14801972, candidate 0.14766284; minimum fitted bin 457. Score 0.000356882340907. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47175052, candidate 0.46889336; minimum fitted bin 413. Score 0.00285715492744. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28416. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28415

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28413](#phase-28413) · Follow [28417](#phase-28417)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00146633223037 | 2890 | Reference 0.14619651, candidate 0.14766284; minimum fitted bin 457. |
| Odd to even Log | fail | -0.00449847818516 | 2890 | Reference 0.4678117, candidate 0.47231018; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.000149745819587 | 2822 | Reference 0.1468684, candidate 0.14671865; minimum fitted bin 413. |
| Even to odd Log | pass | 0.000266728463117 | 2822 | Reference 0.46916009, candidate 0.46889336; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.14619651, candidate 0.14766284; minimum fitted bin 457. Score -0.00146633223037. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.46916009, candidate 0.46889336; minimum fitted bin 413. Score 0.000266728463117. |
| Can | Can all four conditions be affirmed? | No. Follow 28417. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28416

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28414](#phase-28414)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0912664203612 | 870 | 220/870 versus 181/1120. |
| 11 versus 01 | pass | 0.0823170102561 | 870 | 220/870 versus 190/1114. |
| 11 versus 00 | pass | 0.0876128270221 | 870 | 220/870 versus 431/2608. |
| Worst across both unit halves | pass | 0.0191791897966 | 413 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 220/870 versus 181/1120. Score 0.0912664203612. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0191791897966. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28417

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28415](#phase-28415)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 1.2418831122e-05 | 2890 | Reference 0.14631673, candidate 0.14630431; minimum fitted bin 457. |
| Odd to even Log | pass | 3.41525895807e-05 | 2890 | Reference 0.46820583, candidate 0.46817168; minimum fitted bin 457. |
| Even to odd Brier | fail | -8.88233294527e-06 | 2822 | Reference 0.14671138, candidate 0.14672026; minimum fitted bin 413. |
| Even to odd Log | fail | -2.81199037887e-05 | 2822 | Reference 0.46865667, candidate 0.46868479; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.14631673, candidate 0.14630431; minimum fitted bin 457. Score 1.2418831122e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.46865667, candidate 0.46868479; minimum fitted bin 413. Score -2.81199037887e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28418

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28419](#phase-28419) / [28420](#phase-28420)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.211910153969 | 870 | 60/870 versus 1360/4842. |
| Odd units | fail | -0.221310042052 | 457 | 32/457 versus 689/2365. |
| Even units | fail | -0.203095598147 | 413 | 28/413 versus 671/2477. |
| Equal-unit matched difference | fail | -0.218380559708 | 88 | 88 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 60/870 versus 1360/4842. Score -0.211910153969. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 88 eligible of 91 units. Score -0.218380559708. |
| Can | Can all four conditions be affirmed? | No. Follow 28419, 28420. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28419

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28418](#phase-28418) · Follow [28421](#phase-28421)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.114653656529 | 2890 | Reference 0.15996156, candidate 0.0453079; minimum fitted bin 457. |
| Odd to even Log | pass | 0.30004910961 | 2890 | Reference 0.4718428, candidate 0.17179369; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.110638167065 | 2822 | Reference 0.16324454, candidate 0.052606375; minimum fitted bin 413. |
| Even to odd Log | pass | 0.28700943305 | 2822 | Reference 0.47941192, candidate 0.19240248; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15996156, candidate 0.0453079; minimum fitted bin 457. Score 0.114653656529. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47941192, candidate 0.19240248; minimum fitted bin 413. Score 0.28700943305. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28421. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28420

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28418](#phase-28418) · Follow [28422](#phase-28422)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0724339340859 | 2890 | Reference 0.11774183, candidate 0.0453079; minimum fitted bin 457. |
| Odd to even Log | pass | 0.204658504252 | 2890 | Reference 0.3764522, candidate 0.17179369; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.0785249564369 | 2822 | Reference 0.13113133, candidate 0.052606375; minimum fitted bin 413. |
| Even to odd Log | pass | 0.220709444338 | 2822 | Reference 0.41311193, candidate 0.19240248; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.11774183, candidate 0.0453079; minimum fitted bin 457. Score 0.0724339340859. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.41311193, candidate 0.19240248; minimum fitted bin 413. Score 0.220709444338. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28422. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28421

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28419](#phase-28419)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0689655172414 | 870 | 60/870 versus 0/1120. |
| 11 versus 01 | fail | -0.931034482759 | 870 | 60/870 versus 1114/1114. |
| 11 versus 00 | fail | -0.0253596361329 | 870 | 60/870 versus 246/2608. |
| Worst across both unit halves | fail | -0.932203389831 | 413 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 60/870 versus 0/1120. Score 0.0689655172414. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.932203389831. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28422

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28420](#phase-28420)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000301596417104 | 2890 | Reference 0.17962437, candidate 0.17932277; minimum fitted bin 457. |
| Odd to even Log | pass | 0.00113574675246 | 2890 | Reference 0.54198659, candidate 0.54085084; minimum fitted bin 457. |
| Even to odd Brier | pass | 0.000275394660391 | 2822 | Reference 0.18576787, candidate 0.18549247; minimum fitted bin 413. |
| Even to odd Log | pass | 0.00109032943872 | 2822 | Reference 0.55477781, candidate 0.55368748; minimum fitted bin 413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17962437, candidate 0.17932277; minimum fitted bin 457. Score 0.000301596417104. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.55477781, candidate 0.55368748; minimum fitted bin 413. Score 0.00109032943872. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
