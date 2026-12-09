# First-snapshot water forecasts

## Phase 31173

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31174](#phase-31174) · [Follow 31175](#phase-31175)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.30894046355e-05 | fail | 922 / 1013 | 10 |
| 2 | 4.64053345806e-06 | pass | 924 / 1020 | 10 |
| 3 | -4.05758927017e-05 | fail | 922 / 1006 | 6 |
| 4 | -1.86984405306e-07 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.30894046355e-05 (fail), W2 4.64053345806e-06 (pass), W3 -4.05758927017e-05 (fail), W4 -1.86984405306e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.86984405306e-07 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31174

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: undetermined. [Parent 31173](#phase-31173) · [Follow 31176](#phase-31176)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.125 | pass | 922 / 1013 | 10 |
| 2 | 0.025 | pass | 924 / 1020 | 10 |
| 3 | -0.208333333333 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.125 (pass), W2 0.025 (pass), W3 -0.208333333333 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 44. UAD sphere (0.444444444444, 0.888888888889, 0.111111111111).

## Phase 31175

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 31173](#phase-31173) · [Follow 31177](#phase-31177)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.9060794149e-06 | pass | 922 / 1013 | 10 |
| 2 | -8.1655580337e-08 | fail | 924 / 1020 | 10 |
| 3 | 1.9668244585e-06 | pass | 922 / 1006 | 6 |
| 4 | -1.79689677236e-08 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.9060794149e-06 (pass), W2 -8.1655580337e-08 (fail), W3 1.9668244585e-06 (pass), W4 -1.79689677236e-08 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.79689677236e-08 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 31176

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31174](#phase-31174)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.52697934856e-06 | pass | 922 / 1013 | 10 |
| 2 | 4.29964937258e-06 | pass | 924 / 1020 | 10 |
| 3 | -3.81286134117e-05 | fail | 922 / 1006 | 6 |
| 4 | -3.21352799875e-06 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 9.52697934856e-06 (pass), W2 4.29964937258e-06 (pass), W3 -3.81286134117e-05 (fail), W4 -3.21352799875e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.21352799875e-06 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31177

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31175](#phase-31175)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.49150126555e-05 | fail | 922 / 1013 | 10 |
| 2 | -1.55980147594e-05 | fail | 924 / 1020 | 10 |
| 3 | -3.27123879902e-05 | fail | 922 / 1006 | 6 |
| 4 | -2.2159077867e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -1.49150126555e-05 (fail), W2 -1.55980147594e-05 (fail), W3 -3.27123879902e-05 (fail), W4 -2.2159077867e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.2159077867e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31178

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31179](#phase-31179) · [Follow 31180](#phase-31180)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.97084693144e-05 | fail | 922 / 1013 | 10 |
| 2 | 6.69127341934e-06 | pass | 924 / 1020 | 10 |
| 3 | -4.2252566121e-05 | fail | 922 / 1006 | 6 |
| 4 | 2.37613685818e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.97084693144e-05 (fail), W2 6.69127341934e-06 (pass), W3 -4.2252566121e-05 (fail), W4 2.37613685818e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.37613685818e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31179

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: undetermined. [Parent 31178](#phase-31178) · [Follow 31181](#phase-31181)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.125 | pass | 922 / 1013 | 10 |
| 2 | 0.025 | pass | 924 / 1020 | 10 |
| 3 | -0.208333333333 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.125 (pass), W2 0.025 (pass), W3 -0.208333333333 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 44. UAD sphere (0.444444444444, 0.888888888889, 0.111111111111).

## Phase 31180

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31178](#phase-31178) · [Follow 31182](#phase-31182)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.1835645441e-06 | pass | 922 / 1013 | 10 |
| 2 | 2.84388019617e-08 | pass | 924 / 1020 | 10 |
| 3 | 2.2291317703e-06 | pass | 922 / 1006 | 6 |
| 4 | -1.07416913047e-07 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.1835645441e-06 (pass), W2 2.84388019617e-08 (pass), W3 2.2291317703e-06 (pass), W4 -1.07416913047e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.07416913047e-07 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 31181

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31179](#phase-31179)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.33441962926e-05 | fail | 922 / 1013 | 10 |
| 2 | 5.00649355537e-06 | pass | 924 / 1020 | 10 |
| 3 | -6.19456012801e-05 | fail | 922 / 1006 | 6 |
| 4 | 8.60368037995e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -2.33441962926e-05 (fail), W2 5.00649355537e-06 (pass), W3 -6.19456012801e-05 (fail), W4 8.60368037995e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 8.60368037995e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31182

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31180](#phase-31180)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.8721902966e-05 | fail | 922 / 1013 | 10 |
| 2 | -2.81116583729e-05 | fail | 924 / 1020 | 10 |
| 3 | -4.45792294751e-05 | fail | 922 / 1006 | 6 |
| 4 | -2.33207832922e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -2.8721902966e-05 (fail), W2 -2.81116583729e-05 (fail), W3 -4.45792294751e-05 (fail), W4 -2.33207832922e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.33207832922e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31183

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31184](#phase-31184) · [Follow 31185](#phase-31185)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.02691648806e-05 | fail | 922 / 1013 | 10 |
| 2 | 4.4856591615e-06 | pass | 924 / 1020 | 10 |
| 3 | -4.57450468222e-05 | fail | 922 / 1006 | 6 |
| 4 | -1.17703864053e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.02691648806e-05 (fail), W2 4.4856591615e-06 (pass), W3 -4.57450468222e-05 (fail), W4 -1.17703864053e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.17703864053e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31184

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31183](#phase-31183) · [Follow 31186](#phase-31186)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.025 | fail | 922 / 1013 | 10 |
| 2 | 0.025 | pass | 924 / 1020 | 10 |
| 3 | -0.0416666666667 | insufficient | 922 / 1006 | 6 |
| 4 | -0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.025 (fail), W2 0.025 (pass), W3 -0.0416666666667 (insufficient), W4 -0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 17. UAD sphere (0.124031007752, 0.992248062016, 0.0077519379845).

## Phase 31185

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31183](#phase-31183) · [Follow 31187](#phase-31187)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.1622802972e-06 | pass | 922 / 1013 | 10 |
| 2 | -3.91475878955e-07 | fail | 924 / 1020 | 10 |
| 3 | 2.00816258302e-06 | pass | 922 / 1006 | 6 |
| 4 | 2.26321443478e-08 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.1622802972e-06 (pass), W2 -3.91475878955e-07 (fail), W3 2.00816258302e-06 (pass), W4 2.26321443478e-08 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.26321443478e-08 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31186

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31184](#phase-31184)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.38215657658e-05 | fail | 922 / 1013 | 10 |
| 2 | 4.83075968581e-05 | pass | 924 / 1020 | 10 |
| 3 | -3.93319862152e-05 | fail | 922 / 1006 | 6 |
| 4 | 3.66655927763e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.38215657658e-05 (fail), W2 4.83075968581e-05 (pass), W3 -3.93319862152e-05 (fail), W4 3.66655927763e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 3.66655927763e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31187

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31185](#phase-31185)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.9125036855e-05 | fail | 922 / 1013 | 10 |
| 2 | -1.10874303402e-05 | fail | 924 / 1020 | 10 |
| 3 | -5.98885297572e-05 | fail | 922 / 1006 | 6 |
| 4 | -3.43302214976e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -3.9125036855e-05 (fail), W2 -1.10874303402e-05 (fail), W3 -5.98885297572e-05 (fail), W4 -3.43302214976e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.43302214976e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31188

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31189](#phase-31189) · [Follow 31190](#phase-31190)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.91154566261e-05 | fail | 922 / 1013 | 10 |
| 2 | -4.358084897e-06 | fail | 924 / 1020 | 10 |
| 3 | -4.0667496383e-05 | fail | 922 / 1006 | 6 |
| 4 | -3.16682173938e-06 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.91154566261e-05 (fail), W2 -4.358084897e-06 (fail), W3 -4.0667496383e-05 (fail), W4 -3.16682173938e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.16682173938e-06 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31189

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: undetermined. [Parent 31188](#phase-31188) · [Follow 31191](#phase-31191)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.125 | pass | 922 / 1013 | 10 |
| 2 | 0.025 | pass | 924 / 1020 | 10 |
| 3 | -0.208333333333 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.125 (pass), W2 0.025 (pass), W3 -0.208333333333 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 44. UAD sphere (0.444444444444, 0.888888888889, 0.111111111111).

## Phase 31190

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31188](#phase-31188) · [Follow 31192](#phase-31192)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.41762391859e-06 | pass | 922 / 1013 | 10 |
| 2 | 6.78306378589e-07 | pass | 924 / 1020 | 10 |
| 3 | 1.97017344934e-06 | pass | 922 / 1006 | 6 |
| 4 | 2.33373276262e-07 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.41762391859e-06 (pass), W2 6.78306378589e-07 (pass), W3 1.97017344934e-06 (pass), W4 2.33373276262e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.33373276262e-07 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31191

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31189](#phase-31189)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.16223495154e-05 | fail | 922 / 1013 | 10 |
| 2 | -1.3018945525e-05 | fail | 924 / 1020 | 10 |
| 3 | -3.82565030009e-05 | fail | 922 / 1006 | 6 |
| 4 | -8.96096437712e-06 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.16223495154e-05 (fail), W2 -1.3018945525e-05 (fail), W3 -3.82565030009e-05 (fail), W4 -8.96096437712e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -8.96096437712e-06 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31192

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

2 of four windows passed. Four-window answer: no. [Parent 31190](#phase-31190)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.51050328815e-05 | fail | 922 / 1013 | 10 |
| 2 | 4.90577644114e-05 | pass | 924 / 1020 | 10 |
| 3 | 3.66822140063e-05 | pass | 922 / 1006 | 6 |
| 4 | -1.76668247671e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -1.51050328815e-05 (fail), W2 4.90577644114e-05 (pass), W3 3.66822140063e-05 (pass), W4 -1.76668247671e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.76668247671e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31193

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31194](#phase-31194) · [Follow 31195](#phase-31195)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.30894046355e-05 | fail | 922 / 1013 | 10 |
| 2 | 4.64053345806e-06 | pass | 924 / 1020 | 10 |
| 3 | -4.05758927017e-05 | fail | 922 / 1006 | 6 |
| 4 | -1.86984405306e-07 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.30894046355e-05 (fail), W2 4.64053345806e-06 (pass), W3 -4.05758927017e-05 (fail), W4 -1.86984405306e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.86984405306e-07 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31194

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: undetermined. [Parent 31193](#phase-31193) · [Follow 31196](#phase-31196)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.125 | pass | 922 / 1013 | 10 |
| 2 | 0.025 | pass | 924 / 1020 | 10 |
| 3 | -0.208333333333 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.125 (pass), W2 0.025 (pass), W3 -0.208333333333 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 44. UAD sphere (0.444444444444, 0.888888888889, 0.111111111111).

## Phase 31195

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 31193](#phase-31193) · [Follow 31197](#phase-31197)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.9060794149e-06 | pass | 922 / 1013 | 10 |
| 2 | -8.1655580337e-08 | fail | 924 / 1020 | 10 |
| 3 | 1.9668244585e-06 | pass | 922 / 1006 | 6 |
| 4 | -1.79689677236e-08 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.9060794149e-06 (pass), W2 -8.1655580337e-08 (fail), W3 1.9668244585e-06 (pass), W4 -1.79689677236e-08 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.79689677236e-08 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 31196

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31194](#phase-31194)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.52697934856e-06 | pass | 922 / 1013 | 10 |
| 2 | 4.29964937258e-06 | pass | 924 / 1020 | 10 |
| 3 | -3.81286134117e-05 | fail | 922 / 1006 | 6 |
| 4 | -3.21352799875e-06 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 9.52697934856e-06 (pass), W2 4.29964937258e-06 (pass), W3 -3.81286134117e-05 (fail), W4 -3.21352799875e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.21352799875e-06 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31197

K, 100 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31195](#phase-31195)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.49150126555e-05 | fail | 922 / 1013 | 10 |
| 2 | -1.55980147594e-05 | fail | 924 / 1020 | 10 |
| 3 | -3.27123879902e-05 | fail | 922 / 1006 | 6 |
| 4 | -2.2159077867e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -1.49150126555e-05 (fail), W2 -1.55980147594e-05 (fail), W3 -3.27123879902e-05 (fail), W4 -2.2159077867e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.2159077867e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31198

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31199](#phase-31199) · [Follow 31200](#phase-31200)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000258329558934 | pass | 922 / 1013 | 10 |
| 2 | 0.000229654011815 | pass | 924 / 1020 | 10 |
| 3 | -0.000325763647679 | fail | 922 / 1006 | 6 |
| 4 | 0.000152698680513 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000258329558934 (pass), W2 0.000229654011815 (pass), W3 -0.000325763647679 (fail), W4 0.000152698680513 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000152698680513 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31199

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31198](#phase-31198) · [Follow 31201](#phase-31201)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.025 | fail | 922 / 1013 | 10 |
| 2 | -0.025 | fail | 924 / 1020 | 10 |
| 3 | -0.166666666667 | insufficient | 922 / 1006 | 6 |
| 4 | -0.0833333333333 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.025 (fail), W2 -0.025 (fail), W3 -0.166666666667 (insufficient), W4 -0.0833333333333 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0833333333333 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 8. UAD sphere (0, 1, 0).

## Phase 31200

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31198](#phase-31198) · [Follow 31202](#phase-31202)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.04386396594e-06 | pass | 922 / 1013 | 10 |
| 2 | 3.71572617177e-06 | pass | 924 / 1020 | 10 |
| 3 | 1.74748663433e-05 | pass | 922 / 1006 | 6 |
| 4 | 2.2457273404e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 5.04386396594e-06 (pass), W2 3.71572617177e-06 (pass), W3 1.74748663433e-05 (pass), W4 2.2457273404e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 2.2457273404e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31201

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 31199](#phase-31199)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000253733377602 | pass | 922 / 1013 | 10 |
| 2 | 0.000170166447394 | pass | 924 / 1020 | 10 |
| 3 | -0.000267228162521 | fail | 922 / 1006 | 6 |
| 4 | 0.000153595864938 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000253733377602 (pass), W2 0.000170166447394 (pass), W3 -0.000267228162521 (fail), W4 0.000153595864938 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000153595864938 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31202

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31200](#phase-31200)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000278015190689 | fail | 922 / 1013 | 10 |
| 2 | 0.000128684271969 | pass | 924 / 1020 | 10 |
| 3 | -0.00134409459305 | fail | 922 / 1006 | 6 |
| 4 | -4.26920732666e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000278015190689 (fail), W2 0.000128684271969 (pass), W3 -0.00134409459305 (fail), W4 -4.26920732666e-05 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.26920732666e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31203

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31204](#phase-31204) · [Follow 31205](#phase-31205)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000218223752441 | pass | 922 / 1013 | 10 |
| 2 | 0.000213540498994 | pass | 924 / 1020 | 10 |
| 3 | -0.000301070622272 | fail | 922 / 1006 | 6 |
| 4 | 0.000139944201396 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000218223752441 (pass), W2 0.000213540498994 (pass), W3 -0.000301070622272 (fail), W4 0.000139944201396 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000139944201396 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31204

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31203](#phase-31203) · [Follow 31206](#phase-31206)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.025 | fail | 922 / 1013 | 10 |
| 2 | -0.125 | fail | 924 / 1020 | 10 |
| 3 | -0.166666666667 | insufficient | 922 / 1006 | 6 |
| 4 | -0.0833333333333 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.025 (fail), W2 -0.125 (fail), W3 -0.166666666667 (insufficient), W4 -0.0833333333333 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0833333333333 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 8. UAD sphere (0, 1, 0).

## Phase 31205

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31203](#phase-31203) · [Follow 31207](#phase-31207)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.31344522816e-05 | pass | 922 / 1013 | 10 |
| 2 | 8.94289323344e-06 | pass | 924 / 1020 | 10 |
| 3 | 1.42697974557e-05 | pass | 922 / 1006 | 6 |
| 4 | 4.92514383142e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.31344522816e-05 (pass), W2 8.94289323344e-06 (pass), W3 1.42697974557e-05 (pass), W4 4.92514383142e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.92514383142e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31206

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 31204](#phase-31204)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000144184343999 | pass | 922 / 1013 | 10 |
| 2 | 4.2334618907e-05 | pass | 924 / 1020 | 10 |
| 3 | -0.000262656986239 | fail | 922 / 1006 | 6 |
| 4 | 9.44616314843e-05 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000144184343999 (pass), W2 4.2334618907e-05 (pass), W3 -0.000262656986239 (fail), W4 9.44616314843e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.44616314843e-05 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31207

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

2 of four windows passed. Four-window answer: no. [Parent 31205](#phase-31205)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00021073992413 | fail | 922 / 1013 | 10 |
| 2 | 0.000222878955104 | pass | 924 / 1020 | 10 |
| 3 | -0.00122390610653 | fail | 922 / 1006 | 6 |
| 4 | 0.000150580828277 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.00021073992413 (fail), W2 0.000222878955104 (pass), W3 -0.00122390610653 (fail), W4 0.000150580828277 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000150580828277 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31208

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31209](#phase-31209) · [Follow 31210](#phase-31210)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0001664117015 | pass | 922 / 1013 | 10 |
| 2 | 0.000153512113721 | pass | 924 / 1020 | 10 |
| 3 | -0.000279601463323 | fail | 922 / 1006 | 6 |
| 4 | 9.1645139085e-05 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.0001664117015 (pass), W2 0.000153512113721 (pass), W3 -0.000279601463323 (fail), W4 9.1645139085e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 9.1645139085e-05 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31209

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31208](#phase-31208) · [Follow 31211](#phase-31211)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.075 | fail | 922 / 1013 | 10 |
| 2 | -0.025 | fail | 924 / 1020 | 10 |
| 3 | 0.166666666667 | insufficient | 922 / 1006 | 6 |
| 4 | -0.0833333333333 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.075 (fail), W2 -0.025 (fail), W3 0.166666666667 (insufficient), W4 -0.0833333333333 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0833333333333 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 8. UAD sphere (0, 1, 0).

## Phase 31210

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31208](#phase-31208) · [Follow 31212](#phase-31212)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.84319860951e-05 | pass | 922 / 1013 | 10 |
| 2 | -2.24356505531e-05 | fail | 924 / 1020 | 10 |
| 3 | 2.59099562421e-05 | pass | 922 / 1006 | 6 |
| 4 | 8.73028101223e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.84319860951e-05 (pass), W2 -2.24356505531e-05 (fail), W3 2.59099562421e-05 (pass), W4 8.73028101223e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 8.73028101223e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31211

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 31209](#phase-31209)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000218802667794 | pass | 922 / 1013 | 10 |
| 2 | 0.000254257716595 | pass | 924 / 1020 | 10 |
| 3 | -0.000138424414613 | fail | 922 / 1006 | 6 |
| 4 | 0.00019060774708 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000218802667794 (pass), W2 0.000254257716595 (pass), W3 -0.000138424414613 (fail), W4 0.00019060774708 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00019060774708 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31212

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31210](#phase-31210)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000154727375647 | fail | 922 / 1013 | 10 |
| 2 | 8.16227755122e-05 | pass | 924 / 1020 | 10 |
| 3 | -0.00142167998162 | fail | 922 / 1006 | 6 |
| 4 | -5.16106803839e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000154727375647 (fail), W2 8.16227755122e-05 (pass), W3 -0.00142167998162 (fail), W4 -5.16106803839e-05 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.16106803839e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31213

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31214](#phase-31214) · [Follow 31215](#phase-31215)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000253575427584 | pass | 922 / 1013 | 10 |
| 2 | 0.000203786938768 | pass | 924 / 1020 | 10 |
| 3 | -0.000331410641896 | fail | 922 / 1006 | 6 |
| 4 | 0.000136074819157 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000253575427584 (pass), W2 0.000203786938768 (pass), W3 -0.000331410641896 (fail), W4 0.000136074819157 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000136074819157 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31214

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31213](#phase-31213) · [Follow 31216](#phase-31216)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.025 | fail | 922 / 1013 | 10 |
| 2 | -0.025 | fail | 924 / 1020 | 10 |
| 3 | -0.166666666667 | insufficient | 922 / 1006 | 6 |
| 4 | -0.0833333333333 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.025 (fail), W2 -0.025 (fail), W3 -0.166666666667 (insufficient), W4 -0.0833333333333 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0833333333333 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 8. UAD sphere (0, 1, 0).

## Phase 31215

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31213](#phase-31213) · [Follow 31217](#phase-31217)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.88647396651e-06 | pass | 922 / 1013 | 10 |
| 2 | 5.95168804489e-06 | pass | 924 / 1020 | 10 |
| 3 | 1.84202349306e-05 | pass | 922 / 1006 | 6 |
| 4 | 3.42028072121e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 5.88647396651e-06 (pass), W2 5.95168804489e-06 (pass), W3 1.84202349306e-05 (pass), W4 3.42028072121e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.42028072121e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31216

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 31214](#phase-31214)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000219022679056 | pass | 922 / 1013 | 10 |
| 2 | 0.00010124902162 | pass | 924 / 1020 | 10 |
| 3 | -0.000279569330124 | fail | 922 / 1006 | 6 |
| 4 | 0.000131180020388 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000219022679056 (pass), W2 0.00010124902162 (pass), W3 -0.000279569330124 (fail), W4 0.000131180020388 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000131180020388 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31217

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

2 of four windows passed. Four-window answer: no. [Parent 31215](#phase-31215)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.56387209711e-05 | fail | 922 / 1013 | 10 |
| 2 | 0.000509712490294 | pass | 924 / 1020 | 10 |
| 3 | -0.000688493100454 | fail | 922 / 1006 | 6 |
| 4 | 0.000150144679427 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -1.56387209711e-05 (fail), W2 0.000509712490294 (pass), W3 -0.000688493100454 (fail), W4 0.000150144679427 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000150144679427 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31218

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31219](#phase-31219) · [Follow 31220](#phase-31220)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000258329558934 | pass | 922 / 1013 | 10 |
| 2 | 0.000229654011815 | pass | 924 / 1020 | 10 |
| 3 | -0.000325763647679 | fail | 922 / 1006 | 6 |
| 4 | 0.000152698680513 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000258329558934 (pass), W2 0.000229654011815 (pass), W3 -0.000325763647679 (fail), W4 0.000152698680513 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000152698680513 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31219

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31218](#phase-31218) · [Follow 31221](#phase-31221)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.025 | fail | 922 / 1013 | 10 |
| 2 | -0.025 | fail | 924 / 1020 | 10 |
| 3 | -0.166666666667 | insufficient | 922 / 1006 | 6 |
| 4 | -0.0833333333333 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.025 (fail), W2 -0.025 (fail), W3 -0.166666666667 (insufficient), W4 -0.0833333333333 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0833333333333 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 8. UAD sphere (0, 1, 0).

## Phase 31220

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31218](#phase-31218) · [Follow 31222](#phase-31222)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.04386396594e-06 | pass | 922 / 1013 | 10 |
| 2 | 3.71572617177e-06 | pass | 924 / 1020 | 10 |
| 3 | 1.74748663433e-05 | pass | 922 / 1006 | 6 |
| 4 | 2.2457273404e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 5.04386396594e-06 (pass), W2 3.71572617177e-06 (pass), W3 1.74748663433e-05 (pass), W4 2.2457273404e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 2.2457273404e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31221

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 31219](#phase-31219)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000253733377602 | pass | 922 / 1013 | 10 |
| 2 | 0.000170166447394 | pass | 924 / 1020 | 10 |
| 3 | -0.000267228162521 | fail | 922 / 1006 | 6 |
| 4 | 0.000153595864938 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000253733377602 (pass), W2 0.000170166447394 (pass), W3 -0.000267228162521 (fail), W4 0.000153595864938 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000153595864938 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31222

K, 100 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31220](#phase-31220)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000278015190689 | fail | 922 / 1013 | 10 |
| 2 | 0.000128684271969 | pass | 924 / 1020 | 10 |
| 3 | -0.00134409459305 | fail | 922 / 1006 | 6 |
| 4 | -4.26920732666e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000278015190689 (fail), W2 0.000128684271969 (pass), W3 -0.00134409459305 (fail), W4 -4.26920732666e-05 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.26920732666e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).
