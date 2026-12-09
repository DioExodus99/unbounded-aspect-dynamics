# First-snapshot water forecasts

## Phase 31273

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31274](#phase-31274) · [Follow 31275](#phase-31275)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.64223275445e-05 | fail | 922 / 1013 | 10 |
| 2 | 3.61192018715e-05 | pass | 924 / 1020 | 10 |
| 3 | 6.90896959467e-05 | pass | 922 / 1006 | 6 |
| 4 | -4.78221165242e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.64223275445e-05 (fail), W2 3.61192018715e-05 (pass), W3 6.90896959467e-05 (pass), W4 -4.78221165242e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.78221165242e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31274

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31273](#phase-31273) · [Follow 31276](#phase-31276)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 922 / 1013 | 10 |
| 2 | 0.25 | pass | 924 / 1020 | 10 |
| 3 | 0.125 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.25 (pass), W3 0.125 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 17. UAD sphere (0.124031007752, 0.992248062016, 0.0077519379845).

## Phase 31275

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31273](#phase-31273) · [Follow 31277](#phase-31277)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.40485958986e-06 | pass | 922 / 1013 | 10 |
| 2 | -2.18159565228e-07 | fail | 924 / 1020 | 10 |
| 3 | 9.08082387684e-06 | pass | 922 / 1006 | 6 |
| 4 | 4.63450575781e-08 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.40485958986e-06 (pass), W2 -2.18159565228e-07 (fail), W3 9.08082387684e-06 (pass), W4 4.63450575781e-08 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 4.63450575781e-08 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31276

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31274](#phase-31274)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.48256274949e-05 | fail | 922 / 1013 | 10 |
| 2 | 2.53856919318e-05 | pass | 924 / 1020 | 10 |
| 3 | 0.000105836936753 | pass | 922 / 1006 | 6 |
| 4 | -9.83831470497e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.48256274949e-05 (fail), W2 2.53856919318e-05 (pass), W3 0.000105836936753 (pass), W4 -9.83831470497e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.83831470497e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31277

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31275](#phase-31275)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000203554649868 | fail | 922 / 1013 | 10 |
| 2 | -0.00015747924143 | fail | 924 / 1020 | 10 |
| 3 | -0.000150613874759 | fail | 922 / 1006 | 6 |
| 4 | -0.00029002853593 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000203554649868 (fail), W2 -0.00015747924143 (fail), W3 -0.000150613874759 (fail), W4 -0.00029002853593 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00029002853593 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31278

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31279](#phase-31279) · [Follow 31280](#phase-31280)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.16835155443e-05 | fail | 922 / 1013 | 10 |
| 2 | 3.2227445034e-05 | pass | 924 / 1020 | 10 |
| 3 | 1.77115294219e-05 | pass | 922 / 1006 | 6 |
| 4 | -0.000127810998992 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -9.16835155443e-05 (fail), W2 3.2227445034e-05 (pass), W3 1.77115294219e-05 (pass), W4 -0.000127810998992 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000127810998992 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31279

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31278](#phase-31278) · [Follow 31281](#phase-31281)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 922 / 1013 | 10 |
| 2 | 0.25 | pass | 924 / 1020 | 10 |
| 3 | 0.125 | insufficient | 922 / 1006 | 6 |
| 4 | 0.125 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.25 (pass), W3 0.125 (insufficient), W4 0.125 (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.125 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 17. UAD sphere (0.124031007752, 0.992248062016, 0.0077519379845).

## Phase 31280

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31278](#phase-31278) · [Follow 31282](#phase-31282)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.60923812222e-05 | pass | 922 / 1013 | 10 |
| 2 | 5.651121718e-07 | pass | 924 / 1020 | 10 |
| 3 | 6.34207907198e-06 | pass | 922 / 1006 | 6 |
| 4 | -9.31778525843e-07 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.60923812222e-05 (pass), W2 5.651121718e-07 (pass), W3 6.34207907198e-06 (pass), W4 -9.31778525843e-07 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.31778525843e-07 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 31281

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31279](#phase-31279)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00025279137186 | fail | 922 / 1013 | 10 |
| 2 | 5.21844490623e-05 | pass | 924 / 1020 | 10 |
| 3 | -0.000130757137943 | fail | 922 / 1006 | 6 |
| 4 | 9.79406700817e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.00025279137186 (fail), W2 5.21844490623e-05 (pass), W3 -0.000130757137943 (fail), W4 9.79406700817e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.79406700817e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31282

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31280](#phase-31280)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00025987236846 | fail | 922 / 1013 | 10 |
| 2 | -0.000213105994966 | fail | 924 / 1020 | 10 |
| 3 | -0.000242566265198 | fail | 922 / 1006 | 6 |
| 4 | -0.000355842241466 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.00025987236846 (fail), W2 -0.000213105994966 (fail), W3 -0.000242566265198 (fail), W4 -0.000355842241466 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000355842241466 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31283

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31284](#phase-31284) · [Follow 31285](#phase-31285)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000132313064683 | fail | 922 / 1013 | 10 |
| 2 | 0.000126334234892 | pass | 924 / 1020 | 10 |
| 3 | -0.00013416315643 | fail | 922 / 1006 | 6 |
| 4 | 2.04893017905e-05 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000132313064683 (fail), W2 0.000126334234892 (pass), W3 -0.00013416315643 (fail), W4 2.04893017905e-05 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.04893017905e-05 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31284

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31283](#phase-31283) · [Follow 31286](#phase-31286)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 922 / 1013 | 10 |
| 2 | 0.25 | pass | 924 / 1020 | 10 |
| 3 | 0.125 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.25 (pass), W3 0.125 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 17. UAD sphere (0.124031007752, 0.992248062016, 0.0077519379845).

## Phase 31285

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31283](#phase-31283) · [Follow 31287](#phase-31287)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.71316811784e-05 | pass | 922 / 1013 | 10 |
| 2 | 6.3997829185e-06 | pass | 924 / 1020 | 10 |
| 3 | 1.63840601139e-05 | pass | 922 / 1006 | 6 |
| 4 | 3.49656682787e-06 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.71316811784e-05 (pass), W2 6.3997829185e-06 (pass), W3 1.63840601139e-05 (pass), W4 3.49656682787e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 3.49656682787e-06 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31286

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31284](#phase-31284)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.10340318051e-05 | fail | 922 / 1013 | 10 |
| 2 | 0.000116678698544 | pass | 924 / 1020 | 10 |
| 3 | -0.000138097031141 | fail | 922 / 1006 | 6 |
| 4 | 6.05879581806e-05 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.10340318051e-05 (fail), W2 0.000116678698544 (pass), W3 -0.000138097031141 (fail), W4 6.05879581806e-05 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 6.05879581806e-05 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31287

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31285](#phase-31285)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000316626303179 | fail | 922 / 1013 | 10 |
| 2 | -0.000295674705069 | fail | 924 / 1020 | 10 |
| 3 | -0.00032235365284 | fail | 922 / 1006 | 6 |
| 4 | -0.000377805888996 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000316626303179 (fail), W2 -0.000295674705069 (fail), W3 -0.00032235365284 (fail), W4 -0.000377805888996 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000377805888996 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31288

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31289](#phase-31289) · [Follow 31290](#phase-31290)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.83900786834e-05 | fail | 922 / 1013 | 10 |
| 2 | 2.46559849736e-05 | pass | 924 / 1020 | 10 |
| 3 | 4.54506059291e-05 | pass | 922 / 1006 | 6 |
| 4 | -9.7114204737e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.83900786834e-05 (fail), W2 2.46559849736e-05 (pass), W3 4.54506059291e-05 (pass), W4 -9.7114204737e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.7114204737e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31289

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31288](#phase-31288) · [Follow 31291](#phase-31291)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 922 / 1013 | 10 |
| 2 | 0.25 | pass | 924 / 1020 | 10 |
| 3 | 0.125 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.25 (pass), W3 0.125 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 17. UAD sphere (0.124031007752, 0.992248062016, 0.0077519379845).

## Phase 31290

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31288](#phase-31288) · [Follow 31292](#phase-31292)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.29665045594e-06 | pass | 922 / 1013 | 10 |
| 2 | 5.79291980866e-07 | pass | 924 / 1020 | 10 |
| 3 | 9.5667295901e-06 | pass | 922 / 1006 | 6 |
| 4 | 1.07804864531e-09 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 9.29665045594e-06 (pass), W2 5.79291980866e-07 (pass), W3 9.5667295901e-06 (pass), W4 1.07804864531e-09 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.07804864531e-09 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31291

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 31289](#phase-31289)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.92662972518e-06 | fail | 922 / 1013 | 10 |
| 2 | -1.73601729616e-05 | fail | 924 / 1020 | 10 |
| 3 | 0.00015594828358 | pass | 922 / 1006 | 6 |
| 4 | -0.00013766184993 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -7.92662972518e-06 (fail), W2 -1.73601729616e-05 (fail), W3 0.00015594828358 (pass), W4 -0.00013766184993 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00013766184993 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 31292

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 31290](#phase-31290)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.29076308508e-05 | pass | 922 / 1013 | 10 |
| 2 | 0.000333527788782 | pass | 924 / 1020 | 10 |
| 3 | 0.000524146879715 | pass | 922 / 1006 | 6 |
| 4 | -0.000164918668188 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 5.29076308508e-05 (pass), W2 0.000333527788782 (pass), W3 0.000524146879715 (pass), W4 -0.000164918668188 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000164918668188 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 31293

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31294](#phase-31294) · [Follow 31295](#phase-31295)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.64223275445e-05 | fail | 922 / 1013 | 10 |
| 2 | 3.61192018715e-05 | pass | 924 / 1020 | 10 |
| 3 | 6.90896959467e-05 | pass | 922 / 1006 | 6 |
| 4 | -4.78221165242e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.64223275445e-05 (fail), W2 3.61192018715e-05 (pass), W3 6.90896959467e-05 (pass), W4 -4.78221165242e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.78221165242e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31294

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31293](#phase-31293) · [Follow 31296](#phase-31296)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 922 / 1013 | 10 |
| 2 | 0.25 | pass | 924 / 1020 | 10 |
| 3 | 0.125 | insufficient | 922 / 1006 | 6 |
| 4 | 0.0416666666667 | insufficient | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.25 (pass), W3 0.125 (insufficient), W4 0.0416666666667 (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0416666666667 (insufficient), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 17. UAD sphere (0.124031007752, 0.992248062016, 0.0077519379845).

## Phase 31295

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31293](#phase-31293) · [Follow 31297](#phase-31297)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.40485958986e-06 | pass | 922 / 1013 | 10 |
| 2 | -2.18159565228e-07 | fail | 924 / 1020 | 10 |
| 3 | 9.08082387684e-06 | pass | 922 / 1006 | 6 |
| 4 | 4.63450575781e-08 | pass | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.40485958986e-06 (pass), W2 -2.18159565228e-07 (fail), W3 9.08082387684e-06 (pass), W4 4.63450575781e-08 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 4.63450575781e-08 (pass), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31296

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31294](#phase-31294)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.48256274949e-05 | fail | 922 / 1013 | 10 |
| 2 | 2.53856919318e-05 | pass | 924 / 1020 | 10 |
| 3 | 0.000105836936753 | pass | 922 / 1006 | 6 |
| 4 | -9.83831470497e-05 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.48256274949e-05 (fail), W2 2.53856919318e-05 (pass), W3 0.000105836936753 (pass), W4 -9.83831470497e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.83831470497e-05 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31297

K, 100 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31295](#phase-31295)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000203554649868 | fail | 922 / 1013 | 10 |
| 2 | -0.00015747924143 | fail | 924 / 1020 | 10 |
| 3 | -0.000150613874759 | fail | 922 / 1006 | 6 |
| 4 | -0.00029002853593 | fail | 937 / 1037 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000203554649868 (fail), W2 -0.00015747924143 (fail), W3 -0.000150613874759 (fail), W4 -0.00029002853593 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00029002853593 (fail), with 937 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31298

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31299](#phase-31299) · [Follow 31300](#phase-31300)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.52018035083e-05 | fail | 980 / 1013 | 17 |
| 2 | 2.48310796406e-06 | pass | 992 / 1020 | 16 |
| 3 | -3.53305928942e-05 | fail | 985 / 1006 | 11 |
| 4 | 6.3527864647e-06 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.52018035083e-05 (fail), W2 2.48310796406e-06 (pass), W3 -3.53305928942e-05 (fail), W4 6.3527864647e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 6.3527864647e-06 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31299

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 31298](#phase-31298) · [Follow 31301](#phase-31301)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0735294117647 | pass | 980 / 1013 | 17 |
| 2 | 0.03125 | pass | 992 / 1020 | 16 |
| 3 | -0.113636363636 | fail | 985 / 1006 | 11 |
| 4 | 0.145833333333 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0735294117647 (pass), W2 0.03125 (pass), W3 -0.113636363636 (fail), W4 0.145833333333 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.145833333333 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31300

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31298](#phase-31298) · [Follow 31302](#phase-31302)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.8154411702e-06 | pass | 980 / 1013 | 17 |
| 2 | -4.82388976239e-09 | fail | 992 / 1020 | 16 |
| 3 | 1.86161367803e-06 | pass | 985 / 1006 | 11 |
| 4 | 6.01164375729e-08 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.8154411702e-06 (pass), W2 -4.82388976239e-09 (fail), W3 1.86161367803e-06 (pass), W4 6.01164375729e-08 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 6.01164375729e-08 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31301

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 31299](#phase-31299)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.86904835632e-06 | pass | 980 / 1013 | 17 |
| 2 | -5.99071739961e-06 | fail | 992 / 1020 | 16 |
| 3 | -2.22080394753e-05 | fail | 985 / 1006 | 11 |
| 4 | -4.91013454207e-06 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 9.86904835632e-06 (pass), W2 -5.99071739961e-06 (fail), W3 -2.22080394753e-05 (fail), W4 -4.91013454207e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.91013454207e-06 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 31302

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31300](#phase-31300)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.5627389185e-05 | fail | 980 / 1013 | 17 |
| 2 | -2.43917495766e-05 | fail | 992 / 1020 | 16 |
| 3 | -3.26026544145e-05 | fail | 985 / 1006 | 11 |
| 4 | -1.40245560769e-05 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -1.5627389185e-05 (fail), W2 -2.43917495766e-05 (fail), W3 -3.26026544145e-05 (fail), W4 -1.40245560769e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.40245560769e-05 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31303

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31304](#phase-31304) · [Follow 31305](#phase-31305)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.93040106425e-05 | fail | 980 / 1013 | 17 |
| 2 | 8.11030007151e-06 | pass | 992 / 1020 | 16 |
| 3 | -3.55954781884e-05 | fail | 985 / 1006 | 11 |
| 4 | 4.31481312509e-06 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.93040106425e-05 (fail), W2 8.11030007151e-06 (pass), W3 -3.55954781884e-05 (fail), W4 4.31481312509e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.31481312509e-06 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31304

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 31303](#phase-31303) · [Follow 31306](#phase-31306)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0735294117647 | pass | 980 / 1013 | 17 |
| 2 | 0.03125 | pass | 992 / 1020 | 16 |
| 3 | -0.113636363636 | fail | 985 / 1006 | 11 |
| 4 | 0.104166666667 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0735294117647 (pass), W2 0.03125 (pass), W3 -0.113636363636 (fail), W4 0.104166666667 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.104166666667 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31305

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31303](#phase-31303) · [Follow 31307](#phase-31307)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.47368200276e-06 | pass | 980 / 1013 | 17 |
| 2 | -2.18963666219e-07 | fail | 992 / 1020 | 16 |
| 3 | 2.28429178958e-06 | pass | 985 / 1006 | 11 |
| 4 | 3.57051604195e-07 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.47368200276e-06 (pass), W2 -2.18963666219e-07 (fail), W3 2.28429178958e-06 (pass), W4 3.57051604195e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.57051604195e-07 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31306

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31304](#phase-31304)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.61289209229e-05 | fail | 980 / 1013 | 17 |
| 2 | -1.27378186993e-05 | fail | 992 / 1020 | 16 |
| 3 | -4.29058993702e-05 | fail | 985 / 1006 | 11 |
| 4 | -1.80671000446e-06 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.61289209229e-05 (fail), W2 -1.27378186993e-05 (fail), W3 -4.29058993702e-05 (fail), W4 -1.80671000446e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.80671000446e-06 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31307

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31305](#phase-31305)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.71536392672e-05 | fail | 980 / 1013 | 17 |
| 2 | -5.29733218843e-05 | fail | 992 / 1020 | 16 |
| 3 | -5.12734122819e-05 | fail | 985 / 1006 | 11 |
| 4 | -1.42364505355e-05 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -2.71536392672e-05 (fail), W2 -5.29733218843e-05 (fail), W3 -5.12734122819e-05 (fail), W4 -1.42364505355e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.42364505355e-05 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31308

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31309](#phase-31309) · [Follow 31310](#phase-31310)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.03588195836e-05 | fail | 980 / 1013 | 17 |
| 2 | -4.67927296001e-06 | fail | 992 / 1020 | 16 |
| 3 | -2.05569492585e-05 | fail | 985 / 1006 | 11 |
| 4 | -1.76309350696e-05 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -9.03588195836e-05 (fail), W2 -4.67927296001e-06 (fail), W3 -2.05569492585e-05 (fail), W4 -1.76309350696e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.76309350696e-05 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31309

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31308](#phase-31308) · [Follow 31311](#phase-31311)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.132352941176 | fail | 980 / 1013 | 17 |
| 2 | -0.0625 | fail | 992 / 1020 | 16 |
| 3 | -0.113636363636 | fail | 985 / 1006 | 11 |
| 4 | 0.0208333333333 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.132352941176 (fail), W2 -0.0625 (fail), W3 -0.113636363636 (fail), W4 0.0208333333333 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0208333333333 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 31310

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31308](#phase-31308) · [Follow 31312](#phase-31312)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.57113727898e-06 | pass | 980 / 1013 | 17 |
| 2 | 3.08068047385e-06 | pass | 992 / 1020 | 16 |
| 3 | 3.86112552128e-06 | pass | 985 / 1006 | 11 |
| 4 | 1.3619431632e-06 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 6.57113727898e-06 (pass), W2 3.08068047385e-06 (pass), W3 3.86112552128e-06 (pass), W4 1.3619431632e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 1.3619431632e-06 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31311

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31309](#phase-31309)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.11191591594e-05 | fail | 980 / 1013 | 17 |
| 2 | -5.9768181825e-05 | fail | 992 / 1020 | 16 |
| 3 | -2.33089905844e-05 | fail | 985 / 1006 | 11 |
| 4 | -2.13994757428e-05 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.11191591594e-05 (fail), W2 -5.9768181825e-05 (fail), W3 -2.33089905844e-05 (fail), W4 -2.13994757428e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.13994757428e-05 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31312

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31310](#phase-31310)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.70515495304e-05 | fail | 980 / 1013 | 17 |
| 2 | -8.13669966036e-05 | fail | 992 / 1020 | 16 |
| 3 | -7.85169031848e-05 | fail | 985 / 1006 | 11 |
| 4 | -3.46152817743e-05 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -6.70515495304e-05 (fail), W2 -8.13669966036e-05 (fail), W3 -7.85169031848e-05 (fail), W4 -3.46152817743e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.46152817743e-05 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31313

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31314](#phase-31314) · [Follow 31315](#phase-31315)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.12534287929e-05 | fail | 980 / 1013 | 17 |
| 2 | -6.56157569779e-06 | fail | 992 / 1020 | 16 |
| 3 | -3.53920701336e-05 | fail | 985 / 1006 | 11 |
| 4 | 3.4029438615e-06 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.12534287929e-05 (fail), W2 -6.56157569779e-06 (fail), W3 -3.53920701336e-05 (fail), W4 3.4029438615e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.4029438615e-06 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 31314

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 31313](#phase-31313) · [Follow 31316](#phase-31316)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0735294117647 | pass | 980 / 1013 | 17 |
| 2 | 0.03125 | pass | 992 / 1020 | 16 |
| 3 | -0.113636363636 | fail | 985 / 1006 | 11 |
| 4 | 0.145833333333 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0735294117647 (pass), W2 0.03125 (pass), W3 -0.113636363636 (fail), W4 0.145833333333 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.145833333333 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31315

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31313](#phase-31313) · [Follow 31317](#phase-31317)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.32684416388e-06 | pass | 980 / 1013 | 17 |
| 2 | 7.56886366088e-07 | pass | 992 / 1020 | 16 |
| 3 | 1.86386804462e-06 | pass | 985 / 1006 | 11 |
| 4 | 3.11327741114e-07 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.32684416388e-06 (pass), W2 7.56886366088e-07 (pass), W3 1.86386804462e-06 (pass), W4 3.11327741114e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.11327741114e-07 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31316

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31314](#phase-31314)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.12971630183e-05 | fail | 980 / 1013 | 17 |
| 2 | -2.34094636593e-05 | fail | 992 / 1020 | 16 |
| 3 | -2.22234612068e-05 | fail | 985 / 1006 | 11 |
| 4 | -1.0678852401e-05 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.12971630183e-05 (fail), W2 -2.34094636593e-05 (fail), W3 -2.22234612068e-05 (fail), W4 -1.0678852401e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.0678852401e-05 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31317

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31315](#phase-31315)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000194591958549 | fail | 980 / 1013 | 17 |
| 2 | -0.000148123420213 | fail | 992 / 1020 | 16 |
| 3 | -2.96565964608e-05 | fail | 985 / 1006 | 11 |
| 4 | -0.000231035087606 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000194591958549 (fail), W2 -0.000148123420213 (fail), W3 -2.96565964608e-05 (fail), W4 -0.000231035087606 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000231035087606 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31318

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31319](#phase-31319) · [Follow 31320](#phase-31320)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.52018035083e-05 | fail | 980 / 1013 | 17 |
| 2 | 2.48310796406e-06 | pass | 992 / 1020 | 16 |
| 3 | -3.53305928942e-05 | fail | 985 / 1006 | 11 |
| 4 | 6.3527864647e-06 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.52018035083e-05 (fail), W2 2.48310796406e-06 (pass), W3 -3.53305928942e-05 (fail), W4 6.3527864647e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 6.3527864647e-06 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 31319

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 31318](#phase-31318) · [Follow 31321](#phase-31321)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0735294117647 | pass | 980 / 1013 | 17 |
| 2 | 0.03125 | pass | 992 / 1020 | 16 |
| 3 | -0.113636363636 | fail | 985 / 1006 | 11 |
| 4 | 0.145833333333 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0735294117647 (pass), W2 0.03125 (pass), W3 -0.113636363636 (fail), W4 0.145833333333 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.145833333333 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31320

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31318](#phase-31318) · [Follow 31322](#phase-31322)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.8154411702e-06 | pass | 980 / 1013 | 17 |
| 2 | -4.82388976239e-09 | fail | 992 / 1020 | 16 |
| 3 | 1.86161367803e-06 | pass | 985 / 1006 | 11 |
| 4 | 6.01164375729e-08 | pass | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.8154411702e-06 (pass), W2 -4.82388976239e-09 (fail), W3 1.86161367803e-06 (pass), W4 6.01164375729e-08 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 6.01164375729e-08 (pass), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31321

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 31319](#phase-31319)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.86904835632e-06 | pass | 980 / 1013 | 17 |
| 2 | -5.99071739961e-06 | fail | 992 / 1020 | 16 |
| 3 | -2.22080394753e-05 | fail | 985 / 1006 | 11 |
| 4 | -4.91013454207e-06 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 9.86904835632e-06 (pass), W2 -5.99071739961e-06 (fail), W3 -2.22080394753e-05 (fail), W4 -4.91013454207e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.91013454207e-06 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 27. UAD sphere (0.657534246575, 0, -0.753424657534).

## Phase 31322

K, 100 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31320](#phase-31320)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.5627389185e-05 | fail | 980 / 1013 | 17 |
| 2 | -2.43917495766e-05 | fail | 992 / 1020 | 16 |
| 3 | -3.26026544145e-05 | fail | 985 / 1006 | 11 |
| 4 | -1.40245560769e-05 | fail | 1008 / 1037 | 12 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -1.5627389185e-05 (fail), W2 -2.43917495766e-05 (fail), W3 -3.26026544145e-05 (fail), W4 -1.40245560769e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.40245560769e-05 (fail), with 1008 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).
