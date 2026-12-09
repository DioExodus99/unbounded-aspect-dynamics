# Ion hydration and experience · individual phases

## Phase 28423

Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28424](#phase-28424) / [28425](#phase-28425)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.266660213696 | 1916 | 1637/1916 versus 2231/3796. |
| Odd units | pass | 0.242217035074 | 956 | 811/956 versus 1131/1866. |
| Even units | pass | 0.290468480138 | 960 | 826/960 versus 1100/1930. |
| Equal-unit matched difference | pass | 0.181639596006 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1637/1916 versus 2231/3796. Score 0.266660213696. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.181639596006. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28424, 28425. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28424

Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28423](#phase-28423) · Follow [28426](#phase-28426)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00517050199584 | 2890 | Reference 0.20309316, candidate 0.19792265; minimum fitted bin 43. |
| Odd to even Log | pass | 0.0100313462916 | 2890 | Reference 0.58919788, candidate 0.57916653; minimum fitted bin 43. |
| Even to odd Brier | pass | 0.00895460830633 | 2822 | Reference 0.20224013, candidate 0.19328552; minimum fitted bin 31. |
| Even to odd Log | pass | 0.0165482883897 | 2822 | Reference 0.58942134, candidate 0.57287306; minimum fitted bin 31. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20309316, candidate 0.19792265; minimum fitted bin 43. Score 0.00517050199584. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.58942134, candidate 0.57287306; minimum fitted bin 31. Score 0.0165482883897. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28426. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28425

Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28423](#phase-28423) · Follow [28427](#phase-28427)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0205599308445 | 2890 | Reference 0.21848258, candidate 0.19792265; minimum fitted bin 43. |
| Odd to even Log | pass | 0.0486308150904 | 2890 | Reference 0.62779735, candidate 0.57916653; minimum fitted bin 43. |
| Even to odd Brier | pass | 0.0204542812944 | 2822 | Reference 0.2137398, candidate 0.19328552; minimum fitted bin 31. |
| Even to odd Log | pass | 0.0454229118673 | 2822 | Reference 0.61829597, candidate 0.57287306; minimum fitted bin 31. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21848258, candidate 0.19792265; minimum fitted bin 43. Score 0.0205599308445. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61829597, candidate 0.57287306; minimum fitted bin 31. Score 0.0454229118673. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28427. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28426

Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28424](#phase-28424)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.00303278226034 | 74 | 1637/1916 versus 63/74. |
| 11 versus 01 | pass | 0.561542485022 | 461 | 1637/1916 versus 135/461. |
| 11 versus 00 | pass | 0.230955737414 | 1916 | 1637/1916 versus 2033/3261. |
| Worst across both unit halves | fail | -0.107325268817 | 31 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 1637/1916 versus 63/74. Score 0.00303278226034. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.107325268817. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28427

Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28425](#phase-28425)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000243252454046 | 2890 | Reference 0.21039011, candidate 0.21014686; minimum fitted bin 956. |
| Odd to even Log | pass | 0.000723812428328 | 2890 | Reference 0.60798069, candidate 0.60725688; minimum fitted bin 956. |
| Even to odd Brier | pass | 0.000391685646714 | 2822 | Reference 0.20400213, candidate 0.20361044; minimum fitted bin 960. |
| Even to odd Log | pass | 0.00110172842683 | 2822 | Reference 0.59520797, candidate 0.59410624; minimum fitted bin 960. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21039011, candidate 0.21014686; minimum fitted bin 956. Score 0.000243252454046. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.59520797, candidate 0.59410624; minimum fitted bin 960. Score 0.00110172842683. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28428

Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28429](#phase-28429) / [28430](#phase-28430)

**Conclusion** · Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0307751704354 | 1916 | 382/1916 versus 640/3796. |
| Odd units | pass | 0.0652470771839 | 956 | 213/956 versus 294/1866. |
| Even units | fail | -0.0032329447323 | 960 | 169/960 versus 346/1930. |
| Equal-unit matched difference | pass | 0.0846553280574 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Pooled rate difference, Odd units, Equal-unit matched difference. Failed: Even units. Pass. 382/1916 versus 640/3796. Score 0.0307751704354. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 91 eligible of 91 units. Score 0.0846553280574. |
| Can | Can all four conditions be affirmed? | No. Follow 28429, 28430. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 28429

Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28428](#phase-28428) · Follow [28431](#phase-28431)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00748879465576 | 2890 | Reference 0.14801972, candidate 0.14053093; minimum fitted bin 43. |
| Odd to even Log | pass | 0.0205066940336 | 2890 | Reference 0.4737416, candidate 0.45323491; minimum fitted bin 43. |
| Even to odd Brier | pass | 0.00790684735224 | 2822 | Reference 0.14763687, candidate 0.13973003; minimum fitted bin 31. |
| Even to odd Log | pass | 0.0225511435813 | 2822 | Reference 0.47175052, candidate 0.44919937; minimum fitted bin 31. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14801972, candidate 0.14053093; minimum fitted bin 43. Score 0.00748879465576. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47175052, candidate 0.44919937; minimum fitted bin 31. Score 0.0225511435813. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28431. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28430

Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28428](#phase-28428) · Follow [28432](#phase-28432)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00427805460531 | 2890 | Reference 0.14480898, candidate 0.14053093; minimum fitted bin 43. |
| Odd to even Log | pass | 0.00985656766558 | 2890 | Reference 0.46309148, candidate 0.45323491; minimum fitted bin 43. |
| Even to odd Brier | pass | 0.00295523796291 | 2822 | Reference 0.14268526, candidate 0.13973003; minimum fitted bin 31. |
| Even to odd Log | pass | 0.00592853921214 | 2822 | Reference 0.45512791, candidate 0.44919937; minimum fitted bin 31. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14480898, candidate 0.14053093; minimum fitted bin 43. Score 0.00427805460531. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.45512791, candidate 0.44919937; minimum fitted bin 31. Score 0.00592853921214. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28432. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28431

Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28429](#phase-28429)

**Conclusion** · Passed: 11 versus 00. Failed: 11 versus 10, 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0573830615584 | 74 | 382/1916 versus 19/74. |
| 11 versus 01 | fail | -0.262665350355 | 461 | 382/1916 versus 213/461. |
| 11 versus 00 | pass | 0.0742586997981 | 1916 | 382/1916 versus 408/3261. |
| Worst across both unit halves | fail | -0.28737296748 | 31 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 00. Failed: 11 versus 10, 11 versus 01, Worst across both unit halves. Fail. 382/1916 versus 19/74. Score -0.0573830615584. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.28737296748. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 28432

Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28430](#phase-28430)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.27977786338e-06 | 2890 | Reference 0.14673093, candidate 0.14672565; minimum fitted bin 956. |
| Odd to even Log | pass | 1.55017524215e-05 | 2890 | Reference 0.46959346, candidate 0.46957796; minimum fitted bin 956. |
| Even to odd Brier | fail | -2.20056535771e-08 | 2822 | Reference 0.14742914, candidate 0.14742916; minimum fitted bin 960. |
| Even to odd Log | fail | -7.5642552777e-08 | 2822 | Reference 0.47103769, candidate 0.47103777; minimum fitted bin 960. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.14673093, candidate 0.14672565; minimum fitted bin 956. Score 5.27977786338e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.47103769, candidate 0.47103777; minimum fitted bin 960. Score -7.5642552777e-08. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28433

Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28434](#phase-28434) / [28435](#phase-28435)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.329312692627 | 1916 | 57/1916 versus 1363/3796. |
| Odd units | fail | -0.337348141371 | 956 | 31/956 versus 690/1866. |
| Even units | fail | -0.321621329879 | 960 | 26/960 versus 673/1930. |
| Equal-unit matched difference | fail | -0.341164816361 | 91 | 91 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 57/1916 versus 1363/3796. Score -0.329312692627. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 91 eligible of 91 units. Score -0.341164816361. |
| Can | Can all four conditions be affirmed? | No. Follow 28434, 28435. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28434

Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28433](#phase-28433) · Follow [28436](#phase-28436)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00295746584473 | 2890 | Reference 0.15996156, candidate 0.15700409; minimum fitted bin 43. |
| Odd to even Log | pass | 0.00612281866774 | 2890 | Reference 0.4718428, candidate 0.46571998; minimum fitted bin 43. |
| Even to odd Brier | pass | 0.00668154990181 | 2822 | Reference 0.16324454, candidate 0.15656299; minimum fitted bin 31. |
| Even to odd Log | pass | 0.0162482149186 | 2822 | Reference 0.47941192, candidate 0.4631637; minimum fitted bin 31. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15996156, candidate 0.15700409; minimum fitted bin 43. Score 0.00295746584473. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47941192, candidate 0.4631637; minimum fitted bin 31. Score 0.0162482149186. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28436. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28435

Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28433](#phase-28433) · Follow [28437](#phase-28437)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00166237373305 | 2890 | Reference 0.15866646, candidate 0.15700409; minimum fitted bin 43. |
| Odd to even Log | pass | 0.00956232276008 | 2890 | Reference 0.47528231, candidate 0.46571998; minimum fitted bin 43. |
| Even to odd Brier | pass | 0.00188543112405 | 2822 | Reference 0.15844842, candidate 0.15656299; minimum fitted bin 31. |
| Even to odd Log | pass | 0.00610923093124 | 2822 | Reference 0.46927293, candidate 0.4631637; minimum fitted bin 31. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866646, candidate 0.15700409; minimum fitted bin 43. Score 0.00166237373305. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.46927293, candidate 0.4631637; minimum fitted bin 31. Score 0.00610923093124. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28437. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28436

Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28434](#phase-28434)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0107910624612 | 74 | 57/1916 versus 3/74. |
| 11 versus 01 | fail | -0.0938947735476 | 461 | 57/1916 versus 57/461. |
| 11 versus 00 | fail | -0.36982120576 | 1916 | 57/1916 versus 1303/3261. |
| Worst across both unit halves | fail | -0.384861778971 | 31 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 57/1916 versus 3/74. Score -0.0107910624612. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.384861778971. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28437

Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28435](#phase-28435)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00152049090318 | 2890 | Reference 0.16584642, candidate 0.16432593; minimum fitted bin 956. |
| Odd to even Log | pass | 0.00673461199644 | 2890 | Reference 0.5015765, candidate 0.49484188; minimum fitted bin 956. |
| Even to odd Brier | pass | 0.00128564177413 | 2822 | Reference 0.17193229, candidate 0.17064665; minimum fitted bin 960. |
| Even to odd Log | pass | 0.00626074922498 | 2822 | Reference 0.51353642, candidate 0.50727567; minimum fitted bin 960. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16584642, candidate 0.16432593; minimum fitted bin 956. Score 0.00152049090318. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.51353642, candidate 0.50727567; minimum fitted bin 960. Score 0.00626074922498. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28438

Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28439](#phase-28439) / [28440](#phase-28440)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.235386826125 | 918 | 803/918 versus 3065/4794. |
| Odd units | pass | 0.223066400556 | 475 | 415/475 versus 1527/2347. |
| Even units | pass | 0.247321776977 | 443 | 388/443 versus 1538/2447. |
| Equal-unit matched difference | pass | 0.185359904793 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 803/918 versus 3065/4794. Score 0.235386826125. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.185359904793. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28439, 28440. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28439

Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28438](#phase-28438) · Follow [28441](#phase-28441)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000841445839628 | 2890 | Reference 0.20309316, candidate 0.20225171; minimum fitted bin 475. |
| Odd to even Log | pass | 0.0016483145802 | 2890 | Reference 0.58919788, candidate 0.58754956; minimum fitted bin 475. |
| Even to odd Brier | pass | 0.00125466207001 | 2822 | Reference 0.20224013, candidate 0.20098547; minimum fitted bin 443. |
| Even to odd Log | pass | 0.00294904199304 | 2822 | Reference 0.58942134, candidate 0.5864723; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20309316, candidate 0.20225171; minimum fitted bin 475. Score 0.000841445839628. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.58942134, candidate 0.5864723; minimum fitted bin 443. Score 0.00294904199304. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28441. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28440

Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28438](#phase-28438) · Follow [28442](#phase-28442)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0193276948859 | 2890 | Reference 0.2215794, candidate 0.20225171; minimum fitted bin 475. |
| Odd to even Log | pass | 0.047597975947 | 2890 | Reference 0.63514754, candidate 0.58754956; minimum fitted bin 475. |
| Even to odd Brier | pass | 0.0121354653944 | 2822 | Reference 0.21312093, candidate 0.20098547; minimum fitted bin 443. |
| Even to odd Log | pass | 0.0306551472817 | 2822 | Reference 0.61712745, candidate 0.5864723; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.2215794, candidate 0.20225171; minimum fitted bin 475. Score 0.0193276948859. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61712745, candidate 0.5864723; minimum fitted bin 443. Score 0.0306551472817. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28442. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28441

Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28439](#phase-28439)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.037973937502 | 918 | 803/918 versus 897/1072. |
| 11 versus 01 | pass | 0.243896025843 | 918 | 803/918 versus 933/1479. |
| 11 versus 00 | pass | 0.324125796353 | 918 | 803/918 versus 1235/2243. |
| Worst across both unit halves | pass | 0.0218319025885 | 443 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 803/918 versus 897/1072. Score 0.037973937502. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0218319025885. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28442

Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28440](#phase-28440)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000200019221598 | 2890 | Reference 0.21716316, candidate 0.21696314; minimum fitted bin 475. |
| Odd to even Log | pass | 0.000597458931374 | 2890 | Reference 0.62386121, candidate 0.62326375; minimum fitted bin 475. |
| Even to odd Brier | pass | 0.000299128119555 | 2822 | Reference 0.20942252, candidate 0.2091234; minimum fitted bin 443. |
| Even to odd Log | pass | 0.000857726373218 | 2822 | Reference 0.60778379, candidate 0.60692607; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21716316, candidate 0.21696314; minimum fitted bin 475. Score 0.000200019221598. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.60778379, candidate 0.60692607; minimum fitted bin 443. Score 0.000857726373218. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28443

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28444](#phase-28444) / [28445](#phase-28445)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.125573633709 | 918 | 261/918 versus 761/4794. |
| Odd units | pass | 0.15861772027 | 475 | 148/475 versus 359/2347. |
| Even units | pass | 0.0907962115125 | 443 | 113/443 versus 402/2447. |
| Equal-unit matched difference | pass | 0.166540799861 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 261/918 versus 761/4794. Score 0.125573633709. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.166540799861. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28444, 28445. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28444

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28443](#phase-28443) · Follow [28446](#phase-28446)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00581063594346 | 2890 | Reference 0.14801972, candidate 0.14220909; minimum fitted bin 475. |
| Odd to even Log | pass | 0.0197850777153 | 2890 | Reference 0.4737416, candidate 0.45395652; minimum fitted bin 475. |
| Even to odd Brier | pass | 0.0043937522416 | 2822 | Reference 0.14763687, candidate 0.14324312; minimum fitted bin 443. |
| Even to odd Log | pass | 0.014931292098 | 2822 | Reference 0.47175052, candidate 0.45681923; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14801972, candidate 0.14220909; minimum fitted bin 475. Score 0.00581063594346. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47175052, candidate 0.45681923; minimum fitted bin 443. Score 0.014931292098. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28446. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28445

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28443](#phase-28443) · Follow [28447](#phase-28447)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00155339471633 | 2890 | Reference 0.14065569, candidate 0.14220909; minimum fitted bin 475. |
| Odd to even Log | fail | -0.00479837843886 | 2890 | Reference 0.44915815, candidate 0.45395652; minimum fitted bin 475. |
| Even to odd Brier | fail | -0.000556210658289 | 2822 | Reference 0.14268691, candidate 0.14324312; minimum fitted bin 443. |
| Even to odd Log | fail | -0.00171883344186 | 2822 | Reference 0.45510039, candidate 0.45681923; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.14065569, candidate 0.14220909; minimum fitted bin 475. Score -0.00155339471633. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Fail. Reference 0.45510039, candidate 0.45681923; minimum fitted bin 443. Score -0.00171883344186. |
| Can | Can all four conditions be affirmed? | No. Follow 28447. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28446

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28444](#phase-28444)

**Conclusion** · Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.153716710565 | 918 | 261/918 versus 140/1072. |
| 11 versus 01 | pass | 0.0321162947938 | 918 | 261/918 versus 373/1479. |
| 11 versus 00 | pass | 0.173747519516 | 918 | 261/918 versus 248/2243. |
| Worst across both unit halves | fail | -0.022477434131 | 443 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01, 11 versus 00. Failed: Worst across both unit halves. Pass. 261/918 versus 140/1072. Score 0.153716710565. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.022477434131. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 28447

Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28445](#phase-28445)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -9.38217527299e-06 | 2890 | Reference 0.14539215, candidate 0.14540154; minimum fitted bin 475. |
| Odd to even Log | fail | -2.47453984261e-05 | 2890 | Reference 0.46532258, candidate 0.46534733; minimum fitted bin 475. |
| Even to odd Brier | fail | -3.86402220083e-05 | 2822 | Reference 0.1456484, candidate 0.14568704; minimum fitted bin 443. |
| Even to odd Log | fail | -0.000112980757589 | 2822 | Reference 0.46530093, candidate 0.46541391; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.14539215, candidate 0.14540154; minimum fitted bin 475. Score -9.38217527299e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.46530093, candidate 0.46541391; minimum fitted bin 443. Score -0.000112980757589. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28448

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28449](#phase-28449) / [28450](#phase-28450)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.218328466138 | 918 | 60/918 versus 1360/4794. |
| Odd units | fail | -0.226197833741 | 475 | 32/475 versus 689/2347. |
| Even units | fail | -0.211007904828 | 443 | 28/443 versus 671/2447. |
| Equal-unit matched difference | fail | -0.226439134007 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 60/918 versus 1360/4794. Score -0.218328466138. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 90 eligible of 91 units. Score -0.226439134007. |
| Can | Can all four conditions be affirmed? | No. Follow 28449, 28450. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28449

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28448](#phase-28448) · Follow [28451](#phase-28451)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0792490840029 | 2890 | Reference 0.15996156, candidate 0.080712472; minimum fitted bin 475. |
| Odd to even Log | pass | 0.193795158322 | 2890 | Reference 0.4718428, candidate 0.27804764; minimum fitted bin 475. |
| Even to odd Brier | pass | 0.0822052518398 | 2822 | Reference 0.16324454, candidate 0.081039291; minimum fitted bin 443. |
| Even to odd Log | pass | 0.196855671152 | 2822 | Reference 0.47941192, candidate 0.28255624; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15996156, candidate 0.080712472; minimum fitted bin 475. Score 0.0792490840029. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.47941192, candidate 0.28255624; minimum fitted bin 443. Score 0.196855671152. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28451. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28450

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28448](#phase-28448) · Follow [28452](#phase-28452)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0500473478478 | 2890 | Reference 0.13075982, candidate 0.080712472; minimum fitted bin 475. |
| Odd to even Log | pass | 0.123939154899 | 2890 | Reference 0.4019868, candidate 0.27804764; minimum fitted bin 475. |
| Even to odd Brier | pass | 0.0575828641701 | 2822 | Reference 0.13862215, candidate 0.081039291; minimum fitted bin 443. |
| Even to odd Log | pass | 0.142892008823 | 2822 | Reference 0.42544825, candidate 0.28255624; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13075982, candidate 0.080712472; minimum fitted bin 475. Score 0.0500473478478. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.42544825, candidate 0.28255624; minimum fitted bin 443. Score 0.142892008823. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28452. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28451

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28449](#phase-28449)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0653594771242 | 918 | 60/918 versus 0/1072. |
| 11 versus 01 | fail | -0.732476898805 | 918 | 60/918 versus 1180/1479. |
| 11 versus 00 | fail | -0.0148901885022 | 918 | 60/918 versus 180/2243. |
| Worst across both unit halves | fail | -0.748058576193 | 443 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 60/918 versus 0/1072. Score 0.0653594771242. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.748058576193. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28452

Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28450](#phase-28450)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000348917003463 | 2890 | Reference 0.17908342, candidate 0.1787345; minimum fitted bin 475. |
| Odd to even Log | pass | 0.00132603588136 | 2890 | Reference 0.54036933, candidate 0.53904329; minimum fitted bin 475. |
| Even to odd Brier | pass | 0.000309387497349 | 2822 | Reference 0.18533417, candidate 0.18502478; minimum fitted bin 443. |
| Even to odd Log | pass | 0.00124574348732 | 2822 | Reference 0.55344208, candidate 0.55219634; minimum fitted bin 443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17908342, candidate 0.1787345; minimum fitted bin 475. Score 0.000348917003463. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.55344208, candidate 0.55219634; minimum fitted bin 443. Score 0.00124574348732. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28453

Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28454](#phase-28454) / [28455](#phase-28455)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.244403922371 | 892 | 788/892 versus 3080/4820. |
| Odd units | pass | 0.230691373404 | 456 | 402/456 versus 1540/2366. |
| Even units | pass | 0.257774238652 | 436 | 386/436 versus 1540/2454. |
| Equal-unit matched difference | pass | 0.190456294418 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 788/892 versus 3080/4820. Score 0.244403922371. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.190456294418. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28454, 28455. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28454

Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28453](#phase-28453) · Follow [28456](#phase-28456)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00361221394598 | 2890 | Reference 0.20973351, candidate 0.2061213; minimum fitted bin 456. |
| Odd to even Log | pass | 0.00889170456375 | 2890 | Reference 0.6066646, candidate 0.5977729; minimum fitted bin 456. |
| Even to odd Brier | pass | 0.00080663165862 | 2822 | Reference 0.20069926, candidate 0.19989263; minimum fitted bin 436. |
| Even to odd Log | pass | 0.00227147864313 | 2822 | Reference 0.58593695, candidate 0.58366547; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20973351, candidate 0.2061213; minimum fitted bin 456. Score 0.00361221394598. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.58593695, candidate 0.58366547; minimum fitted bin 436. Score 0.00227147864313. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28456. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28455

Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28453](#phase-28453) · Follow [28457](#phase-28457)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0123612844164 | 2890 | Reference 0.21848258, candidate 0.2061213; minimum fitted bin 456. |
| Odd to even Log | pass | 0.0300244505363 | 2890 | Reference 0.62779735, candidate 0.5977729; minimum fitted bin 456. |
| Even to odd Brier | pass | 0.0138471688544 | 2822 | Reference 0.2137398, candidate 0.19989263; minimum fitted bin 436. |
| Even to odd Log | pass | 0.0346305004277 | 2822 | Reference 0.61829597, candidate 0.58366547; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21848258, candidate 0.2061213; minimum fitted bin 456. Score 0.0123612844164. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61829597, candidate 0.58366547; minimum fitted bin 436. Score 0.0346305004277. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28457. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28456

Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28454](#phase-28454)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0848732732141 | 892 | 788/892 versus 872/1092. |
| 11 versus 01 | pass | 0.220781809123 | 892 | 788/892 versus 984/1485. |
| 11 versus 00 | pass | 0.337710345489 | 892 | 788/892 versus 1224/2243. |
| Worst across both unit halves | pass | 0.0625825315978 | 436 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 788/892 versus 872/1092. Score 0.0848732732141. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0625825315978. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28457

Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28455](#phase-28455)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000235307980236 | 2890 | Reference 0.21681449, candidate 0.21657918; minimum fitted bin 456. |
| Odd to even Log | pass | 0.000712724529566 | 2890 | Reference 0.6229227, candidate 0.62220997; minimum fitted bin 456. |
| Even to odd Brier | pass | 0.000336082702577 | 2822 | Reference 0.20921878, candidate 0.2088827; minimum fitted bin 436. |
| Even to odd Log | pass | 0.00098028650516 | 2822 | Reference 0.6072069, candidate 0.60622662; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21681449, candidate 0.21657918; minimum fitted bin 456. Score 0.000235307980236. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.6072069, candidate 0.60622662; minimum fitted bin 436. Score 0.00098028650516. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28458

Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28459](#phase-28459) / [28460](#phase-28460)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.114788902741 | 892 | 246/892 versus 776/4820. |
| Odd units | pass | 0.146672153757 | 456 | 138/456 versus 369/2366. |
| Even units | pass | 0.0818547512767 | 436 | 108/436 versus 407/2454. |
| Equal-unit matched difference | pass | 0.160590408366 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 246/892 versus 776/4820. Score 0.114788902741. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.160590408366. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28459, 28460. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28459

Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28458](#phase-28458) · Follow [28461](#phase-28461)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00149171556573 | 2890 | Reference 0.14619651, candidate 0.14470479; minimum fitted bin 456. |
| Odd to even Log | pass | 0.00535458631567 | 2890 | Reference 0.4678117, candidate 0.46245712; minimum fitted bin 456. |
| Even to odd Brier | pass | 0.00445545015527 | 2822 | Reference 0.1468684, candidate 0.14241295; minimum fitted bin 436. |
| Even to odd Log | pass | 0.0149496276379 | 2822 | Reference 0.46916009, candidate 0.45421046; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14619651, candidate 0.14470479; minimum fitted bin 456. Score 0.00149171556573. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.46916009, candidate 0.45421046; minimum fitted bin 436. Score 0.0149496276379. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28461. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28460

Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28458](#phase-28458) · Follow [28462](#phase-28462)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000104190086558 | 2890 | Reference 0.14480898, candidate 0.14470479; minimum fitted bin 456. |
| Odd to even Log | pass | 0.000634359244894 | 2890 | Reference 0.46309148, candidate 0.46245712; minimum fitted bin 456. |
| Even to odd Brier | pass | 0.000272315019073 | 2822 | Reference 0.14268526, candidate 0.14241295; minimum fitted bin 436. |
| Even to odd Log | pass | 0.000917449733066 | 2822 | Reference 0.45512791, candidate 0.45421046; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14480898, candidate 0.14470479; minimum fitted bin 456. Score 0.000104190086558. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.45512791, candidate 0.45421046; minimum fitted bin 436. Score 0.000917449733066. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28462. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28461

Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28459](#phase-28459)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.12560160318 | 892 | 246/892 versus 164/1092. |
| 11 versus 01 | pass | 0.0407679183464 | 892 | 246/892 versus 349/1485. |
| 11 versus 00 | pass | 0.158531075254 | 892 | 246/892 versus 263/2243. |
| Worst across both unit halves | pass | 0.0204336947456 | 436 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 246/892 versus 164/1092. Score 0.12560160318. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0204336947456. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28462

Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28460](#phase-28460)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -5.78328189893e-06 | 2890 | Reference 0.14559654, candidate 0.14560233; minimum fitted bin 456. |
| Odd to even Log | fail | -1.53797635803e-05 | 2890 | Reference 0.46595537, candidate 0.46597075; minimum fitted bin 456. |
| Even to odd Brier | fail | -2.94607212528e-05 | 2822 | Reference 0.14597701, candidate 0.14600647; minimum fitted bin 436. |
| Even to odd Log | fail | -8.73230469812e-05 | 2822 | Reference 0.46633714, candidate 0.46642446; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.14559654, candidate 0.14560233; minimum fitted bin 456. Score -5.78328189893e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.46633714, candidate 0.46642446; minimum fitted bin 436. Score -8.73230469812e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28463

Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28464](#phase-28464) / [28465](#phase-28465)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.143151666264 | 892 | 114/892 versus 1306/4820. |
| Odd units | fail | -0.176567528288 | 456 | 49/456 versus 672/2366. |
| Even units | fail | -0.109271139424 | 436 | 65/436 versus 634/2454. |
| Equal-unit matched difference | fail | -0.134962234703 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 114/892 versus 1306/4820. Score -0.143151666264. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 90 eligible of 91 units. Score -0.134962234703. |
| Can | Can all four conditions be affirmed? | No. Follow 28464, 28465. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28464

Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28463](#phase-28463) · Follow [28466](#phase-28466)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0578983007083 | 2890 | Reference 0.11774183, candidate 0.059843533; minimum fitted bin 456. |
| Odd to even Log | pass | 0.15943875297 | 2890 | Reference 0.3764522, candidate 0.21701344; minimum fitted bin 456. |
| Even to odd Brier | pass | 0.0678627226132 | 2822 | Reference 0.13113133, candidate 0.063268609; minimum fitted bin 436. |
| Even to odd Log | pass | 0.184671003748 | 2822 | Reference 0.41311193, candidate 0.22844092; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.11774183, candidate 0.059843533; minimum fitted bin 456. Score 0.0578983007083. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.41311193, candidate 0.22844092; minimum fitted bin 436. Score 0.184671003748. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28466. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28465

Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28463](#phase-28463) · Follow [28467](#phase-28467)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0988229310398 | 2890 | Reference 0.15866646, candidate 0.059843533; minimum fitted bin 456. |
| Odd to even Log | pass | 0.25826886242 | 2890 | Reference 0.47528231, candidate 0.21701344; minimum fitted bin 456. |
| Even to odd Brier | pass | 0.0951798144637 | 2822 | Reference 0.15844842, candidate 0.063268609; minimum fitted bin 436. |
| Even to odd Log | pass | 0.240832008473 | 2822 | Reference 0.46927293, candidate 0.22844092; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15866646, candidate 0.059843533; minimum fitted bin 456. Score 0.0988229310398. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.46927293, candidate 0.22844092; minimum fitted bin 436. Score 0.240832008473. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28467. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28466

Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28464](#phase-28464)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.842893280113 | 892 | 114/892 versus 1060/1092. |
| 11 versus 01 | pass | 0.127802690583 | 892 | 114/892 versus 0/1485. |
| 11 versus 00 | pass | 0.0181281475602 | 892 | 114/892 versus 246/2243. |
| Worst across both unit halves | fail | -0.860285795133 | 436 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 114/892 versus 1060/1092. Score -0.842893280113. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.860285795133. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28467

Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28465](#phase-28465)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.73652109172e-05 | 2890 | Reference 0.18211365, candidate 0.18205629; minimum fitted bin 456. |
| Odd to even Log | pass | 0.000193199330314 | 2890 | Reference 0.54952896, candidate 0.54933576; minimum fitted bin 456. |
| Even to odd Brier | pass | 5.62872245213e-05 | 2822 | Reference 0.18821597, candidate 0.18815969; minimum fitted bin 436. |
| Even to odd Log | pass | 0.000180709402519 | 2822 | Reference 0.56252918, candidate 0.56234848; minimum fitted bin 436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [later cone ≥2] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18211365, candidate 0.18205629; minimum fitted bin 456. Score 5.73652109172e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.56252918, candidate 0.56234848; minimum fitted bin 436. Score 0.000180709402519. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28468

Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28469](#phase-28469) / [28470](#phase-28470)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.23468280053 | 1909 | 1591/1909 versus 2277/3803. |
| Odd units | pass | 0.239374703343 | 978 | 826/978 versus 1116/1844. |
| Even units | pass | 0.22904778902 | 931 | 765/931 versus 1161/1959. |
| Equal-unit matched difference | pass | 0.154850710004 | 90 | 90 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1591/1909 versus 2277/3803. Score 0.23468280053. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 90 eligible of 91 units. Score 0.154850710004. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28469, 28470. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28469

Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28468](#phase-28468) · Follow [28471](#phase-28471)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00819724236889 | 2890 | Reference 0.20973351, candidate 0.20153627; minimum fitted bin 36. |
| Odd to even Log | pass | 0.0169649528019 | 2890 | Reference 0.6066646, candidate 0.58969965; minimum fitted bin 36. |
| Even to odd Brier | pass | 0.00902400222705 | 2822 | Reference 0.20069926, candidate 0.19167526; minimum fitted bin 39. |
| Even to odd Log | pass | 0.0186581661357 | 2822 | Reference 0.58593695, candidate 0.56727878; minimum fitted bin 39. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20973351, candidate 0.20153627; minimum fitted bin 36. Score 0.00819724236889. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.58593695, candidate 0.56727878; minimum fitted bin 39. Score 0.0186581661357. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28471. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28470

Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28468](#phase-28468) · Follow [28472](#phase-28472)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.020043133037 | 2890 | Reference 0.2215794, candidate 0.20153627; minimum fitted bin 36. |
| Odd to even Log | pass | 0.0454478913425 | 2890 | Reference 0.63514754, candidate 0.58969965; minimum fitted bin 36. |
| Even to odd Brier | pass | 0.0214456697591 | 2822 | Reference 0.21312093, candidate 0.19167526; minimum fitted bin 39. |
| Even to odd Log | pass | 0.0498486697314 | 2822 | Reference 0.61712745, candidate 0.56727878; minimum fitted bin 39. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.2215794, candidate 0.20153627; minimum fitted bin 36. Score 0.020043133037. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61712745, candidate 0.56727878; minimum fitted bin 39. Score 0.0498486697314. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28472. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28471

Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28469](#phase-28469)

**Conclusion** · Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.0865793609219 | 75 | 1591/1909 versus 69/75. |
| 11 versus 01 | pass | 0.536289491537 | 488 | 1591/1909 versus 145/488. |
| 11 versus 00 | pass | 0.196692244016 | 1909 | 1591/1909 versus 2063/3240. |
| Worst across both unit halves | fail | -0.101379823184 | 36 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 01, 11 versus 00. Failed: 11 versus 10, Worst across both unit halves. Fail. 1591/1909 versus 69/75. Score -0.0865793609219. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.101379823184. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 28472

Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28470](#phase-28470)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000120662479685 | 2890 | Reference 0.21381109, candidate 0.21369042; minimum fitted bin 978. |
| Odd to even Log | pass | 0.000364496167493 | 2890 | Reference 0.61635552, candidate 0.61599102; minimum fitted bin 978. |
| Even to odd Brier | pass | 0.000260045734808 | 2822 | Reference 0.20551886, candidate 0.20525881; minimum fitted bin 931. |
| Even to odd Log | pass | 0.0006919120957 | 2822 | Reference 0.59914591, candidate 0.598454; minimum fitted bin 931. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [later cone ≥2] and [later cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21381109, candidate 0.21369042; minimum fitted bin 978. Score 0.000120662479685. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.59914591, candidate 0.598454; minimum fitted bin 931. Score 0.0006919120957. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
