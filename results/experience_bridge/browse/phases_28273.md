# Ion hydration and experience · individual phases

## Phase 28273

Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28274](#phase-28274) / [28275](#phase-28275)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.412860023041 | 2240 | 2079/2240 versus 1789/3472. |
| Odd units | pass | 0.392524989135 | 1170 | 1074/1170 versus 868/1652. |
| Even units | pass | 0.433208380405 | 1070 | 1005/1070 versus 921/1820. |
| Equal-unit matched difference | pass | 0.301823544647 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 2079/2240 versus 1789/3472. Score 0.412860023041. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 84 eligible of 91 units. Score 0.301823544647. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28274, 28275. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28274

Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28273](#phase-28273) · Follow [28276](#phase-28276)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0234985901825 | 2890 | Reference 0.15947662, candidate 0.13597803; minimum fitted bin 279. |
| Odd to even Log | pass | 0.0503544971257 | 2890 | Reference 0.4796348, candidate 0.4292803; minimum fitted bin 279. |
| Even to odd Brier | pass | 0.0222190987252 | 2822 | Reference 0.16094399, candidate 0.13872489; minimum fitted bin 311. |
| Even to odd Log | pass | 0.0464627723904 | 2822 | Reference 0.48607402, candidate 0.43961124; minimum fitted bin 311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15947662, candidate 0.13597803; minimum fitted bin 279. Score 0.0234985901825. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.48607402, candidate 0.43961124; minimum fitted bin 311. Score 0.0464627723904. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28276. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28275

Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28273](#phase-28273) · Follow [28277](#phase-28277)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0292695054259 | 2890 | Reference 0.16524754, candidate 0.13597803; minimum fitted bin 279. |
| Odd to even Log | pass | 0.0668747165404 | 2890 | Reference 0.49615502, candidate 0.4292803; minimum fitted bin 279. |
| Even to odd Brier | pass | 0.026426419984 | 2822 | Reference 0.16515131, candidate 0.13872489; minimum fitted bin 311. |
| Even to odd Log | pass | 0.0602704196435 | 2822 | Reference 0.49988166, candidate 0.43961124; minimum fitted bin 311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.16524754, candidate 0.13597803; minimum fitted bin 279. Score 0.0292695054259. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.49988166, candidate 0.43961124; minimum fitted bin 311. Score 0.0602704196435. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28277. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28276

Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28274](#phase-28274)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0313398900169 | 591 | 2079/2240 versus 530/591. |
| 11 versus 01 | pass | 0.0986319124424 | 651 | 2079/2240 versus 540/651. |
| 11 versus 00 | pass | 0.605703475336 | 2230 | 2079/2240 versus 719/2230. |
| Worst across both unit halves | pass | 0.0183071408878 | 279 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 2079/2240 versus 530/591. Score 0.0313398900169. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0183071408878. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28277

Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28275](#phase-28275)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00117479022631 | 2890 | Reference 0.19181781, candidate 0.19064302; minimum fitted bin 1170. |
| Odd to even Log | pass | 0.00403881427748 | 2890 | Reference 0.5624399, candidate 0.55840108; minimum fitted bin 1170. |
| Even to odd Brier | pass | 0.00177698266229 | 2822 | Reference 0.1848773, candidate 0.18310031; minimum fitted bin 1070. |
| Even to odd Log | pass | 0.00595169166656 | 2822 | Reference 0.54829999, candidate 0.5423483; minimum fitted bin 1070. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.19181781, candidate 0.19064302; minimum fitted bin 1170. Score 0.00117479022631. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.54829999, candidate 0.5423483; minimum fitted bin 1070. Score 0.00595169166656. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28278

Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28279](#phase-28279) / [28280](#phase-28280)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.134245391705 | 2240 | 218/2240 versus 804/3472. |
| Odd units | fail | -0.117097121334 | 1170 | 130/1170 versus 377/1652. |
| Even units | fail | -0.152372393961 | 1070 | 88/1070 versus 427/1820. |
| Equal-unit matched difference | fail | -0.0753209146044 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 218/2240 versus 804/3472. Score -0.134245391705. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 84 eligible of 91 units. Score -0.0753209146044. |
| Can | Can all four conditions be affirmed? | No. Follow 28279, 28280. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28279

Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28278](#phase-28278) · Follow [28281](#phase-28281)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00520940513848 | 2890 | Reference 0.13813322, candidate 0.13292382; minimum fitted bin 279. |
| Odd to even Log | pass | 0.0160685544629 | 2890 | Reference 0.43921699, candidate 0.42314843; minimum fitted bin 279. |
| Even to odd Brier | pass | 0.00464020008368 | 2822 | Reference 0.1419385, candidate 0.1372983; minimum fitted bin 311. |
| Even to odd Log | pass | 0.0141357779104 | 2822 | Reference 0.45281387, candidate 0.43867809; minimum fitted bin 311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13813322, candidate 0.13292382; minimum fitted bin 279. Score 0.00520940513848. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45281387, candidate 0.43867809; minimum fitted bin 311. Score 0.0141357779104. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28281. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28280

Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28278](#phase-28278) · Follow [28282](#phase-28282)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00497799401544 | 2890 | Reference 0.13790181, candidate 0.13292382; minimum fitted bin 279. |
| Odd to even Log | pass | 0.0153080722119 | 2890 | Reference 0.43845651, candidate 0.42314843; minimum fitted bin 279. |
| Even to odd Brier | pass | 0.00420201348651 | 2822 | Reference 0.14150032, candidate 0.1372983; minimum fitted bin 311. |
| Even to odd Log | pass | 0.0130203162215 | 2822 | Reference 0.45169841, candidate 0.43867809; minimum fitted bin 311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13790181, candidate 0.13292382; minimum fitted bin 279. Score 0.00497799401544. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.45169841, candidate 0.43867809; minimum fitted bin 311. Score 0.0130203162215. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28282. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28281

Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28279](#phase-28279)

**Conclusion** · Passed: 11 versus 10, 11 versus 01. Failed: 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0177952018371 | 591 | 218/2240 versus 47/591. |
| 11 versus 01 | pass | 0.0174443164363 | 651 | 218/2240 versus 52/651. |
| 11 versus 00 | fail | -0.218822069186 | 2230 | 218/2240 versus 705/2230. |
| Worst across both unit halves | fail | -0.236052748694 | 279 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 01. Failed: 11 versus 00, Worst across both unit halves. Pass. 218/2240 versus 47/591. Score 0.0177952018371. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.236052748694. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28282

Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28280](#phase-28280)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.73010688503e-05 | 2890 | Reference 0.14310582, candidate 0.14304852; minimum fitted bin 1170. |
| Odd to even Log | pass | 0.00025148606474 | 2890 | Reference 0.45697755, candidate 0.45672606; minimum fitted bin 1170. |
| Even to odd Brier | pass | 3.76005936008e-05 | 2822 | Reference 0.14448459, candidate 0.14444699; minimum fitted bin 1070. |
| Even to odd Log | pass | 0.000193824182928 | 2822 | Reference 0.46058002, candidate 0.46038619; minimum fitted bin 1070. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14310582, candidate 0.14304852; minimum fitted bin 1170. Score 5.73010688503e-05. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46058002, candidate 0.46038619; minimum fitted bin 1070. Score 0.000193824182928. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28283

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28284](#phase-28284) / [28285](#phase-28285)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.0191964285714 | 2240 | 583/2240 versus 837/3472. |
| Odd units | pass | 0.0234680573664 | 1170 | 315/1170 versus 406/1652. |
| Even units | pass | 0.0136541029064 | 1070 | 268/1070 versus 431/1820. |
| Equal-unit matched difference | pass | 0.0119356084967 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 583/2240 versus 837/3472. Score 0.0191964285714. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 84 eligible of 91 units. Score 0.0119356084967. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28284, 28285. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28284

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28283](#phase-28283) · Follow [28286](#phase-28286)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00413254214917 | 2890 | Reference 0.18334841, candidate 0.17921587; minimum fitted bin 279. |
| Odd to even Log | pass | 0.0109165981115 | 2890 | Reference 0.55317258, candidate 0.54225598; minimum fitted bin 279. |
| Even to odd Brier | pass | 0.00315133856733 | 2822 | Reference 0.19047464, candidate 0.1873233; minimum fitted bin 311. |
| Even to odd Log | pass | 0.0081523620693 | 2822 | Reference 0.56902647, candidate 0.56087411; minimum fitted bin 311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18334841, candidate 0.17921587; minimum fitted bin 279. Score 0.00413254214917. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56902647, candidate 0.56087411; minimum fitted bin 311. Score 0.0081523620693. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28286. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28285

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28283](#phase-28283) · Follow [28287](#phase-28287)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00250803524566 | 2890 | Reference 0.18172391, candidate 0.17921587; minimum fitted bin 279. |
| Odd to even Log | pass | 0.00648504005944 | 2890 | Reference 0.54874102, candidate 0.54225598; minimum fitted bin 279. |
| Even to odd Brier | pass | 0.00125820061592 | 2822 | Reference 0.1885815, candidate 0.1873233; minimum fitted bin 311. |
| Even to odd Log | pass | 0.00308815851791 | 2822 | Reference 0.56396227, candidate 0.56087411; minimum fitted bin 311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18172391, candidate 0.17921587; minimum fitted bin 279. Score 0.00250803524566. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.56396227, candidate 0.56087411; minimum fitted bin 311. Score 0.00308815851791. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28287. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28286

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28284](#phase-28284)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.118135877447 | 591 | 583/2240 versus 84/591. |
| 11 versus 01 | fail | -0.131437211982 | 651 | 583/2240 versus 255/651. |
| 11 versus 00 | pass | 0.0369494714926 | 2230 | 583/2240 versus 498/2230. |
| Worst across both unit halves | fail | -0.154677404814 | 279 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 583/2240 versus 84/591. Score 0.118135877447. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.154677404814. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28287

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28285](#phase-28285)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 5.33503398986e-07 | 2890 | Reference 0.18350059, candidate 0.18350005; minimum fitted bin 1170. |
| Odd to even Log | pass | 1.39928913534e-06 | 2890 | Reference 0.55357554, candidate 0.55357414; minimum fitted bin 1170. |
| Even to odd Brier | fail | -2.81016653086e-07 | 2822 | Reference 0.19032316, candidate 0.19032345; minimum fitted bin 1070. |
| Even to odd Log | fail | -7.58578674764e-07 | 2822 | Reference 0.56857658, candidate 0.56857734; minimum fitted bin 1070. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later full shell ≥6]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.18350059, candidate 0.18350005; minimum fitted bin 1170. Score 5.33503398986e-07. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.56857658, candidate 0.56857734; minimum fitted bin 1070. Score -7.58578674764e-07. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28288

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28289](#phase-28289) / [28290](#phase-28290)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.342345821193 | 1399 | 1309/1399 versus 2559/4313. |
| Odd units | pass | 0.308112785558 | 712 | 654/712 versus 1288/2110. |
| Even units | pass | 0.376480133945 | 687 | 655/687 versus 1271/2203. |
| Equal-unit matched difference | pass | 0.249704066202 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1309/1399 versus 2559/4313. Score 0.342345821193. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 84 eligible of 91 units. Score 0.249704066202. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28289, 28290. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28289

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28288](#phase-28288) · Follow [28291](#phase-28291)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00737508159569 | 2890 | Reference 0.15947662, candidate 0.15210154; minimum fitted bin 287. |
| Odd to even Log | pass | 0.0153497479832 | 2890 | Reference 0.4796348, candidate 0.46428505; minimum fitted bin 287. |
| Even to odd Brier | pass | 0.0056175892322 | 2822 | Reference 0.16094399, candidate 0.1553264; minimum fitted bin 304. |
| Even to odd Log | pass | 0.00978177943974 | 2822 | Reference 0.48607402, candidate 0.47629224; minimum fitted bin 304. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15947662, candidate 0.15210154; minimum fitted bin 287. Score 0.00737508159569. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.48607402, candidate 0.47629224; minimum fitted bin 304. Score 0.00978177943974. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28291. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28290

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28288](#phase-28288) · Follow [28292](#phase-28292)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0509916148729 | 2890 | Reference 0.20309316, candidate 0.15210154; minimum fitted bin 287. |
| Odd to even Log | pass | 0.124912829212 | 2890 | Reference 0.58919788, candidate 0.46428505; minimum fitted bin 287. |
| Even to odd Brier | pass | 0.0469137311594 | 2822 | Reference 0.20224013, candidate 0.1553264; minimum fitted bin 304. |
| Even to odd Log | pass | 0.113129107793 | 2822 | Reference 0.58942134, candidate 0.47629224; minimum fitted bin 304. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20309316, candidate 0.15210154; minimum fitted bin 287. Score 0.0509916148729. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.58942134, candidate 0.47629224; minimum fitted bin 304. Score 0.113129107793. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28292. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28291

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28289](#phase-28289)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0278471054744 | 1399 | 1309/1399 versus 1300/1432. |
| 11 versus 01 | pass | 0.27407780999 | 591 | 1309/1399 versus 391/591. |
| 11 versus 00 | pass | 0.556629033215 | 1399 | 1309/1399 versus 868/2290. |
| Worst across both unit halves | pass | 0.00809156464867 | 287 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1309/1399 versus 1300/1432. Score 0.0278471054744. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.00809156464867. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28292

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28290](#phase-28290)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00092327081714 | 2890 | Reference 0.20597628, candidate 0.20505301; minimum fitted bin 712. |
| Odd to even Log | pass | 0.00305989922989 | 2890 | Reference 0.59553583, candidate 0.59247593; minimum fitted bin 712. |
| Even to odd Brier | pass | 0.00125283356211 | 2822 | Reference 0.19977527, candidate 0.19852244; minimum fitted bin 687. |
| Even to odd Log | pass | 0.00429943586706 | 2822 | Reference 0.58312094, candidate 0.5788215; minimum fitted bin 687. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20597628, candidate 0.20505301; minimum fitted bin 712. Score 0.00092327081714. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58312094, candidate 0.5788215; minimum fitted bin 687. Score 0.00429943586706. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28293

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28294](#phase-28294) / [28295](#phase-28295)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0779202527326 | 1399 | 168/1399 versus 854/4313. |
| Odd units | fail | -0.0430494169019 | 712 | 105/712 versus 402/2110. |
| Even units | fail | -0.11347170492 | 687 | 63/687 versus 452/2203. |
| Equal-unit matched difference | fail | -0.0362092467493 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 168/1399 versus 854/4313. Score -0.0779202527326. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 84 eligible of 91 units. Score -0.0362092467493. |
| Can | Can all four conditions be affirmed? | No. Follow 28294, 28295. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28294

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28293](#phase-28293) · Follow [28296](#phase-28296)

**Conclusion** · Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.00026885967416 | 2890 | Reference 0.13813322, candidate 0.13840208; minimum fitted bin 287. |
| Odd to even Log | fail | -0.00101379029429 | 2890 | Reference 0.43921699, candidate 0.44023078; minimum fitted bin 287. |
| Even to odd Brier | pass | 0.00339010550553 | 2822 | Reference 0.1419385, candidate 0.1385484; minimum fitted bin 304. |
| Even to odd Log | pass | 0.00981327697362 | 2822 | Reference 0.45281387, candidate 0.44300059; minimum fitted bin 304. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Even to odd Brier, Even to odd Log. Failed: Odd to even Brier, Odd to even Log. Fail. Reference 0.13813322, candidate 0.13840208; minimum fitted bin 287. Score -0.00026885967416. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45281387, candidate 0.44300059; minimum fitted bin 304. Score 0.00981327697362. |
| Can | Can all four conditions be affirmed? | No. Follow 28296. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 28295

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28293](#phase-28293) · Follow [28297](#phase-28297)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00961763881361 | 2890 | Reference 0.14801972, candidate 0.13840208; minimum fitted bin 287. |
| Odd to even Log | pass | 0.0335108220026 | 2890 | Reference 0.4737416, candidate 0.44023078; minimum fitted bin 287. |
| Even to odd Brier | pass | 0.0090884742782 | 2822 | Reference 0.14763687, candidate 0.1385484; minimum fitted bin 304. |
| Even to odd Log | pass | 0.0287499257554 | 2822 | Reference 0.47175052, candidate 0.44300059; minimum fitted bin 304. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14801972, candidate 0.13840208; minimum fitted bin 287. Score 0.00961763881361. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.47175052, candidate 0.44300059; minimum fitted bin 304. Score 0.0287499257554. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28297. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28296

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28294](#phase-28294)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0523483453864 | 1399 | 168/1399 versus 97/1432. |
| 11 versus 01 | fail | -0.274161263363 | 591 | 168/1399 versus 233/591. |
| 11 versus 00 | fail | -0.108735185145 | 1399 | 168/1399 versus 524/2290. |
| Worst across both unit halves | fail | -0.284583839017 | 287 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 168/1399 versus 97/1432. Score 0.0523483453864. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.284583839017. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28297

Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28295](#phase-28295)

**Conclusion** · Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 9.70988680901e-06 | 2890 | Reference 0.14565357, candidate 0.14564386; minimum fitted bin 712. |
| Odd to even Log | pass | 3.57794659743e-05 | 2890 | Reference 0.46590378, candidate 0.465868; minimum fitted bin 712. |
| Even to odd Brier | fail | -2.0162529869e-05 | 2822 | Reference 0.14707115, candidate 0.14709132; minimum fitted bin 687. |
| Even to odd Log | fail | -8.73613157914e-05 | 2822 | Reference 0.46980978, candidate 0.46989714; minimum fitted bin 687. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: Odd to even Brier, Odd to even Log. Failed: Even to odd Brier, Even to odd Log. Pass. Reference 0.14565357, candidate 0.14564386; minimum fitted bin 712. Score 9.70988680901e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.46980978, candidate 0.46989714; minimum fitted bin 687. Score -8.73613157914e-05. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 28298

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28299](#phase-28299) / [28300](#phase-28300)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.292317704989 | 1399 | 39/1399 versus 1381/4313. |
| Odd units | fail | -0.296623888386 | 712 | 24/712 versus 697/2110. |
| Even units | fail | -0.288651640181 | 687 | 15/687 versus 684/2203. |
| Equal-unit matched difference | fail | -0.312594266792 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 39/1399 versus 1381/4313. Score -0.292317704989. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 84 eligible of 91 units. Score -0.312594266792. |
| Can | Can all four conditions be affirmed? | No. Follow 28299, 28300. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28299

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28298](#phase-28298) · Follow [28301](#phase-28301)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0252113918054 | 2890 | Reference 0.18334841, candidate 0.15813702; minimum fitted bin 287. |
| Odd to even Log | pass | 0.0850633731693 | 2890 | Reference 0.55317258, candidate 0.4681092; minimum fitted bin 287. |
| Even to odd Brier | pass | 0.0298023747407 | 2822 | Reference 0.19047464, candidate 0.16067226; minimum fitted bin 304. |
| Even to odd Log | pass | 0.094317641167 | 2822 | Reference 0.56902647, candidate 0.47470883; minimum fitted bin 304. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18334841, candidate 0.15813702; minimum fitted bin 287. Score 0.0252113918054. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56902647, candidate 0.47470883; minimum fitted bin 304. Score 0.094317641167. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28301. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28300

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28298](#phase-28298) · Follow [28302](#phase-28302)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00182453538943 | 2890 | Reference 0.15996156, candidate 0.15813702; minimum fitted bin 287. |
| Odd to even Log | pass | 0.00373359888643 | 2890 | Reference 0.4718428, candidate 0.4681092; minimum fitted bin 287. |
| Even to odd Brier | pass | 0.00257228196064 | 2822 | Reference 0.16324454, candidate 0.16067226; minimum fitted bin 304. |
| Even to odd Log | pass | 0.00470308642185 | 2822 | Reference 0.47941192, candidate 0.47470883; minimum fitted bin 304. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15996156, candidate 0.15813702; minimum fitted bin 287. Score 0.00182453538943. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.47941192, candidate 0.47470883; minimum fitted bin 304. Score 0.00470308642185. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28302. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28301

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28299](#phase-28299)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | fail | -0.410670430994 | 1399 | 39/1399 versus 628/1432. |
| 11 versus 01 | fail | -0.00765593988454 | 591 | 39/1399 versus 21/591. |
| 11 versus 00 | fail | -0.291773599983 | 1399 | 39/1399 versus 732/2290. |
| Worst across both unit halves | fail | -0.420837589377 | 287 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 39/1399 versus 628/1432. Score -0.410670430994. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.420837589377. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28302

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28300](#phase-28300)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00115549053577 | 2890 | Reference 0.17210757, candidate 0.17095208; minimum fitted bin 712. |
| Odd to even Log | pass | 0.00501484234635 | 2890 | Reference 0.51922443, candidate 0.51420959; minimum fitted bin 712. |
| Even to odd Brier | pass | 0.00105820372323 | 2822 | Reference 0.1782533, candidate 0.1771951; minimum fitted bin 687. |
| Even to odd Log | pass | 0.00514765509752 | 2822 | Reference 0.53140535, candidate 0.5262577; minimum fitted bin 687. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [earlier cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.17210757, candidate 0.17095208; minimum fitted bin 712. Score 0.00115549053577. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.53140535, candidate 0.5262577; minimum fitted bin 687. Score 0.00514765509752. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28303

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28304](#phase-28304) / [28305](#phase-28305)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.33980142982 | 1252 | 1180/1252 versus 2688/4460. |
| Odd units | pass | 0.327857880804 | 667 | 626/667 versus 1316/2155. |
| Even units | pass | 0.351780781282 | 585 | 554/585 versus 1372/2305. |
| Equal-unit matched difference | pass | 0.248647981375 | 81 | 81 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1180/1252 versus 2688/4460. Score 0.33980142982. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 81 eligible of 91 units. Score 0.248647981375. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28304, 28305. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28304

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28303](#phase-28303) · Follow [28306](#phase-28306)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00837327661028 | 2890 | Reference 0.15947662, candidate 0.15110335; minimum fitted bin 347. |
| Odd to even Log | pass | 0.0175446401322 | 2890 | Reference 0.4796348, candidate 0.46209016; minimum fitted bin 347. |
| Even to odd Brier | pass | 0.0083095354633 | 2822 | Reference 0.16094399, candidate 0.15263445; minimum fitted bin 385. |
| Even to odd Log | pass | 0.017921563121 | 2822 | Reference 0.48607402, candidate 0.46815245; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15947662, candidate 0.15110335; minimum fitted bin 347. Score 0.00837327661028. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.48607402, candidate 0.46815245; minimum fitted bin 385. Score 0.017921563121. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28306. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28305

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28303](#phase-28303) · Follow [28307](#phase-28307)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0586301682657 | 2890 | Reference 0.20973351, candidate 0.15110335; minimum fitted bin 347. |
| Odd to even Log | pass | 0.144574444187 | 2890 | Reference 0.6066646, candidate 0.46209016; minimum fitted bin 347. |
| Even to odd Brier | pass | 0.0480648131829 | 2822 | Reference 0.20069926, candidate 0.15263445; minimum fitted bin 385. |
| Even to odd Log | pass | 0.117784493167 | 2822 | Reference 0.58593695, candidate 0.46815245; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20973351, candidate 0.15110335; minimum fitted bin 347. Score 0.0586301682657. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.58593695, candidate 0.46815245; minimum fitted bin 385. Score 0.117784493167. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28307. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28306

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28304](#phase-28304)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0374888462184 | 1252 | 1180/1252 versus 1429/1579. |
| 11 versus 01 | pass | 0.286754307862 | 732 | 1180/1252 versus 480/732. |
| 11 versus 00 | pass | 0.579997829438 | 1252 | 1180/1252 versus 779/2149. |
| Worst across both unit halves | pass | 0.0310737916761 | 347 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1180/1252 versus 1429/1579. Score 0.0374888462184. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0310737916761. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28307

Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28305](#phase-28305)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000918677613375 | 2890 | Reference 0.20829302, candidate 0.20737434; minimum fitted bin 667. |
| Odd to even Log | pass | 0.00319849426745 | 2890 | Reference 0.6009826, candidate 0.59778411; minimum fitted bin 667. |
| Even to odd Brier | pass | 0.00134094832616 | 2822 | Reference 0.19963363, candidate 0.19829268; minimum fitted bin 585. |
| Even to odd Log | pass | 0.004518535983 | 2822 | Reference 0.58271753, candidate 0.57819899; minimum fitted bin 585. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20829302, candidate 0.20737434; minimum fitted bin 667. Score 0.000918677613375. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58271753, candidate 0.57819899; minimum fitted bin 585. Score 0.004518535983. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28308

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28309](#phase-28309) / [28310](#phase-28310)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | fail | -0.0665009527357 | 1252 | 159/1252 versus 863/4460. |
| Odd units | fail | -0.0526810840519 | 667 | 93/667 versus 414/2155. |
| Even units | fail | -0.0819734134268 | 585 | 66/585 versus 449/2305. |
| Equal-unit matched difference | fail | -0.0268456523791 | 81 | 81 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 159/1252 versus 863/4460. Score -0.0665009527357. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Fail. 81 eligible of 91 units. Score -0.0268456523791. |
| Can | Can all four conditions be affirmed? | No. Follow 28309, 28310. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28309

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28308](#phase-28308) · Follow [28311](#phase-28311)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00121229830287 | 2890 | Reference 0.13813322, candidate 0.13692092; minimum fitted bin 347. |
| Odd to even Log | pass | 0.00456510422781 | 2890 | Reference 0.43921699, candidate 0.43465189; minimum fitted bin 347. |
| Even to odd Brier | pass | 0.00184353147114 | 2822 | Reference 0.1419385, candidate 0.14009497; minimum fitted bin 385. |
| Even to odd Log | pass | 0.00621062636371 | 2822 | Reference 0.45281387, candidate 0.44660324; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.13813322, candidate 0.13692092; minimum fitted bin 347. Score 0.00121229830287. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.45281387, candidate 0.44660324; minimum fitted bin 385. Score 0.00621062636371. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28311. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28310

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28308](#phase-28308) · Follow [28312](#phase-28312)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00927558221936 | 2890 | Reference 0.14619651, candidate 0.13692092; minimum fitted bin 347. |
| Odd to even Log | pass | 0.0331598172274 | 2890 | Reference 0.4678117, candidate 0.43465189; minimum fitted bin 347. |
| Even to odd Brier | pass | 0.00677342599069 | 2822 | Reference 0.1468684, candidate 0.14009497; minimum fitted bin 385. |
| Even to odd Log | pass | 0.0225568486812 | 2822 | Reference 0.46916009, candidate 0.44660324; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14619651, candidate 0.13692092; minimum fitted bin 347. Score 0.00927558221936. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.46916009, candidate 0.44660324; minimum fitted bin 385. Score 0.0225568486812. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28312. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28311

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28309](#phase-28309)

**Conclusion** · Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0598657094817 | 1252 | 159/1252 versus 106/1579. |
| 11 versus 01 | fail | -0.215899369752 | 732 | 159/1252 versus 251/732. |
| 11 versus 00 | fail | -0.10846154761 | 1252 | 159/1252 versus 506/2149. |
| Worst across both unit halves | fail | -0.224841824842 | 347 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10. Failed: 11 versus 01, 11 versus 00, Worst across both unit halves. Pass. 159/1252 versus 106/1579. Score 0.0598657094817. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.224841824842. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 28312

Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28310](#phase-28310)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 8.98011410061e-06 | 2890 | Reference 0.14586995, candidate 0.14586097; minimum fitted bin 667. |
| Odd to even Log | pass | 3.37134787931e-05 | 2890 | Reference 0.46663974, candidate 0.46660603; minimum fitted bin 667. |
| Even to odd Brier | pass | 3.48813002563e-06 | 2822 | Reference 0.14691416, candidate 0.14691068; minimum fitted bin 585. |
| Even to odd Log | pass | 1.44962393556e-05 | 2822 | Reference 0.46921428, candidate 0.46919978; minimum fitted bin 585. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one cone water retained, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.14586995, candidate 0.14586097; minimum fitted bin 667. Score 8.98011410061e-06. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.46921428, candidate 0.46919978; minimum fitted bin 585. Score 1.44962393556e-05. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28313

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28314](#phase-28314) / [28315](#phase-28315)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.356752962077 | 1252 | 660/1252 versus 760/4460. |
| Odd units | pass | 0.362396296052 | 667 | 355/667 versus 366/2155. |
| Even units | pass | 0.350434766487 | 585 | 305/585 versus 394/2305. |
| Equal-unit matched difference | pass | 0.364242785489 | 81 | 81 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 660/1252 versus 760/4460. Score 0.356752962077. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 81 eligible of 91 units. Score 0.364242785489. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28314, 28315. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28314

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28313](#phase-28313) · Follow [28316](#phase-28316)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0700924779638 | 2890 | Reference 0.18334841, candidate 0.11325593; minimum fitted bin 347. |
| Odd to even Log | pass | 0.200472472527 | 2890 | Reference 0.55317258, candidate 0.3527001; minimum fitted bin 347. |
| Even to odd Brier | pass | 0.0629163087139 | 2822 | Reference 0.19047464, candidate 0.12755833; minimum fitted bin 385. |
| Even to odd Log | pass | 0.18026092566 | 2822 | Reference 0.56902647, candidate 0.38876554; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.18334841, candidate 0.11325593; minimum fitted bin 347. Score 0.0700924779638. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.56902647, candidate 0.38876554; minimum fitted bin 385. Score 0.18026092566. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28316. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28315

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28313](#phase-28313) · Follow [28317](#phase-28317)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00448589910469 | 2890 | Reference 0.11774183, candidate 0.11325593; minimum fitted bin 347. |
| Odd to even Log | pass | 0.0237520928864 | 2890 | Reference 0.3764522, candidate 0.3527001; minimum fitted bin 347. |
| Even to odd Brier | pass | 0.00357300530565 | 2822 | Reference 0.13113133, candidate 0.12755833; minimum fitted bin 385. |
| Even to odd Log | pass | 0.0243463822019 | 2822 | Reference 0.41311193, candidate 0.38876554; minimum fitted bin 385. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.11774183, candidate 0.11325593; minimum fitted bin 347. Score 0.00448589910469. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.41311193, candidate 0.38876554; minimum fitted bin 385. Score 0.0243463822019. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28317. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28316

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28314](#phase-28314)

**Conclusion** · Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.52272336396 | 1252 | 660/1252 versus 7/1579. |
| 11 versus 01 | fail | -0.175029242829 | 732 | 660/1252 versus 514/732. |
| 11 versus 00 | pass | 0.41594203114 | 1252 | 660/1252 versus 239/2149. |
| Worst across both unit halves | fail | -0.205905205905 | 347 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | Passed: 11 versus 10, 11 versus 00. Failed: 11 versus 01, Worst across both unit halves. Pass. 660/1252 versus 7/1579. Score 0.52272336396. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Fail. Smallest of six subgroup contrasts. Score -0.205905205905. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 28317

Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28315](#phase-28315)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | fail | -0.000134496947834 | 2890 | Reference 0.16822856, candidate 0.16836306; minimum fitted bin 667. |
| Odd to even Log | fail | -0.000189020822649 | 2890 | Reference 0.51601337, candidate 0.51620239; minimum fitted bin 667. |
| Even to odd Brier | fail | -0.000317519989356 | 2822 | Reference 0.17289912, candidate 0.17321664; minimum fitted bin 585. |
| Even to odd Log | fail | -0.000616094490299 | 2822 | Reference 0.52554589, candidate 0.52616198; minimum fitted bin 585. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, net gain in cone occupancy, using [earlier full shell ≥6] and [later cone ≥2]. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Reference 0.16822856, candidate 0.16836306; minimum fitted bin 667. Score -0.000134496947834. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Fail. Reference 0.52554589, candidate 0.52616198; minimum fitted bin 585. Score -0.000616094490299. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 28318

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [28319](#phase-28319) / [28320](#phase-28320)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Pooled rate difference | pass | 0.342702409778 | 1325 | 1246/1325 versus 2622/4387. |
| Odd units | pass | 0.314688650105 | 669 | 621/669 versus 1321/2153. |
| Even units | pass | 0.370380428849 | 656 | 625/656 versus 1301/2234. |
| Equal-unit matched difference | pass | 0.251896271607 | 84 | 84 eligible of 91 units. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Is the outcome more frequent when both clues hold, including within observational units? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1246/1325 versus 2622/4387. Score 0.342702409778. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare event rates for both clues against the rest and repeat within units. |
| If | If the same unit supplies both kinds of case, does enrichment survive? | Pass. 84 eligible of 91 units. Score 0.251896271607. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28319, 28320. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28319

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue?

[Parent 28318](#phase-28318) · Follow [28321](#phase-28321)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.00173733501939 | 2890 | Reference 0.15947662, candidate 0.15773929; minimum fitted bin 502. |
| Odd to even Log | pass | 0.00446762875006 | 2890 | Reference 0.4796348, candidate 0.47516717; minimum fitted bin 502. |
| Even to odd Brier | pass | 0.000143485378785 | 2822 | Reference 0.16094399, candidate 0.1608005; minimum fitted bin 550. |
| Even to odd Log | pass | 0.000124288528184 | 2822 | Reference 0.48607402, candidate 0.48594973; minimum fitted bin 550. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the second clue improve outcome forecasts beyond the first clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.15947662, candidate 0.15773929; minimum fitted bin 502. Score 0.00173733501939. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit first-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the second clue help under log loss? | Pass. Reference 0.48607402, candidate 0.48594973; minimum fitted bin 550. Score 0.000124288528184. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28321. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28320

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue?

[Parent 28318](#phase-28318) · Follow [28322](#phase-28322)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.0607432971452 | 2890 | Reference 0.21848258, candidate 0.15773929; minimum fitted bin 502. |
| Odd to even Log | pass | 0.152630178777 | 2890 | Reference 0.62779735, candidate 0.47516717; minimum fitted bin 502. |
| Even to odd Brier | pass | 0.0529393002941 | 2822 | Reference 0.2137398, candidate 0.1608005; minimum fitted bin 550. |
| Even to odd Log | pass | 0.132346240359 | 2822 | Reference 0.61829597, candidate 0.48594973; minimum fitted bin 550. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the first clue improve outcome forecasts beyond the second clue? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.21848258, candidate 0.15773929; minimum fitted bin 502. Score 0.0607432971452. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Fit second-clue and two-clue outcome rates on one unit half and score the other. |
| If | If the transfer direction is reversed, does the first clue help under log loss? | Pass. Reference 0.61829597, candidate 0.48594973; minimum fitted bin 550. Score 0.132346240359. |
| Can | Can all four conditions be affirmed? | Yes. Follow 28322. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28321

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns?

[Parent 28319](#phase-28319)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| 11 versus 10 | pass | 0.0353308777469 | 1325 | 1246/1325 versus 1363/1506. |
| 11 versus 01 | pass | 0.440377358491 | 1052 | 1246/1325 versus 526/1052. |
| 11 versus 00 | pass | 0.539611912892 | 1325 | 1246/1325 versus 733/1829. |
| Worst across both unit halves | pass | 0.0256870185121 | 502 | Smallest of six subgroup contrasts. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does the both-clues group have a higher outcome rate than each of the three other patterns? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. 1246/1325 versus 1363/1506. Score 0.0353308777469. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Compare the both-clues group with each alternative pattern. |
| If | If each sample half must beat all three alternatives, does the result survive? | Pass. Smallest of six subgroup contrasts. Score 0.0256870185121. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 28322

Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling?

[Parent 28320](#phase-28320)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even Brier | pass | 0.000973089652089 | 2890 | Reference 0.20661443, candidate 0.20564134; minimum fitted bin 669. |
| Odd to even Log | pass | 0.003297003164 | 2890 | Reference 0.59687287, candidate 0.59357586; minimum fitted bin 669. |
| Even to odd Brier | pass | 0.00129045533198 | 2822 | Reference 0.20013108, candidate 0.19884062; minimum fitted bin 656. |
| Even to odd Log | pass | 0.0044185307104 | 2822 | Reference 0.58392449, candidate 0.57950596; minimum fitted bin 656. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Simulated Na ions identified by topology index. |
| What | What is being tested? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. Does spherical pooling of the gate-specific and overall event rates beat ordinary pooling? |
| Where | Where does the comparison apply? | Na, at least one water replaced, using [earlier full shell ≥6] and [earlier cone contains ≥1/3 of full shell]. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Reference 0.20661443, candidate 0.20564134; minimum fitted bin 669. Score 0.000973089652089. |
| When | When are the measurements or partitions defined? | 50 ps between molecular snapshots. Grouped splits keep the ion ID intact. |
| How | How was the proposition tested? | Pool the gate estimate with the overall probability in ordinary and spherical coordinates. |
| If | If the transfer is reversed, does angular pooling still improve log loss? | Pass. Reference 0.58392449, candidate 0.57950596; minimum fitted bin 656. Score 0.0044185307104. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
