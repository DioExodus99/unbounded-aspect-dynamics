# First-snapshot water forecasts

## Phase 29673

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29674](#phase-29674) · [Follow 29675](#phase-29675)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.16444366381e-07 | pass | 757 / 916 | 7 |
| 2 | -4.9307531954e-06 | fail | 752 / 878 | 9 |
| 3 | 2.1022643748e-06 | pass | 753 / 903 | 7 |
| 4 | 3.68934808361e-06 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 1.16444366381e-07 (pass), W2 -4.9307531954e-06 (fail), W3 2.1022643748e-06 (pass), W4 3.68934808361e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 3.68934808361e-06 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29674

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29673](#phase-29673) · [Follow 29676](#phase-29676)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0357142857143 | insufficient | 757 / 916 | 7 |
| 2 | -0.138888888889 | fail | 752 / 878 | 9 |
| 3 | -0.0357142857143 | insufficient | 753 / 903 | 7 |
| 4 | 0.227272727273 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0357142857143 (insufficient), W2 -0.138888888889 (fail), W3 -0.0357142857143 (insufficient), W4 0.227272727273 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.227272727273 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29675

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29673](#phase-29673) · [Follow 29677](#phase-29677)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.13226814297e-08 | fail | 757 / 916 | 7 |
| 2 | 4.90191204757e-08 | pass | 752 / 878 | 9 |
| 3 | -6.35798296628e-09 | fail | 753 / 903 | 7 |
| 4 | 1.23198160845e-08 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.13226814297e-08 (fail), W2 4.90191204757e-08 (pass), W3 -6.35798296628e-09 (fail), W4 1.23198160845e-08 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 1.23198160845e-08 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 29676

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29674](#phase-29674)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.52705673927e-05 | pass | 757 / 916 | 7 |
| 2 | -1.82471340512e-05 | fail | 752 / 878 | 9 |
| 3 | 8.35110966679e-07 | pass | 753 / 903 | 7 |
| 4 | -2.73513906144e-05 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 1.52705673927e-05 (pass), W2 -1.82471340512e-05 (fail), W3 8.35110966679e-07 (pass), W4 -2.73513906144e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.73513906144e-05 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29677

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29675](#phase-29675)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.67175286876e-06 | pass | 757 / 916 | 7 |
| 2 | -2.00462957656e-06 | fail | 752 / 878 | 9 |
| 3 | 9.3341057312e-06 | pass | 753 / 903 | 7 |
| 4 | 2.36022721301e-05 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 7.67175286876e-06 (pass), W2 -2.00462957656e-06 (fail), W3 9.3341057312e-06 (pass), W4 2.36022721301e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 2.36022721301e-05 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29678

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29679](#phase-29679) · [Follow 29680](#phase-29680)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.38107162009e-05 | pass | 757 / 916 | 7 |
| 2 | -1.70031925103e-05 | fail | 752 / 878 | 9 |
| 3 | -7.81415662468e-07 | fail | 753 / 903 | 7 |
| 4 | 1.03742232368e-05 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 4.38107162009e-05 (pass), W2 -1.70031925103e-05 (fail), W3 -7.81415662468e-07 (fail), W4 1.03742232368e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.03742232368e-05 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 28. UAD sphere (0.648648648649, 0.216216216216, -0.72972972973).

## Phase 29679

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29678](#phase-29678) · [Follow 29681](#phase-29681)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0357142857143 | insufficient | 757 / 916 | 7 |
| 2 | -0.138888888889 | fail | 752 / 878 | 9 |
| 3 | -0.0357142857143 | insufficient | 753 / 903 | 7 |
| 4 | 0.227272727273 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0357142857143 (insufficient), W2 -0.138888888889 (fail), W3 -0.0357142857143 (insufficient), W4 0.227272727273 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.227272727273 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29680

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29678](#phase-29678) · [Follow 29682](#phase-29682)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.55765866161e-06 | fail | 757 / 916 | 7 |
| 2 | 5.0170305276e-07 | pass | 752 / 878 | 9 |
| 3 | 1.69634378492e-07 | pass | 753 / 903 | 7 |
| 4 | 4.10298823904e-07 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -4.55765866161e-06 (fail), W2 5.0170305276e-07 (pass), W3 1.69634378492e-07 (pass), W4 4.10298823904e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.10298823904e-07 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 29681

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 29679](#phase-29679)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.49830490595e-05 | pass | 757 / 916 | 7 |
| 2 | -4.93217578756e-05 | fail | 752 / 878 | 9 |
| 3 | -1.08859065867e-05 | fail | 753 / 903 | 7 |
| 4 | -3.51032661291e-05 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 6.49830490595e-05 (pass), W2 -4.93217578756e-05 (fail), W3 -1.08859065867e-05 (fail), W4 -3.51032661291e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.51032661291e-05 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 29682

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29680](#phase-29680)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.34418726412e-05 | pass | 757 / 916 | 7 |
| 2 | -5.73202849371e-06 | fail | 752 / 878 | 9 |
| 3 | 1.1737105745e-05 | pass | 753 / 903 | 7 |
| 4 | 2.90650566692e-05 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 3.34418726412e-05 (pass), W2 -5.73202849371e-06 (fail), W3 1.1737105745e-05 (pass), W4 2.90650566692e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.90650566692e-05 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29683

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29684](#phase-29684) · [Follow 29685](#phase-29685)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.2107681086e-05 | pass | 757 / 916 | 7 |
| 2 | 2.51299067286e-05 | pass | 752 / 878 | 9 |
| 3 | 3.1258103548e-05 | pass | 753 / 903 | 7 |
| 4 | 4.14959944951e-05 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 1.2107681086e-05 (pass), W2 2.51299067286e-05 (pass), W3 3.1258103548e-05 (pass), W4 4.14959944951e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 4.14959944951e-05 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29684

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29683](#phase-29683) · [Follow 29686](#phase-29686)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0357142857143 | insufficient | 757 / 916 | 7 |
| 2 | -0.138888888889 | fail | 752 / 878 | 9 |
| 3 | -0.0357142857143 | insufficient | 753 / 903 | 7 |
| 4 | 0.227272727273 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0357142857143 (insufficient), W2 -0.138888888889 (fail), W3 -0.0357142857143 (insufficient), W4 0.227272727273 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.227272727273 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29685

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

0 of four windows passed. Four-window answer: no. [Parent 29683](#phase-29683) · [Follow 29687](#phase-29687)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.28748650576e-07 | fail | 757 / 916 | 7 |
| 2 | -3.25907982018e-07 | fail | 752 / 878 | 9 |
| 3 | -4.27377211324e-07 | fail | 753 / 903 | 7 |
| 4 | -6.50181144841e-07 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.28748650576e-07 (fail), W2 -3.25907982018e-07 (fail), W3 -4.27377211324e-07 (fail), W4 -6.50181144841e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -6.50181144841e-07 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29686

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29684](#phase-29684)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.0990984983e-05 | fail | 757 / 916 | 7 |
| 2 | 0.000172101950357 | pass | 752 / 878 | 9 |
| 3 | 4.58715561807e-05 | pass | 753 / 903 | 7 |
| 4 | -1.54922775963e-05 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -4.0990984983e-05 (fail), W2 0.000172101950357 (pass), W3 4.58715561807e-05 (pass), W4 -1.54922775963e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.54922775963e-05 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 29687

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29685](#phase-29685)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.63935878814e-05 | pass | 757 / 916 | 7 |
| 2 | 2.30479171758e-05 | pass | 752 / 878 | 9 |
| 3 | 3.16597846163e-05 | pass | 753 / 903 | 7 |
| 4 | -4.95441878606e-06 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 1.63935878814e-05 (pass), W2 2.30479171758e-05 (pass), W3 3.16597846163e-05 (pass), W4 -4.95441878606e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.95441878606e-06 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29688

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29689](#phase-29689) · [Follow 29690](#phase-29690)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.42174782283e-05 | pass | 757 / 916 | 7 |
| 2 | -1.03280113584e-05 | fail | 752 / 878 | 9 |
| 3 | -6.36920168602e-06 | fail | 753 / 903 | 7 |
| 4 | 1.30374650341e-05 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 3.42174782283e-05 (pass), W2 -1.03280113584e-05 (fail), W3 -6.36920168602e-06 (fail), W4 1.30374650341e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.30374650341e-05 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 28. UAD sphere (0.648648648649, 0.216216216216, -0.72972972973).

## Phase 29689

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29688](#phase-29688) · [Follow 29691](#phase-29691)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0357142857143 | insufficient | 757 / 916 | 7 |
| 2 | -0.138888888889 | fail | 752 / 878 | 9 |
| 3 | -0.0357142857143 | insufficient | 753 / 903 | 7 |
| 4 | 0.227272727273 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0357142857143 (insufficient), W2 -0.138888888889 (fail), W3 -0.0357142857143 (insufficient), W4 0.227272727273 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.227272727273 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29690

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29688](#phase-29688) · [Follow 29692](#phase-29692)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.15216534738e-06 | fail | 757 / 916 | 7 |
| 2 | 7.57013218712e-08 | pass | 752 / 878 | 9 |
| 3 | 7.09668694282e-07 | pass | 753 / 903 | 7 |
| 4 | -4.94692556291e-07 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -4.15216534738e-06 (fail), W2 7.57013218712e-08 (pass), W3 7.09668694282e-07 (pass), W4 -4.94692556291e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.94692556291e-07 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 29691

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 29689](#phase-29689)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.08123383441e-05 | pass | 757 / 916 | 7 |
| 2 | -2.53582994154e-05 | fail | 752 / 878 | 9 |
| 3 | -1.98424471032e-05 | fail | 753 / 903 | 7 |
| 4 | -2.0297743444e-05 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 6.08123383441e-05 (pass), W2 -2.53582994154e-05 (fail), W3 -1.98424471032e-05 (fail), W4 -2.0297743444e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.0297743444e-05 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 29692

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29690](#phase-29690)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00139129555122 | pass | 757 / 916 | 7 |
| 2 | 0.000414502956147 | pass | 752 / 878 | 9 |
| 3 | 0.00126883562829 | pass | 753 / 903 | 7 |
| 4 | 0.000944789013847 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00139129555122 (pass), W2 0.000414502956147 (pass), W3 0.00126883562829 (pass), W4 0.000944789013847 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000944789013847 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29693

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29694](#phase-29694) · [Follow 29695](#phase-29695)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.16444366381e-07 | pass | 757 / 916 | 7 |
| 2 | -4.9307531954e-06 | fail | 752 / 878 | 9 |
| 3 | 2.1022643748e-06 | pass | 753 / 903 | 7 |
| 4 | 3.68934808361e-06 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 1.16444366381e-07 (pass), W2 -4.9307531954e-06 (fail), W3 2.1022643748e-06 (pass), W4 3.68934808361e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 3.68934808361e-06 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29694

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29693](#phase-29693) · [Follow 29696](#phase-29696)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0357142857143 | insufficient | 757 / 916 | 7 |
| 2 | -0.138888888889 | fail | 752 / 878 | 9 |
| 3 | -0.0357142857143 | insufficient | 753 / 903 | 7 |
| 4 | 0.227272727273 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0357142857143 (insufficient), W2 -0.138888888889 (fail), W3 -0.0357142857143 (insufficient), W4 0.227272727273 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.227272727273 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29695

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29693](#phase-29693) · [Follow 29697](#phase-29697)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.13226814297e-08 | fail | 757 / 916 | 7 |
| 2 | 4.90191204757e-08 | pass | 752 / 878 | 9 |
| 3 | -6.35798296628e-09 | fail | 753 / 903 | 7 |
| 4 | 1.23198160845e-08 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.13226814297e-08 (fail), W2 4.90191204757e-08 (pass), W3 -6.35798296628e-09 (fail), W4 1.23198160845e-08 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.23198160845e-08 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 29696

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29694](#phase-29694)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.52705673927e-05 | pass | 757 / 916 | 7 |
| 2 | -1.82471340512e-05 | fail | 752 / 878 | 9 |
| 3 | 8.35110966679e-07 | pass | 753 / 903 | 7 |
| 4 | -2.73513906144e-05 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 1.52705673927e-05 (pass), W2 -1.82471340512e-05 (fail), W3 8.35110966679e-07 (pass), W4 -2.73513906144e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.73513906144e-05 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29697

Na, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29695](#phase-29695)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.67175286876e-06 | pass | 757 / 916 | 7 |
| 2 | -2.00462957656e-06 | fail | 752 / 878 | 9 |
| 3 | 9.3341057312e-06 | pass | 753 / 903 | 7 |
| 4 | 2.36022721301e-05 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 7.67175286876e-06 (pass), W2 -2.00462957656e-06 (fail), W3 9.3341057312e-06 (pass), W4 2.36022721301e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 2.36022721301e-05 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29698

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29699](#phase-29699) · [Follow 29700](#phase-29700)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00181565132221 | pass | 757 / 916 | 7 |
| 2 | 0.00207400795291 | pass | 752 / 878 | 9 |
| 3 | 0.00133816514063 | pass | 753 / 903 | 7 |
| 4 | 0.000646041896333 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00181565132221 (pass), W2 0.00207400795291 (pass), W3 0.00133816514063 (pass), W4 0.000646041896333 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000646041896333 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29699

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29698](#phase-29698) · [Follow 29701](#phase-29701)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.142857142857 | insufficient | 757 / 916 | 7 |
| 2 | 0 | fail | 752 / 878 | 9 |
| 3 | -0.0714285714286 | insufficient | 753 / 903 | 7 |
| 4 | 0.0454545454545 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.142857142857 (insufficient), W2 0 (fail), W3 -0.0714285714286 (insufficient), W4 0.0454545454545 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454545454545 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29700

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 29698](#phase-29698) · [Follow 29702](#phase-29702)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.97905751177e-05 | fail | 757 / 916 | 7 |
| 2 | -1.94820102104e-05 | fail | 752 / 878 | 9 |
| 3 | 5.16468019576e-06 | pass | 753 / 903 | 7 |
| 4 | -1.12419681395e-06 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.97905751177e-05 (fail), W2 -1.94820102104e-05 (fail), W3 5.16468019576e-06 (pass), W4 -1.12419681395e-06 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.12419681395e-06 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 29701

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29699](#phase-29699)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00204211524475 | pass | 757 / 916 | 7 |
| 2 | 0.0022871025314 | pass | 752 / 878 | 9 |
| 3 | 0.00140211888306 | pass | 753 / 903 | 7 |
| 4 | 0.000646598306811 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00204211524475 (pass), W2 0.0022871025314 (pass), W3 0.00140211888306 (pass), W4 0.000646598306811 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000646598306811 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29702

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29700](#phase-29700)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000831740547465 | pass | 757 / 916 | 7 |
| 2 | 0.00103516763983 | pass | 752 / 878 | 9 |
| 3 | 0.000778275048217 | pass | 753 / 903 | 7 |
| 4 | 0.000326085704442 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000831740547465 (pass), W2 0.00103516763983 (pass), W3 0.000778275048217 (pass), W4 0.000326085704442 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000326085704442 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29703

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29704](#phase-29704) · [Follow 29705](#phase-29705)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00176725986913 | pass | 757 / 916 | 7 |
| 2 | 0.0018009212227 | pass | 752 / 878 | 9 |
| 3 | 0.00120108993128 | pass | 753 / 903 | 7 |
| 4 | 0.000408174187113 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00176725986913 (pass), W2 0.0018009212227 (pass), W3 0.00120108993128 (pass), W4 0.000408174187113 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000408174187113 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29704

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 29703](#phase-29703) · [Follow 29706](#phase-29706)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.142857142857 | insufficient | 757 / 916 | 7 |
| 2 | 0 | fail | 752 / 878 | 9 |
| 3 | -0.0714285714286 | insufficient | 753 / 903 | 7 |
| 4 | -0.0454545454545 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.142857142857 (insufficient), W2 0 (fail), W3 -0.0714285714286 (insufficient), W4 -0.0454545454545 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0454545454545 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 60. UAD sphere (0.705882352941, 0.705882352941, 0.0588235294118).

## Phase 29705

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29703](#phase-29703) · [Follow 29707](#phase-29707)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.01066064951e-05 | fail | 757 / 916 | 7 |
| 2 | -1.29836194711e-05 | fail | 752 / 878 | 9 |
| 3 | 9.76927069193e-06 | pass | 753 / 903 | 7 |
| 4 | 3.66194256847e-06 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -3.01066064951e-05 (fail), W2 -1.29836194711e-05 (fail), W3 9.76927069193e-06 (pass), W4 3.66194256847e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.66194256847e-06 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29706

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29704](#phase-29704)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00200305835211 | pass | 757 / 916 | 7 |
| 2 | 0.0020539480618 | pass | 752 / 878 | 9 |
| 3 | 0.0012715166006 | pass | 753 / 903 | 7 |
| 4 | 0.000419524086396 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00200305835211 (pass), W2 0.0020539480618 (pass), W3 0.0012715166006 (pass), W4 0.000419524086396 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000419524086396 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29707

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29705](#phase-29705)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000787062296788 | pass | 757 / 916 | 7 |
| 2 | 0.000950695092902 | pass | 752 / 878 | 9 |
| 3 | 0.000690405769153 | pass | 753 / 903 | 7 |
| 4 | 0.000295077117595 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000787062296788 (pass), W2 0.000950695092902 (pass), W3 0.000690405769153 (pass), W4 0.000295077117595 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000295077117595 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29708

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29709](#phase-29709) · [Follow 29710](#phase-29710)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00183011065368 | pass | 757 / 916 | 7 |
| 2 | 0.00148819366427 | pass | 752 / 878 | 9 |
| 3 | 0.00116951234417 | pass | 753 / 903 | 7 |
| 4 | 0.000252542662135 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00183011065368 (pass), W2 0.00148819366427 (pass), W3 0.00116951234417 (pass), W4 0.000252542662135 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000252542662135 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29709

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29708](#phase-29708) · [Follow 29711](#phase-29711)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.142857142857 | insufficient | 757 / 916 | 7 |
| 2 | 0 | fail | 752 / 878 | 9 |
| 3 | -0.0714285714286 | insufficient | 753 / 903 | 7 |
| 4 | 0.0454545454545 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.142857142857 (insufficient), W2 0 (fail), W3 -0.0714285714286 (insufficient), W4 0.0454545454545 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454545454545 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29710

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29708](#phase-29708) · [Follow 29712](#phase-29712)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.8127037795e-05 | fail | 757 / 916 | 7 |
| 2 | -9.75120389532e-06 | fail | 752 / 878 | 9 |
| 3 | 8.74805025661e-06 | pass | 753 / 903 | 7 |
| 4 | 4.87944482701e-06 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -3.8127037795e-05 (fail), W2 -9.75120389532e-06 (fail), W3 8.74805025661e-06 (pass), W4 4.87944482701e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 4.87944482701e-06 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29711

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29709](#phase-29709)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00181732325832 | pass | 757 / 916 | 7 |
| 2 | 0.00184484922029 | pass | 752 / 878 | 9 |
| 3 | 0.00125001418053 | pass | 753 / 903 | 7 |
| 4 | 0.000354799603795 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00181732325832 (pass), W2 0.00184484922029 (pass), W3 0.00125001418053 (pass), W4 0.000354799603795 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000354799603795 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29712

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29710](#phase-29710)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000526141685495 | pass | 757 / 916 | 7 |
| 2 | 0.000969136374881 | pass | 752 / 878 | 9 |
| 3 | 0.000868437242458 | pass | 753 / 903 | 7 |
| 4 | 0.000272260822406 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000526141685495 (pass), W2 0.000969136374881 (pass), W3 0.000868437242458 (pass), W4 0.000272260822406 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000272260822406 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29713

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29714](#phase-29714) · [Follow 29715](#phase-29715)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00179409548488 | pass | 757 / 916 | 7 |
| 2 | 0.00194634658978 | pass | 752 / 878 | 9 |
| 3 | 0.00110789816208 | pass | 753 / 903 | 7 |
| 4 | 0.000331782305676 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00179409548488 (pass), W2 0.00194634658978 (pass), W3 0.00110789816208 (pass), W4 0.000331782305676 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000331782305676 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29714

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29713](#phase-29713) · [Follow 29716](#phase-29716)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.142857142857 | insufficient | 757 / 916 | 7 |
| 2 | 0 | fail | 752 / 878 | 9 |
| 3 | -0.0714285714286 | insufficient | 753 / 903 | 7 |
| 4 | 0.0454545454545 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.142857142857 (insufficient), W2 0 (fail), W3 -0.0714285714286 (insufficient), W4 0.0454545454545 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454545454545 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29715

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29713](#phase-29713) · [Follow 29717](#phase-29717)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.20363763245e-05 | fail | 757 / 916 | 7 |
| 2 | -1.7438027149e-05 | fail | 752 / 878 | 9 |
| 3 | 1.44416138831e-05 | pass | 753 / 903 | 7 |
| 4 | 6.06353898717e-06 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -3.20363763245e-05 (fail), W2 -1.7438027149e-05 (fail), W3 1.44416138831e-05 (pass), W4 6.06353898717e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 6.06353898717e-06 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29716

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29714](#phase-29714)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00213451927083 | pass | 757 / 916 | 7 |
| 2 | 0.00223687944259 | pass | 752 / 878 | 9 |
| 3 | 0.00101900985689 | pass | 753 / 903 | 7 |
| 4 | 0.000211290305605 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00213451927083 (pass), W2 0.00223687944259 (pass), W3 0.00101900985689 (pass), W4 0.000211290305605 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000211290305605 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29717

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29715](#phase-29715)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00242156157506 | pass | 757 / 916 | 7 |
| 2 | 0.00172878747186 | pass | 752 / 878 | 9 |
| 3 | 0.00210566394108 | pass | 753 / 903 | 7 |
| 4 | 0.00137989893438 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00242156157506 (pass), W2 0.00172878747186 (pass), W3 0.00210566394108 (pass), W4 0.00137989893438 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00137989893438 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29718

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29719](#phase-29719) · [Follow 29720](#phase-29720)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00181565132221 | pass | 757 / 916 | 7 |
| 2 | 0.00207400795291 | pass | 752 / 878 | 9 |
| 3 | 0.00133816514063 | pass | 753 / 903 | 7 |
| 4 | 0.000646041896333 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00181565132221 (pass), W2 0.00207400795291 (pass), W3 0.00133816514063 (pass), W4 0.000646041896333 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000646041896333 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29719

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29718](#phase-29718) · [Follow 29721](#phase-29721)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.142857142857 | insufficient | 757 / 916 | 7 |
| 2 | 0 | fail | 752 / 878 | 9 |
| 3 | -0.0714285714286 | insufficient | 753 / 903 | 7 |
| 4 | 0.0454545454545 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.142857142857 (insufficient), W2 0 (fail), W3 -0.0714285714286 (insufficient), W4 0.0454545454545 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454545454545 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 61. UAD sphere (0.644295302013, 0.751677852349, 0.140939597315).

## Phase 29720

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 29718](#phase-29718) · [Follow 29722](#phase-29722)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.97905751177e-05 | fail | 757 / 916 | 7 |
| 2 | -1.94820102104e-05 | fail | 752 / 878 | 9 |
| 3 | 5.16468019576e-06 | pass | 753 / 903 | 7 |
| 4 | -1.12419681395e-06 | fail | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.97905751177e-05 (fail), W2 -1.94820102104e-05 (fail), W3 5.16468019576e-06 (pass), W4 -1.12419681395e-06 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.12419681395e-06 (fail), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 29721

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29719](#phase-29719)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00204211524475 | pass | 757 / 916 | 7 |
| 2 | 0.0022871025314 | pass | 752 / 878 | 9 |
| 3 | 0.00140211888306 | pass | 753 / 903 | 7 |
| 4 | 0.000646598306811 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00204211524475 (pass), W2 0.0022871025314 (pass), W3 0.00140211888306 (pass), W4 0.000646598306811 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000646598306811 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29722

Na, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29720](#phase-29720)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000831740547465 | pass | 757 / 916 | 7 |
| 2 | 0.00103516763983 | pass | 752 / 878 | 9 |
| 3 | 0.000778275048217 | pass | 753 / 903 | 7 |
| 4 | 0.000326085704442 | pass | 737 / 884 | 11 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000831740547465 (pass), W2 0.00103516763983 (pass), W3 0.000778275048217 (pass), W4 0.000326085704442 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000326085704442 (pass), with 737 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
