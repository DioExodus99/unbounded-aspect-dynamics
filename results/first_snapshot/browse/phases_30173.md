# First-snapshot water forecasts

## Phase 30173

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30174](#phase-30174) · [Follow 30175](#phase-30175)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.23412458066e-06 | fail | 806 / 916 | 10 |
| 2 | -8.18486600229e-06 | fail | 781 / 878 | 6 |
| 3 | -1.19850493362e-05 | fail | 774 / 903 | 2 |
| 4 | -2.51589659563e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -4.23412458066e-06 (fail), W2 -8.18486600229e-06 (fail), W3 -1.19850493362e-05 (fail), W4 -2.51589659563e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.51589659563e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30174

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30173](#phase-30173) · [Follow 30176](#phase-30176)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0.166666666667 | insufficient | 781 / 878 | 6 |
| 3 | -0.5 | insufficient | 774 / 903 | 2 |
| 4 | -0.5 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.166666666667 (insufficient), W3 -0.5 (insufficient), W4 -0.5 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.5 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30175

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30173](#phase-30173) · [Follow 30177](#phase-30177)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.10698743368e-08 | pass | 806 / 916 | 10 |
| 2 | 5.45461175574e-08 | pass | 781 / 878 | 6 |
| 3 | 4.13150085069e-08 | pass | 774 / 903 | 2 |
| 4 | 5.40439462256e-08 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 3.10698743368e-08 (pass), W2 5.45461175574e-08 (pass), W3 4.13150085069e-08 (pass), W4 5.40439462256e-08 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 5.40439462256e-08 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30176

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30174](#phase-30174)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.08463772473e-05 | fail | 806 / 916 | 10 |
| 2 | -2.51887509599e-05 | fail | 781 / 878 | 6 |
| 3 | -2.43174803343e-05 | fail | 774 / 903 | 2 |
| 4 | -4.70668447029e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.08463772473e-05 (fail), W2 -2.51887509599e-05 (fail), W3 -2.43174803343e-05 (fail), W4 -4.70668447029e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.70668447029e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30177

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30175](#phase-30175)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.67239115175e-06 | pass | 806 / 916 | 10 |
| 2 | -2.39977484956e-06 | fail | 781 / 878 | 6 |
| 3 | 4.5281920153e-06 | pass | 774 / 903 | 2 |
| 4 | 5.61262856414e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 3.67239115175e-06 (pass), W2 -2.39977484956e-06 (fail), W3 4.5281920153e-06 (pass), W4 5.61262856414e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 5.61262856414e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 30178

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30179](#phase-30179) · [Follow 30180](#phase-30180)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.66194740448e-05 | fail | 806 / 916 | 10 |
| 2 | -1.66726572102e-05 | fail | 781 / 878 | 6 |
| 3 | -1.74283759741e-05 | fail | 774 / 903 | 2 |
| 4 | -3.73967690219e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -1.66194740448e-05 (fail), W2 -1.66726572102e-05 (fail), W3 -1.74283759741e-05 (fail), W4 -3.73967690219e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.73967690219e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30179

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30178](#phase-30178) · [Follow 30181](#phase-30181)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0.166666666667 | insufficient | 781 / 878 | 6 |
| 3 | -0.5 | insufficient | 774 / 903 | 2 |
| 4 | -0.5 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.166666666667 (insufficient), W3 -0.5 (insufficient), W4 -0.5 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.5 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30180

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30178](#phase-30178) · [Follow 30182](#phase-30182)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.04392911766e-06 | pass | 806 / 916 | 10 |
| 2 | 2.94871236698e-07 | pass | 781 / 878 | 6 |
| 3 | 2.53145311713e-07 | pass | 774 / 903 | 2 |
| 4 | 6.95674763658e-07 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.04392911766e-06 (pass), W2 2.94871236698e-07 (pass), W3 2.53145311713e-07 (pass), W4 6.95674763658e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 6.95674763658e-07 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30181

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30179](#phase-30179)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.93811989463e-05 | fail | 806 / 916 | 10 |
| 2 | -4.7471148438e-05 | fail | 781 / 878 | 6 |
| 3 | -4.02264806001e-05 | fail | 774 / 903 | 2 |
| 4 | -8.13035383267e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -4.93811989463e-05 (fail), W2 -4.7471148438e-05 (fail), W3 -4.02264806001e-05 (fail), W4 -8.13035383267e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -8.13035383267e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30182

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 30180](#phase-30180)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.58659482221e-05 | fail | 806 / 916 | 10 |
| 2 | -9.26423690339e-06 | fail | 781 / 878 | 6 |
| 3 | 9.34714926139e-07 | pass | 774 / 903 | 2 |
| 4 | -6.80385762929e-06 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -1.58659482221e-05 (fail), W2 -9.26423690339e-06 (fail), W3 9.34714926139e-07 (pass), W4 -6.80385762929e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -6.80385762929e-06 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30183

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30184](#phase-30184) · [Follow 30185](#phase-30185)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.85537450693e-05 | fail | 806 / 916 | 10 |
| 2 | 1.04259464389e-05 | pass | 781 / 878 | 6 |
| 3 | -3.39748103387e-07 | fail | 774 / 903 | 2 |
| 4 | -9.48808237043e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -1.85537450693e-05 (fail), W2 1.04259464389e-05 (pass), W3 -3.39748103387e-07 (fail), W4 -9.48808237043e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.48808237043e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30184

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30183](#phase-30183) · [Follow 30186](#phase-30186)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.1 | fail | 806 / 916 | 10 |
| 2 | 0.25 | insufficient | 781 / 878 | 6 |
| 3 | -0.25 | insufficient | 774 / 903 | 2 |
| 4 | -0.25 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.1 (fail), W2 0.25 (insufficient), W3 -0.25 (insufficient), W4 -0.25 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.25 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30185

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30183](#phase-30183) · [Follow 30187](#phase-30187)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.85641891408e-07 | fail | 806 / 916 | 10 |
| 2 | 2.61921430514e-07 | pass | 781 / 878 | 6 |
| 3 | -2.15835760056e-07 | fail | 774 / 903 | 2 |
| 4 | 8.79686509458e-07 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.85641891408e-07 (fail), W2 2.61921430514e-07 (pass), W3 -2.15835760056e-07 (fail), W4 8.79686509458e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 8.79686509458e-07 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30186

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30184](#phase-30184)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.97463552573e-05 | fail | 806 / 916 | 10 |
| 2 | -3.89960529475e-05 | fail | 781 / 878 | 6 |
| 3 | -1.42438353841e-05 | fail | 774 / 903 | 2 |
| 4 | -0.000257060157027 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.97463552573e-05 (fail), W2 -3.89960529475e-05 (fail), W3 -1.42438353841e-05 (fail), W4 -0.000257060157027 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000257060157027 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30187

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30185](#phase-30185)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.14300161342e-05 | pass | 806 / 916 | 10 |
| 2 | -4.06789222249e-05 | fail | 781 / 878 | 6 |
| 3 | 3.69942541389e-05 | pass | 774 / 903 | 2 |
| 4 | 3.21190264415e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 4.14300161342e-05 (pass), W2 -4.06789222249e-05 (fail), W3 3.69942541389e-05 (pass), W4 3.21190264415e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 3.21190264415e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 30188

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30189](#phase-30189) · [Follow 30190](#phase-30190)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.10680545299e-05 | pass | 806 / 916 | 10 |
| 2 | -4.53602888312e-05 | fail | 781 / 878 | 6 |
| 3 | -2.31858508448e-05 | fail | 774 / 903 | 2 |
| 4 | -3.80883627653e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 1.10680545299e-05 (pass), W2 -4.53602888312e-05 (fail), W3 -2.31858508448e-05 (fail), W4 -3.80883627653e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.80883627653e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 30189

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: undetermined. [Parent 30188](#phase-30188) · [Follow 30191](#phase-30191)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.1 | pass | 806 / 916 | 10 |
| 2 | -0.166666666667 | insufficient | 781 / 878 | 6 |
| 3 | 0 | insufficient | 774 / 903 | 2 |
| 4 | -0.333333333333 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.1 (pass), W2 -0.166666666667 (insufficient), W3 0 (insufficient), W4 -0.333333333333 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.333333333333 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 53. UAD sphere (0.522875816993, 0.83660130719, 0.16339869281).

## Phase 30190

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30188](#phase-30188) · [Follow 30192](#phase-30192)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.12195125409e-07 | fail | 806 / 916 | 10 |
| 2 | 2.18468050056e-07 | pass | 781 / 878 | 6 |
| 3 | 5.17160602311e-08 | pass | 774 / 903 | 2 |
| 4 | 3.81489694245e-07 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.12195125409e-07 (fail), W2 2.18468050056e-07 (pass), W3 5.17160602311e-08 (pass), W4 3.81489694245e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.81489694245e-07 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30191

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30189](#phase-30189)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.39901161139e-05 | fail | 806 / 916 | 10 |
| 2 | -7.72606220122e-05 | fail | 781 / 878 | 6 |
| 3 | -7.42863435411e-05 | fail | 774 / 903 | 2 |
| 4 | -7.17106505849e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.39901161139e-05 (fail), W2 -7.72606220122e-05 (fail), W3 -7.42863435411e-05 (fail), W4 -7.17106505849e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.17106505849e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30192

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30190](#phase-30190)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000563859436039 | pass | 806 / 916 | 10 |
| 2 | 0.000412062305302 | pass | 781 / 878 | 6 |
| 3 | 0.000467208590516 | pass | 774 / 903 | 2 |
| 4 | 0.000683311450046 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000563859436039 (pass), W2 0.000412062305302 (pass), W3 0.000467208590516 (pass), W4 0.000683311450046 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000683311450046 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30193

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30194](#phase-30194) · [Follow 30195](#phase-30195)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.23412458066e-06 | fail | 806 / 916 | 10 |
| 2 | -8.18486600229e-06 | fail | 781 / 878 | 6 |
| 3 | -1.19850493362e-05 | fail | 774 / 903 | 2 |
| 4 | -2.51589659563e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -4.23412458066e-06 (fail), W2 -8.18486600229e-06 (fail), W3 -1.19850493362e-05 (fail), W4 -2.51589659563e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.51589659563e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30194

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30193](#phase-30193) · [Follow 30196](#phase-30196)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0.166666666667 | insufficient | 781 / 878 | 6 |
| 3 | -0.5 | insufficient | 774 / 903 | 2 |
| 4 | -0.5 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.166666666667 (insufficient), W3 -0.5 (insufficient), W4 -0.5 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.5 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30195

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30193](#phase-30193) · [Follow 30197](#phase-30197)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.10698743368e-08 | pass | 806 / 916 | 10 |
| 2 | 5.45461175574e-08 | pass | 781 / 878 | 6 |
| 3 | 4.13150085069e-08 | pass | 774 / 903 | 2 |
| 4 | 5.40439462256e-08 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 3.10698743368e-08 (pass), W2 5.45461175574e-08 (pass), W3 4.13150085069e-08 (pass), W4 5.40439462256e-08 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 5.40439462256e-08 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30196

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30194](#phase-30194)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.08463772473e-05 | fail | 806 / 916 | 10 |
| 2 | -2.51887509599e-05 | fail | 781 / 878 | 6 |
| 3 | -2.43174803343e-05 | fail | 774 / 903 | 2 |
| 4 | -4.70668447029e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.08463772473e-05 (fail), W2 -2.51887509599e-05 (fail), W3 -2.43174803343e-05 (fail), W4 -4.70668447029e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.70668447029e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30197

Na, 200 ps, cone, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30195](#phase-30195)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.67239115175e-06 | pass | 806 / 916 | 10 |
| 2 | -2.39977484956e-06 | fail | 781 / 878 | 6 |
| 3 | 4.5281920153e-06 | pass | 774 / 903 | 2 |
| 4 | 5.61262856414e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 3.67239115175e-06 (pass), W2 -2.39977484956e-06 (fail), W3 4.5281920153e-06 (pass), W4 5.61262856414e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 5.61262856414e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 30198

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30199](#phase-30199) · [Follow 30200](#phase-30200)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00105272728013 | pass | 806 / 916 | 10 |
| 2 | 0.000845696793383 | pass | 781 / 878 | 6 |
| 3 | 0.0015500051716 | pass | 774 / 903 | 2 |
| 4 | 0.00100514814905 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00105272728013 (pass), W2 0.000845696793383 (pass), W3 0.0015500051716 (pass), W4 0.00100514814905 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00100514814905 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30199

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30198](#phase-30198) · [Follow 30201](#phase-30201)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.2 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.2 (fail), W2 0 (insufficient), W3 0 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30200

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30198](#phase-30198) · [Follow 30202](#phase-30202)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.92537529277e-06 | fail | 806 / 916 | 10 |
| 2 | 1.11838370031e-05 | pass | 781 / 878 | 6 |
| 3 | -4.32820730931e-05 | fail | 774 / 903 | 2 |
| 4 | 1.84361239185e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.92537529277e-06 (fail), W2 1.11838370031e-05 (pass), W3 -4.32820730931e-05 (fail), W4 1.84361239185e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 1.84361239185e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30201

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30199](#phase-30199)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00103398578641 | pass | 806 / 916 | 10 |
| 2 | 0.000923068604975 | pass | 781 / 878 | 6 |
| 3 | 0.00140217481458 | pass | 774 / 903 | 2 |
| 4 | 0.000934900034699 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00103398578641 (pass), W2 0.000923068604975 (pass), W3 0.00140217481458 (pass), W4 0.000934900034699 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000934900034699 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30202

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30200](#phase-30200)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000384863631837 | pass | 806 / 916 | 10 |
| 2 | 0.000339527354725 | pass | 781 / 878 | 6 |
| 3 | 0.000472838136046 | pass | 774 / 903 | 2 |
| 4 | 0.000311526558405 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000384863631837 (pass), W2 0.000339527354725 (pass), W3 0.000472838136046 (pass), W4 0.000311526558405 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000311526558405 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30203

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30204](#phase-30204) · [Follow 30205](#phase-30205)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000916548590218 | pass | 806 / 916 | 10 |
| 2 | 0.000805454374 | pass | 781 / 878 | 6 |
| 3 | 0.00144122014754 | pass | 774 / 903 | 2 |
| 4 | 0.000819439348124 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000916548590218 (pass), W2 0.000805454374 (pass), W3 0.00144122014754 (pass), W4 0.000819439348124 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000819439348124 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30204

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30203](#phase-30203) · [Follow 30206](#phase-30206)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.2 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.2 (fail), W2 0 (insufficient), W3 0 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30205

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30203](#phase-30203) · [Follow 30207](#phase-30207)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.52212041368e-06 | pass | 806 / 916 | 10 |
| 2 | 1.59250855831e-05 | pass | 781 / 878 | 6 |
| 3 | -3.16831623025e-05 | fail | 774 / 903 | 2 |
| 4 | 8.86271188296e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.52212041368e-06 (pass), W2 1.59250855831e-05 (pass), W3 -3.16831623025e-05 (fail), W4 8.86271188296e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 8.86271188296e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30206

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30204](#phase-30204)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000898301920571 | pass | 806 / 916 | 10 |
| 2 | 0.000861459973953 | pass | 781 / 878 | 6 |
| 3 | 0.00129011018453 | pass | 774 / 903 | 2 |
| 4 | 0.000718826964292 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000898301920571 (pass), W2 0.000861459973953 (pass), W3 0.00129011018453 (pass), W4 0.000718826964292 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000718826964292 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30207

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30205](#phase-30205)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00036591880429 | pass | 806 / 916 | 10 |
| 2 | 0.000370203375376 | pass | 781 / 878 | 6 |
| 3 | 0.000488593852212 | pass | 774 / 903 | 2 |
| 4 | 0.000296524199716 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00036591880429 (pass), W2 0.000370203375376 (pass), W3 0.000488593852212 (pass), W4 0.000296524199716 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000296524199716 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30208

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30209](#phase-30209) · [Follow 30210](#phase-30210)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000967120331228 | pass | 806 / 916 | 10 |
| 2 | 0.000408546137468 | pass | 781 / 878 | 6 |
| 3 | 0.00156110953264 | pass | 774 / 903 | 2 |
| 4 | 0.000436328814936 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000967120331228 (pass), W2 0.000408546137468 (pass), W3 0.00156110953264 (pass), W4 0.000436328814936 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000436328814936 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30209

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30208](#phase-30208) · [Follow 30211](#phase-30211)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.2 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.2 (fail), W2 0 (insufficient), W3 0 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30210

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30208](#phase-30208) · [Follow 30212](#phase-30212)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.7701865631e-05 | fail | 806 / 916 | 10 |
| 2 | 1.6515822602e-05 | pass | 781 / 878 | 6 |
| 3 | -4.82345128006e-05 | fail | 774 / 903 | 2 |
| 4 | 7.0763663586e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.7701865631e-05 (fail), W2 1.6515822602e-05 (pass), W3 -4.82345128006e-05 (fail), W4 7.0763663586e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 7.0763663586e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30211

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30209](#phase-30209)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000701669353652 | pass | 806 / 916 | 10 |
| 2 | 0.000147706920252 | pass | 781 / 878 | 6 |
| 3 | 0.00123750054467 | pass | 774 / 903 | 2 |
| 4 | 0.000345316071098 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000701669353652 (pass), W2 0.000147706920252 (pass), W3 0.00123750054467 (pass), W4 0.000345316071098 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000345316071098 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30212

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30210](#phase-30210)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00038860271176 | pass | 806 / 916 | 10 |
| 2 | 0.000518816168447 | pass | 781 / 878 | 6 |
| 3 | 0.000226898660768 | pass | 774 / 903 | 2 |
| 4 | 0.000912582266729 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00038860271176 (pass), W2 0.000518816168447 (pass), W3 0.000226898660768 (pass), W4 0.000912582266729 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000912582266729 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30213

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30214](#phase-30214) · [Follow 30215](#phase-30215)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00110555973887 | pass | 806 / 916 | 10 |
| 2 | 0.000909743733486 | pass | 781 / 878 | 6 |
| 3 | 0.00151078564574 | pass | 774 / 903 | 2 |
| 4 | 0.000845256037052 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00110555973887 (pass), W2 0.000909743733486 (pass), W3 0.00151078564574 (pass), W4 0.000845256037052 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000845256037052 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30214

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30213](#phase-30213) · [Follow 30216](#phase-30216)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.2 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | -0.5 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.2 (fail), W2 0 (insufficient), W3 -0.5 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30215

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30213](#phase-30213) · [Follow 30217](#phase-30217)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.74262732377e-06 | fail | 806 / 916 | 10 |
| 2 | 1.32745171638e-05 | pass | 781 / 878 | 6 |
| 3 | -4.16300614655e-05 | fail | 774 / 903 | 2 |
| 4 | 9.26320431174e-07 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.74262732377e-06 (fail), W2 1.32745171638e-05 (pass), W3 -4.16300614655e-05 (fail), W4 9.26320431174e-07 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.26320431174e-07 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30216

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30214](#phase-30214)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00111317003656 | pass | 806 / 916 | 10 |
| 2 | 0.000960345253971 | pass | 781 / 878 | 6 |
| 3 | 0.00131721384973 | pass | 774 / 903 | 2 |
| 4 | 0.000792988009731 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00111317003656 (pass), W2 0.000960345253971 (pass), W3 0.00131721384973 (pass), W4 0.000792988009731 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000792988009731 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30217

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30215](#phase-30215)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00130980349267 | pass | 806 / 916 | 10 |
| 2 | 0.000999952092086 | pass | 781 / 878 | 6 |
| 3 | 0.00149335802914 | pass | 774 / 903 | 2 |
| 4 | 0.00125241842773 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00130980349267 (pass), W2 0.000999952092086 (pass), W3 0.00149335802914 (pass), W4 0.00125241842773 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00125241842773 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30218

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30219](#phase-30219) · [Follow 30220](#phase-30220)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00105272728013 | pass | 806 / 916 | 10 |
| 2 | 0.000845696793383 | pass | 781 / 878 | 6 |
| 3 | 0.0015500051716 | pass | 774 / 903 | 2 |
| 4 | 0.00100514814905 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00105272728013 (pass), W2 0.000845696793383 (pass), W3 0.0015500051716 (pass), W4 0.00100514814905 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00100514814905 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30219

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30218](#phase-30218) · [Follow 30221](#phase-30221)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.2 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.2 (fail), W2 0 (insufficient), W3 0 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30220

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30218](#phase-30218) · [Follow 30222](#phase-30222)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.92537529277e-06 | fail | 806 / 916 | 10 |
| 2 | 1.11838370031e-05 | pass | 781 / 878 | 6 |
| 3 | -4.32820730931e-05 | fail | 774 / 903 | 2 |
| 4 | 1.84361239185e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.92537529277e-06 (fail), W2 1.11838370031e-05 (pass), W3 -4.32820730931e-05 (fail), W4 1.84361239185e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.84361239185e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30221

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30219](#phase-30219)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00103398578641 | pass | 806 / 916 | 10 |
| 2 | 0.000923068604975 | pass | 781 / 878 | 6 |
| 3 | 0.00140217481458 | pass | 774 / 903 | 2 |
| 4 | 0.000934900034699 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00103398578641 (pass), W2 0.000923068604975 (pass), W3 0.00140217481458 (pass), W4 0.000934900034699 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000934900034699 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30222

Na, 200 ps, cone, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30220](#phase-30220)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000384863631837 | pass | 806 / 916 | 10 |
| 2 | 0.000339527354725 | pass | 781 / 878 | 6 |
| 3 | 0.000472838136046 | pass | 774 / 903 | 2 |
| 4 | 0.000311526558405 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000384863631837 (pass), W2 0.000339527354725 (pass), W3 0.000472838136046 (pass), W4 0.000311526558405 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000311526558405 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
