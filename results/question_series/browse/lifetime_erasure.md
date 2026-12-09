# Identification of ion-pair lifetimes · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 21676

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0216776746295794 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2239893546. Evaluation N=500. |
| First clue erased | pass | 0.0296701697169773 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2159968595. Evaluation N=500. |
| Second clue erased | fail | -0.00684905867730368 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2525160879. Evaluation N=500. |
| Worse erasure for each case | fail | -0.015368677702909 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2610357069. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21681

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00854584932025274 | 50 | Frequency Brier 0.1878787336, rule Brier 0.1793328842. Evaluation N=500. |
| First clue erased | pass | 0.0114960795404033 | 50 | Frequency Brier 0.1878787336, rule Brier 0.176382654. Evaluation N=500. |
| Second clue erased | fail | -0.00301568311442868 | 50 | Frequency Brier 0.1878787336, rule Brier 0.1908944167. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00827740361177351 | 50 | Frequency Brier 0.1878787336, rule Brier 0.1961561372. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21686

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000466476628930068 | 120 | Frequency Brier 0.2456670292, rule Brier 0.2461335058. Evaluation N=500. |
| First clue erased | fail | -0.00525168079011468 | 120 | Frequency Brier 0.2456670292, rule Brier 0.25091871. Evaluation N=500. |
| Second clue erased | pass | 0.00564023122427465 | 120 | Frequency Brier 0.2456670292, rule Brier 0.240026798. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0248715856937404 | 120 | Frequency Brier 0.2456670292, rule Brier 0.2705386149. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21691

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00144417309373518 | 120 | Frequency Brier 0.1878787336, rule Brier 0.1864345605. Evaluation N=500. |
| First clue erased | fail | -0.00250584350816269 | 120 | Frequency Brier 0.1878787336, rule Brier 0.1903845771. Evaluation N=500. |
| Second clue erased | pass | 0.00210193392950819 | 120 | Frequency Brier 0.1878787336, rule Brier 0.1857767996. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00724203289368977 | 120 | Frequency Brier 0.1878787336, rule Brier 0.1951207664. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21696

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0170823512706746 | 120 | Frequency Brier 0.2456670292, rule Brier 0.2285846779. Evaluation N=500. |
| First clue erased | pass | 0.0180034028703384 | 120 | Frequency Brier 0.2456670292, rule Brier 0.2276636263. Evaluation N=500. |
| Second clue erased | pass | 0.00674569263015593 | 120 | Frequency Brier 0.2456670292, rule Brier 0.2389213366. Evaluation N=500. |
| Worse erasure for each case | fail | -0.028342858657851 | 120 | Frequency Brier 0.2456670292, rule Brier 0.2740098879. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21701

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00900377557682694 | 120 | Frequency Brier 0.1878787336, rule Brier 0.178874958. Evaluation N=500. |
| First clue erased | pass | 0.00597344700380348 | 120 | Frequency Brier 0.1878787336, rule Brier 0.1819052865. Evaluation N=500. |
| Second clue erased | pass | 0.00419950680451037 | 120 | Frequency Brier 0.1878787336, rule Brier 0.1836792267. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0115510964252544 | 120 | Frequency Brier 0.1878787336, rule Brier 0.19942983. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21706

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00405229000447191 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2416147392. Evaluation N=500. |
| First clue erased | pass | 0.00226274109150318 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2434042881. Evaluation N=500. |
| Second clue erased | pass | 0.00437899478793741 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2412880344. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0213999360689655 | 50 | Frequency Brier 0.2456670292, rule Brier 0.2670669653. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21711

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00582481684050812 | 50 | Frequency Brier 0.1878787336, rule Brier 0.1820539167. Evaluation N=500. |
| First clue erased | pass | 0.00250794121025455 | 50 | Frequency Brier 0.1878787336, rule Brier 0.1853707923. Evaluation N=500. |
| Second clue erased | pass | 0.00267271344524964 | 50 | Frequency Brier 0.1878787336, rule Brier 0.1852060201. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00907487763248727 | 50 | Frequency Brier 0.1878787336, rule Brier 0.1969536112. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21716

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [strong spectral masking] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0337691563402847 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2118978729. Evaluation N=500. |
| First clue erased | pass | 0.000319904006530175 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2453471252. Evaluation N=500. |
| Second clue erased | pass | 0.0352673695087575 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2103996597. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0173063018972701 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2629733311. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21721

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [strong spectral masking] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0315441742896771 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1563345593. Evaluation N=500. |
| First clue erased | pass | 0.00392939604617204 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1839493375. Evaluation N=500. |
| Second clue erased | pass | 0.0261791662346737 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1616995673. Evaluation N=500. |
| Worse erasure for each case | fail | -0.026111160755281 | 48 | Frequency Brier 0.1878787336, rule Brier 0.2139898943. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21726

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [strong spectral masking] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0241599716375014 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2215070576. Evaluation N=500. |
| First clue erased | fail | -0.013531836314761 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2591988655. Evaluation N=500. |
| Second clue erased | pass | 0.0323305633209623 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2133364659. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0213232729781208 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2669903022. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21731

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [strong spectral masking] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00753243780888491 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1803462957. Evaluation N=500. |
| First clue erased | fail | -0.00961627330462436 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1974950069. Evaluation N=500. |
| Second clue erased | pass | 0.0213719138937385 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1665068197. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0222352655833594 | 48 | Frequency Brier 0.1878787336, rule Brier 0.2101139991. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21736

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [true rotation time above the calibration median] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00231513533015673 | 140 | Frequency Brier 0.2456670292, rule Brier 0.2433518939. Evaluation N=500. |
| First clue erased | pass | 0.00472822051032304 | 140 | Frequency Brier 0.2456670292, rule Brier 0.2409388087. Evaluation N=500. |
| Second clue erased | fail | -0.00114322929747379 | 140 | Frequency Brier 0.2456670292, rule Brier 0.2468102585. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00465323984288873 | 140 | Frequency Brier 0.2456670292, rule Brier 0.2503202691. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21741

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [true rotation time above the calibration median] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.80385699914409e-05 | 140 | Frequency Brier 0.1878787336, rule Brier 0.187860695. Evaluation N=500. |
| First clue erased | pass | 6.23802774423476e-05 | 140 | Frequency Brier 0.1878787336, rule Brier 0.1878163533. Evaluation N=500. |
| Second clue erased | fail | -9.03940651930668e-06 | 140 | Frequency Brier 0.1878787336, rule Brier 0.187887773. Evaluation N=500. |
| Worse erasure for each case | fail | -3.79867184908955e-05 | 140 | Frequency Brier 0.1878787336, rule Brier 0.1879167203. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21746

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [true rotation time above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000347266715049199 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2453197625. Evaluation N=500. |
| First clue erased | pass | 0.00095077535298238 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2447162539. Evaluation N=500. |
| Second clue erased | fail | -0.000302598961964412 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2459696282. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0039472007159751 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2496142299. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21751

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [true rotation time above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000725880358583314 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1886046139. Evaluation N=500. |
| First clue erased | pass | 0.00191767207277754 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1859610615. Evaluation N=500. |
| Second clue erased | fail | -0.00180583414018406 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1896845677. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00749147677941134 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1953702103. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21756

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [true association rate above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00903975096281609 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2366272783. Evaluation N=500. |
| First clue erased | pass | 0.00244158707992159 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2432254421. Evaluation N=500. |
| Second clue erased | pass | 0.00594740538900043 | 48 | Frequency Brier 0.2456670292, rule Brier 0.2397196238. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0120257697939714 | 48 | Frequency Brier 0.2456670292, rule Brier 0.257692799. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21761

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [true association rate above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00250133611773698 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1853773974. Evaluation N=500. |
| First clue erased | pass | 0.00211482739384394 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1857639062. Evaluation N=500. |
| Second clue erased | pass | 0.00253609865742008 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1853426349. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00562030759999779 | 48 | Frequency Brier 0.1878787336, rule Brier 0.1934990412. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21766

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00354089910721314 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2492079283. Evaluation N=500. |
| First clue erased | fail | -0.00840513510928387 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2540721643. Evaluation N=500. |
| Second clue erased | pass | 0.00428977382472995 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2413772554. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0177693096528467 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2634363389. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21771

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000545227220757782 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1884239608. Evaluation N=500. |
| First clue erased | pass | 0.00380780720215917 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1840709263. Evaluation N=500. |
| Second clue erased | fail | -0.00373760463190204 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1916163382. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0083002368129125 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1961789704. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21776

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00464649348869739 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2503135227. Evaluation N=500. |
| First clue erased | fail | -0.00592899905152522 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2515960283. Evaluation N=500. |
| Second clue erased | pass | 0.00610327959099358 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2395637496. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0279626186164817 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2736296478. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21781

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00622406313835291 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1941027967. Evaluation N=500. |
| First clue erased | fail | -0.00497423770959102 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1928529713. Evaluation N=500. |
| Second clue erased | pass | 0.00353527999044201 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1843434536. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0138228349514391 | 130 | Frequency Brier 0.1878787336, rule Brier 0.2017015685. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21786

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.018377594177332 | 130 | Frequency Brier 0.2456670292, rule Brier 0.227289435. Evaluation N=500. |
| First clue erased | pass | 0.0179307268891253 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2277363023. Evaluation N=500. |
| Second clue erased | pass | 0.00669609487416586 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2389709343. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0299744506182582 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2756414798. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21791

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00729631613039619 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1805824174. Evaluation N=500. |
| First clue erased | pass | 0.00569365861456747 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1821850749. Evaluation N=500. |
| Second clue erased | pass | 0.00421670053898698 | 130 | Frequency Brier 0.1878787336, rule Brier 0.183662033. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0113439126577906 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1992226462. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21796

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00612859538237021 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2395384338. Evaluation N=500. |
| First clue erased | pass | 0.00245363908522842 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2432133901. Evaluation N=500. |
| Second clue erased | pass | 0.00671520035793505 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2389518289. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0368363069521186 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2825033362. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21801

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00347833534160991 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1844003982. Evaluation N=500. |
| First clue erased | pass | 0.00237982117162511 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1854989124. Evaluation N=500. |
| Second clue erased | pass | 0.00487527618028533 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1830034574. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0247144349768106 | 100 | Frequency Brier 0.1878787336, rule Brier 0.2125931685. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21806

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [strong spectral masking] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0109630775180676 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2347039517. Evaluation N=500. |
| First clue erased | fail | -0.000759002484430671 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2464260317. Evaluation N=500. |
| Second clue erased | pass | 0.0154806130618017 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2301864162. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0236320080338676 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2692990372. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21811

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [strong spectral masking] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00653164885462673 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1813470847. Evaluation N=500. |
| First clue erased | pass | 0.00353019510242225 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1843485384. Evaluation N=500. |
| Second clue erased | pass | 0.00696361579207896 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1809151178. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0093328560058617 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1972115896. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21816

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [strong spectral masking] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00061617901077976 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2450508502. Evaluation N=500. |
| First clue erased | pass | 0.00152228555213024 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2441447437. Evaluation N=500. |
| Second clue erased | fail | -0.00133506150231241 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2470020907. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0023733076221247 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2480403368. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21821

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [strong spectral masking] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00145553787971123 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1893342714. Evaluation N=500. |
| First clue erased | fail | -0.00444552310612437 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1923242567. Evaluation N=500. |
| Second clue erased | pass | 0.00382629402926149 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1840524395. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00834668057020999 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1962254141. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21826

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00621664453869084 | 160 | Frequency Brier 0.2456670292, rule Brier 0.2394503847. Evaluation N=500. |
| First clue erased | pass | 0.0156538848154879 | 160 | Frequency Brier 0.2456670292, rule Brier 0.2300131444. Evaluation N=500. |
| Second clue erased | fail | -0.00818718295264859 | 160 | Frequency Brier 0.2456670292, rule Brier 0.2538542122. Evaluation N=500. |
| Worse erasure for each case | fail | -0.022417663686023 | 160 | Frequency Brier 0.2456670292, rule Brier 0.2680846929. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21831

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00112921265151045 | 160 | Frequency Brier 0.1878787336, rule Brier 0.1867495209. Evaluation N=500. |
| First clue erased | pass | 0.003620852259857 | 160 | Frequency Brier 0.1878787336, rule Brier 0.1842578813. Evaluation N=500. |
| Second clue erased | fail | -0.00347533346185463 | 160 | Frequency Brier 0.1878787336, rule Brier 0.191354067. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00634090021919226 | 160 | Frequency Brier 0.1878787336, rule Brier 0.1942196338. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21836

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000372687718522474 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2460397169. Evaluation N=500. |
| First clue erased | pass | 0.000867375189935293 | 100 | Frequency Brier 0.2456670292, rule Brier 0.244799654. Evaluation N=500. |
| Second clue erased | fail | -0.00128493110015779 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2469519603. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00912987448096464 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2547969037. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21841

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000939402545089035 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1888181361. Evaluation N=500. |
| First clue erased | pass | 0.000536922357505132 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1873418112. Evaluation N=500. |
| Second clue erased | fail | -0.00141629952213271 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1892950331. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00431366134496552 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1921923949. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21846

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0150690780690282 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2305979511. Evaluation N=500. |
| First clue erased | pass | 0.00233117604124283 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2433358532. Evaluation N=500. |
| Second clue erased | pass | 0.0161382282828469 | 208 | Frequency Brier 0.2456670292, rule Brier 0.2295288009. Evaluation N=500. |
| Worse erasure for each case | fail | -0.024965343191592 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2706323724. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21851

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00888317808781838 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1789955555. Evaluation N=500. |
| First clue erased | pass | 0.00201857706010816 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1858601565. Evaluation N=500. |
| Second clue erased | pass | 0.0066184784648172 | 208 | Frequency Brier 0.1878787336, rule Brier 0.1812602551. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0145277001461199 | 100 | Frequency Brier 0.1878787336, rule Brier 0.2024064337. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21856

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00391070788679018 | 250 | Frequency Brier 0.2456670292, rule Brier 0.2417563213. Evaluation N=500. |
| First clue erased | pass | 8.86505889857725e-06 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2456581642. Evaluation N=500. |
| Second clue erased | pass | 0.00629002250084396 | 250 | Frequency Brier 0.2456670292, rule Brier 0.2393770067. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0262249728166907 | 100 | Frequency Brier 0.2456670292, rule Brier 0.271892002. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21861

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000678117687622104 | 250 | Frequency Brier 0.1878787336, rule Brier 0.1872006159. Evaluation N=500. |
| First clue erased | pass | 2.06043148184842e-05 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1878581292. Evaluation N=500. |
| Second clue erased | pass | 0.000509739407912269 | 250 | Frequency Brier 0.1878787336, rule Brier 0.1873689941. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00104462163397595 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1889233552. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21866

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000528586727580993 | 250 | Frequency Brier 0.2456670292, rule Brier 0.2461956159. Evaluation N=500. |
| First clue erased | pass | 8.865058898605e-06 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2456581642. Evaluation N=500. |
| Second clue erased | pass | 7.40449766776508e-05 | 250 | Frequency Brier 0.2456670292, rule Brier 0.2455929842. Evaluation N=500. |
| Worse erasure for each case | fail | -0.000152513014465339 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2458195422. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21871

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00317667826799761 | 250 | Frequency Brier 0.1878787336, rule Brier 0.1910554118. Evaluation N=500. |
| First clue erased | pass | 2.0604314818512e-05 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1878581292. Evaluation N=500. |
| Second clue erased | pass | 0.000142545236391206 | 250 | Frequency Brier 0.1878787336, rule Brier 0.1877361883. Evaluation N=500. |
| Worse erasure for each case | fail | -0.000238763187284607 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1881174967. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21876

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -9.8561807341635e-05 | 250 | Frequency Brier 0.2456670292, rule Brier 0.245765591. Evaluation N=500. |
| First clue erased | pass | 8.86505889854949e-06 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2456581642. Evaluation N=500. |
| Second clue erased | pass | 4.80111041994413e-05 | 250 | Frequency Brier 0.2456670292, rule Brier 0.2456190181. Evaluation N=500. |
| Worse erasure for each case | fail | -8.79458615629936e-05 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2457549751. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21881

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 7.2413016267675e-05 | 250 | Frequency Brier 0.1878787336, rule Brier 0.1878063205. Evaluation N=500. |
| First clue erased | pass | 2.0604314818512e-05 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1878581292. Evaluation N=500. |
| Second clue erased | pass | 9.44258722687663e-06 | 250 | Frequency Brier 0.1878787336, rule Brier 0.187869291. Evaluation N=500. |
| Worse erasure for each case | fail | -1.4103515215913e-05 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1878928371. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21886

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00143817570476137 | 250 | Frequency Brier 0.2456670292, rule Brier 0.2442288535. Evaluation N=500. |
| First clue erased | pass | 8.86505889857725e-06 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2456581642. Evaluation N=500. |
| Second clue erased | pass | 0.00349520972009443 | 250 | Frequency Brier 0.2456670292, rule Brier 0.2421718195. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0104171094494426 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2560841387. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21891

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000666686363107238 | 250 | Frequency Brier 0.1878787336, rule Brier 0.1885454199. Evaluation N=500. |
| First clue erased | pass | 2.0604314818512e-05 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1878581292. Evaluation N=500. |
| Second clue erased | pass | 0.00331102827634294 | 250 | Frequency Brier 0.1878787336, rule Brier 0.1845677053. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00919413037193245 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1970728639. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21896

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.60387207887025e-05 | 244 | Frequency Brier 0.2456670292, rule Brier 0.2456509905. Evaluation N=500. |
| First clue erased | pass | 1.11045892231543e-06 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2456659188. Evaluation N=500. |
| Second clue erased | pass | 4.92741293883769e-06 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2456621018. Evaluation N=500. |
| Worse erasure for each case | fail | -6.92097120653934e-05 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2457362389. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21901

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000211028200048036 | 244 | Frequency Brier 0.1878787336, rule Brier 0.1880897618. Evaluation N=500. |
| First clue erased | fail | -0.005386667360678 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1932654009. Evaluation N=500. |
| Second clue erased | fail | -0.000594557615744562 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1884732912. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0153664119344203 | 100 | Frequency Brier 0.1878787336, rule Brier 0.2032451455. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21906

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [strong spectral masking] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.017113217323357 | 244 | Frequency Brier 0.2456670292, rule Brier 0.2285538119. Evaluation N=500. |
| First clue erased | pass | 0.0115685818841762 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2340984473. Evaluation N=500. |
| Second clue erased | fail | -0.00121249078018146 | 100 | Frequency Brier 0.2456670292, rule Brier 0.24687952. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0166912681206556 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2623582973. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21911

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [strong spectral masking] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0048440501791864 | 244 | Frequency Brier 0.1878787336, rule Brier 0.1830346834. Evaluation N=500. |
| First clue erased | pass | 0.00432759197308216 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1835511416. Evaluation N=500. |
| Second clue erased | fail | -0.000506990117282002 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1883857237. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00853329670244998 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1964120303. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21916

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00303646752268369 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2487034967. Evaluation N=500. |
| First clue erased | pass | 0.000730241061668718 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2449367882. Evaluation N=500. |
| Second clue erased | fail | -0.000120747203411875 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2457877764. Evaluation N=500. |
| Worse erasure for each case | fail | -0.000629678457424621 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2462967077. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21921

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00108813524396686 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1867905983. Evaluation N=500. |
| First clue erased | pass | 0.000208496363462152 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1876702372. Evaluation N=500. |
| Second clue erased | fail | -0.000112714686662435 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1879914482. Evaluation N=500. |
| Worse erasure for each case | fail | -0.000242902054747085 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1881216356. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21926

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000367857489847689 | 244 | Frequency Brier 0.2456670292, rule Brier 0.2460348867. Evaluation N=500. |
| First clue erased | pass | 4.78242776969229e-05 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2456192049. Evaluation N=500. |
| Second clue erased | fail | -0.000428745248080592 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2460957745. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00377423745786917 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2494412667. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21931

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000757902553714607 | 244 | Frequency Brier 0.1878787336, rule Brier 0.187120831. Evaluation N=500. |
| First clue erased | fail | -1.63933583185449e-05 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1878951269. Evaluation N=500. |
| Second clue erased | pass | 0.000842636676587488 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1870360969. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0021310379409645 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1900097715. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21936

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00371664111416661 | 244 | Frequency Brier 0.2456670292, rule Brier 0.2419503881. Evaluation N=500. |
| First clue erased | pass | 0.00016057814174758 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2455064511. Evaluation N=500. |
| Second clue erased | pass | 0.00781193536231448 | 240 | Frequency Brier 0.2456670292, rule Brier 0.2378550939. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00996512468036875 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2556321539. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21941

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00350442816456115 | 244 | Frequency Brier 0.1878787336, rule Brier 0.1843743054. Evaluation N=500. |
| First clue erased | pass | 0.000135639317988462 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1877430942. Evaluation N=500. |
| Second clue erased | pass | 0.00341909013579628 | 240 | Frequency Brier 0.1878787336, rule Brier 0.1844596434. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0061082704338927 | 100 | Frequency Brier 0.1878787336, rule Brier 0.193987004. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21946

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0312286430089359 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2144383862. Evaluation N=500. |
| First clue erased | pass | 0.0358153376842607 | 100 | Frequency Brier 0.2456670292, rule Brier 0.2098516915. Evaluation N=500. |
| Second clue erased | fail | -0.00157412313012412 | 200 | Frequency Brier 0.2456670292, rule Brier 0.2472411523. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0654908688996331 | 100 | Frequency Brier 0.2456670292, rule Brier 0.3111578981. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21951

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0180054861056917 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1698732474. Evaluation N=500. |
| First clue erased | pass | 0.0144510594346123 | 100 | Frequency Brier 0.1878787336, rule Brier 0.1734276741. Evaluation N=500. |
| Second clue erased | pass | 0.00406056375381669 | 200 | Frequency Brier 0.1878787336, rule Brier 0.1838181698. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0270216166058566 | 100 | Frequency Brier 0.1878787336, rule Brier 0.2149003502. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21956

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00209595387001074 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2435710753. Evaluation N=500. |
| First clue erased | pass | 0.000291651206131255 | 130 | Frequency Brier 0.2456670292, rule Brier 0.245375378. Evaluation N=500. |
| Second clue erased | pass | 0.00555969272817905 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2401073365. Evaluation N=500. |
| Worse erasure for each case | fail | -0.0200388764891574 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2657059057. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21961

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00141102468101273 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1864677089. Evaluation N=500. |
| First clue erased | pass | 0.00336124802363533 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1845174855. Evaluation N=500. |
| Second clue erased | pass | 0.0040060686847756 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1838726649. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00948979177199238 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1973685253. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21966

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00278295482158278 | 130 | Frequency Brier 0.2456670292, rule Brier 0.248449984. Evaluation N=500. |
| First clue erased | fail | -0.00464797997429084 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2503150092. Evaluation N=500. |
| Second clue erased | pass | 0.0023002100720857 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2433668191. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00864594608924163 | 130 | Frequency Brier 0.2456670292, rule Brier 0.2543129753. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21971

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00121081293468017 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1890895465. Evaluation N=500. |
| First clue erased | fail | -0.00232349568803911 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1902022292. Evaluation N=500. |
| Second clue erased | pass | 0.00165197459863492 | 130 | Frequency Brier 0.1878787336, rule Brier 0.186226759. Evaluation N=500. |
| Worse erasure for each case | fail | -0.00490753419812087 | 130 | Frequency Brier 0.1878787336, rule Brier 0.1927862677. Evaluation N=500. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).
