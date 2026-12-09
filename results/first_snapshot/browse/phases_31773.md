# First-snapshot water forecasts

## Phase 31773

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31774](#phase-31774) · [Follow 31775](#phase-31775)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.49428114592e-06 | fail | 921 / 1013 | 1 |
| 2 | 0.000195179897032 | pass | 930 / 1020 | 4 |
| 3 | -9.97017915989e-05 | fail | 937 / 1006 | 3 |
| 4 | -9.37205301456e-05 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.49428114592e-06 (fail), W2 0.000195179897032 (pass), W3 -9.97017915989e-05 (fail), W4 -9.37205301456e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.37205301456e-05 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31774

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: undetermined. [Parent 31773](#phase-31773) · [Follow 31776](#phase-31776)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 921 / 1013 | 1 |
| 2 | 0 | insufficient | 930 / 1020 | 4 |
| 3 | -0.166666666667 | insufficient | 937 / 1006 | 3 |
| 4 | undefined | insufficient | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0 (insufficient), W3 -0.166666666667 (insufficient), W4 undefined (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 undefined (insufficient), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 80. UAD sphere (0.666666666667, 0.666666666667, 0.333333333333).

## Phase 31775

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31773](#phase-31773) · [Follow 31777](#phase-31777)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.56806578363e-06 | pass | 921 / 1013 | 1 |
| 2 | -1.71427693154e-06 | fail | 930 / 1020 | 4 |
| 3 | 8.68259060363e-06 | pass | 937 / 1006 | 3 |
| 4 | 2.23693145731e-06 | pass | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.56806578363e-06 (pass), W2 -1.71427693154e-06 (fail), W3 8.68259060363e-06 (pass), W4 2.23693145731e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 2.23693145731e-06 (pass), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31776

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31774](#phase-31774)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 8.91847206515e-05 | pass | 921 / 1013 | 1 |
| 2 | 0.000182734096112 | pass | 930 / 1020 | 4 |
| 3 | -2.19373425167e-06 | fail | 937 / 1006 | 3 |
| 4 | -0.000180788826334 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 8.91847206515e-05 (pass), W2 0.000182734096112 (pass), W3 -2.19373425167e-06 (fail), W4 -0.000180788826334 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000180788826334 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31777

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31775](#phase-31775)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.0016932862e-05 | fail | 921 / 1013 | 1 |
| 2 | 0.000123757703113 | pass | 930 / 1020 | 4 |
| 3 | -0.000247762456923 | fail | 937 / 1006 | 3 |
| 4 | -0.000251721772422 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -7.0016932862e-05 (fail), W2 0.000123757703113 (pass), W3 -0.000247762456923 (fail), W4 -0.000251721772422 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000251721772422 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31778

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31779](#phase-31779) · [Follow 31780](#phase-31780)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.4715298906e-05 | fail | 921 / 1013 | 1 |
| 2 | 0.000108005892852 | pass | 930 / 1020 | 4 |
| 3 | -0.000104274986542 | fail | 937 / 1006 | 3 |
| 4 | -0.000157961907512 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.4715298906e-05 (fail), W2 0.000108005892852 (pass), W3 -0.000104274986542 (fail), W4 -0.000157961907512 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000157961907512 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31779

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: undetermined. [Parent 31778](#phase-31778) · [Follow 31781](#phase-31781)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 921 / 1013 | 1 |
| 2 | -0.25 | insufficient | 930 / 1020 | 4 |
| 3 | -0.166666666667 | insufficient | 937 / 1006 | 3 |
| 4 | undefined | insufficient | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 -0.25 (insufficient), W3 -0.166666666667 (insufficient), W4 undefined (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 undefined (insufficient), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 80. UAD sphere (0.666666666667, 0.666666666667, 0.333333333333).

## Phase 31780

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31778](#phase-31778) · [Follow 31782](#phase-31782)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.26978649939e-06 | pass | 921 / 1013 | 1 |
| 2 | -8.48375306547e-07 | fail | 930 / 1020 | 4 |
| 3 | 1.23325689873e-05 | pass | 937 / 1006 | 3 |
| 4 | 4.55566147982e-06 | pass | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 4.26978649939e-06 (pass), W2 -8.48375306547e-07 (fail), W3 1.23325689873e-05 (pass), W4 4.55566147982e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.55566147982e-06 (pass), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31781

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31779](#phase-31779)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.20714656781e-05 | pass | 921 / 1013 | 1 |
| 2 | 9.28085275566e-05 | pass | 930 / 1020 | 4 |
| 3 | -0.000191629725682 | fail | 937 / 1006 | 3 |
| 4 | -0.000288979483444 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 4.20714656781e-05 (pass), W2 9.28085275566e-05 (pass), W3 -0.000191629725682 (fail), W4 -0.000288979483444 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000288979483444 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31782

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31780](#phase-31780)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000121291581646 | fail | 921 / 1013 | 1 |
| 2 | 8.45280171408e-05 | pass | 930 / 1020 | 4 |
| 3 | -0.000251885004508 | fail | 937 / 1006 | 3 |
| 4 | -0.000290414795898 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000121291581646 (fail), W2 8.45280171408e-05 (pass), W3 -0.000251885004508 (fail), W4 -0.000290414795898 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000290414795898 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31783

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31784](#phase-31784) · [Follow 31785](#phase-31785)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000103753224627 | fail | 921 / 1013 | 1 |
| 2 | 0.000189199195237 | pass | 930 / 1020 | 4 |
| 3 | -0.00019943280364 | fail | 937 / 1006 | 3 |
| 4 | -0.000232994251547 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000103753224627 (fail), W2 0.000189199195237 (pass), W3 -0.00019943280364 (fail), W4 -0.000232994251547 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000232994251547 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31784

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: undetermined. [Parent 31783](#phase-31783) · [Follow 31786](#phase-31786)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 921 / 1013 | 1 |
| 2 | 0 | insufficient | 930 / 1020 | 4 |
| 3 | -0.166666666667 | insufficient | 937 / 1006 | 3 |
| 4 | undefined | insufficient | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0 (insufficient), W3 -0.166666666667 (insufficient), W4 undefined (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 undefined (insufficient), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 80. UAD sphere (0.666666666667, 0.666666666667, 0.333333333333).

## Phase 31785

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31783](#phase-31783) · [Follow 31787](#phase-31787)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.35073580028e-05 | pass | 921 / 1013 | 1 |
| 2 | 3.29419811629e-06 | pass | 930 / 1020 | 4 |
| 3 | 2.78044016884e-05 | pass | 937 / 1006 | 3 |
| 4 | 2.22238057176e-05 | pass | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.35073580028e-05 (pass), W2 3.29419811629e-06 (pass), W3 2.78044016884e-05 (pass), W4 2.22238057176e-05 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.22238057176e-05 (pass), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31786

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 31784](#phase-31784)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000148712108407 | fail | 921 / 1013 | 1 |
| 2 | 9.84179345599e-05 | pass | 930 / 1020 | 4 |
| 3 | -0.000125888400039 | fail | 937 / 1006 | 3 |
| 4 | -0.00040391141323 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000148712108407 (fail), W2 9.84179345599e-05 (pass), W3 -0.000125888400039 (fail), W4 -0.00040391141323 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00040391141323 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31787

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31785](#phase-31785)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000250789626796 | fail | 921 / 1013 | 1 |
| 2 | -0.000305462179691 | fail | 930 / 1020 | 4 |
| 3 | -0.000478872215023 | fail | 937 / 1006 | 3 |
| 4 | -0.000630366050848 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000250789626796 (fail), W2 -0.000305462179691 (fail), W3 -0.000478872215023 (fail), W4 -0.000630366050848 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000630366050848 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31788

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31789](#phase-31789) · [Follow 31790](#phase-31790)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.58134332564e-05 | pass | 921 / 1013 | 1 |
| 2 | 0.00021386583323 | pass | 930 / 1020 | 4 |
| 3 | -0.000120576272416 | fail | 937 / 1006 | 3 |
| 4 | -8.43127847886e-05 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 2.58134332564e-05 (pass), W2 0.00021386583323 (pass), W3 -0.000120576272416 (fail), W4 -8.43127847886e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -8.43127847886e-05 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31789

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: undetermined. [Parent 31788](#phase-31788) · [Follow 31791](#phase-31791)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 921 / 1013 | 1 |
| 2 | 0 | insufficient | 930 / 1020 | 4 |
| 3 | -0.166666666667 | insufficient | 937 / 1006 | 3 |
| 4 | undefined | insufficient | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0 (insufficient), W3 -0.166666666667 (insufficient), W4 undefined (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 undefined (insufficient), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 80. UAD sphere (0.666666666667, 0.666666666667, 0.333333333333).

## Phase 31790

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31788](#phase-31788) · [Follow 31792](#phase-31792)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.20365468081e-06 | pass | 921 / 1013 | 1 |
| 2 | -3.63559604116e-06 | fail | 930 / 1020 | 4 |
| 3 | 1.07432258106e-05 | pass | 937 / 1006 | 3 |
| 4 | 1.44958508193e-06 | pass | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.20365468081e-06 (pass), W2 -3.63559604116e-06 (fail), W3 1.07432258106e-05 (pass), W4 1.44958508193e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.44958508193e-06 (pass), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31791

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31789](#phase-31789)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000158132763904 | pass | 921 / 1013 | 1 |
| 2 | 0.000214479842836 | pass | 930 / 1020 | 4 |
| 3 | -5.68728052895e-05 | fail | 937 / 1006 | 3 |
| 4 | -9.80998033062e-05 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000158132763904 (pass), W2 0.000214479842836 (pass), W3 -5.68728052895e-05 (fail), W4 -9.80998033062e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.80998033062e-05 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31792

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31790](#phase-31790)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.72871518644e-05 | fail | 921 / 1013 | 1 |
| 2 | 0.000168699783876 | pass | 930 / 1020 | 4 |
| 3 | -0.00021641342035 | fail | 937 / 1006 | 3 |
| 4 | -0.000174268943481 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -3.72871518644e-05 (fail), W2 0.000168699783876 (pass), W3 -0.00021641342035 (fail), W4 -0.000174268943481 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000174268943481 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31793

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31794](#phase-31794) · [Follow 31795](#phase-31795)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.49428114592e-06 | fail | 921 / 1013 | 1 |
| 2 | 0.000195179897032 | pass | 930 / 1020 | 4 |
| 3 | -9.97017915989e-05 | fail | 937 / 1006 | 3 |
| 4 | -9.37205301456e-05 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.49428114592e-06 (fail), W2 0.000195179897032 (pass), W3 -9.97017915989e-05 (fail), W4 -9.37205301456e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.37205301456e-05 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31794

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: undetermined. [Parent 31793](#phase-31793) · [Follow 31796](#phase-31796)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 921 / 1013 | 1 |
| 2 | 0 | insufficient | 930 / 1020 | 4 |
| 3 | -0.166666666667 | insufficient | 937 / 1006 | 3 |
| 4 | undefined | insufficient | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0 (insufficient), W3 -0.166666666667 (insufficient), W4 undefined (insufficient). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 undefined (insufficient), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 80. UAD sphere (0.666666666667, 0.666666666667, 0.333333333333).

## Phase 31795

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31793](#phase-31793) · [Follow 31797](#phase-31797)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.56806578363e-06 | pass | 921 / 1013 | 1 |
| 2 | -1.71427693154e-06 | fail | 930 / 1020 | 4 |
| 3 | 8.68259060363e-06 | pass | 937 / 1006 | 3 |
| 4 | 2.23693145731e-06 | pass | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.56806578363e-06 (pass), W2 -1.71427693154e-06 (fail), W3 8.68259060363e-06 (pass), W4 2.23693145731e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 2.23693145731e-06 (pass), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31796

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31794](#phase-31794)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 8.91847206515e-05 | pass | 921 / 1013 | 1 |
| 2 | 0.000182734096112 | pass | 930 / 1020 | 4 |
| 3 | -2.19373425167e-06 | fail | 937 / 1006 | 3 |
| 4 | -0.000180788826334 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 8.91847206515e-05 (pass), W2 0.000182734096112 (pass), W3 -2.19373425167e-06 (fail), W4 -0.000180788826334 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000180788826334 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31797

K, 200 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31795](#phase-31795)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.0016932862e-05 | fail | 921 / 1013 | 1 |
| 2 | 0.000123757703113 | pass | 930 / 1020 | 4 |
| 3 | -0.000247762456923 | fail | 937 / 1006 | 3 |
| 4 | -0.000251721772422 | fail | 960 / 1037 | 0 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -7.0016932862e-05 (fail), W2 0.000123757703113 (pass), W3 -0.000247762456923 (fail), W4 -0.000251721772422 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000251721772422 (fail), with 960 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31798

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31799](#phase-31799) · [Follow 31800](#phase-31800)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.16308770902e-05 | fail | 994 / 1013 | 6 |
| 2 | 5.37259811486e-06 | pass | 998 / 1020 | 13 |
| 3 | -3.30869208534e-05 | fail | 987 / 1006 | 10 |
| 4 | -7.56876488741e-07 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.16308770902e-05 (fail), W2 5.37259811486e-06 (pass), W3 -3.30869208534e-05 (fail), W4 -7.56876488741e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.56876488741e-07 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31799

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31798](#phase-31798) · [Follow 31801](#phase-31801)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 994 / 1013 | 6 |
| 2 | 0.173076923077 | pass | 998 / 1020 | 13 |
| 3 | -0.125 | fail | 987 / 1006 | 10 |
| 4 | 0.1 | insufficient | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0.173076923077 (pass), W3 -0.125 (fail), W4 0.1 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.1 (insufficient), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 65. UAD sphere (0.957264957265, 0.273504273504, -0.0940170940171).

## Phase 31800

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31798](#phase-31798) · [Follow 31802](#phase-31802)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.04957505942e-06 | pass | 994 / 1013 | 6 |
| 2 | 3.76424283333e-10 | pass | 998 / 1020 | 13 |
| 3 | 1.53292664354e-06 | pass | 987 / 1006 | 10 |
| 4 | 1.73010585442e-07 | pass | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.04957505942e-06 (pass), W2 3.76424283333e-10 (pass), W3 1.53292664354e-06 (pass), W4 1.73010585442e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 1.73010585442e-07 (pass), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31801

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31799](#phase-31799)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.1573242022e-05 | fail | 994 / 1013 | 6 |
| 2 | -4.02984697166e-07 | fail | 998 / 1020 | 13 |
| 3 | -2.76474337823e-05 | fail | 987 / 1006 | 10 |
| 4 | -4.46846440076e-07 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.1573242022e-05 (fail), W2 -4.02984697166e-07 (fail), W3 -2.76474337823e-05 (fail), W4 -4.46846440076e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.46846440076e-07 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31802

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31800](#phase-31800)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.88575634813e-05 | fail | 994 / 1013 | 6 |
| 2 | -4.15538513756e-05 | fail | 998 / 1020 | 13 |
| 3 | -2.08291669713e-05 | fail | 987 / 1006 | 10 |
| 4 | -2.9331405335e-05 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -2.88575634813e-05 (fail), W2 -4.15538513756e-05 (fail), W3 -2.08291669713e-05 (fail), W4 -2.9331405335e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.9331405335e-05 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31803

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31804](#phase-31804) · [Follow 31805](#phase-31805)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.35785430851e-05 | fail | 994 / 1013 | 6 |
| 2 | 7.88219271686e-06 | pass | 998 / 1020 | 13 |
| 3 | -3.55443881565e-05 | fail | 987 / 1006 | 10 |
| 4 | -1.94974557412e-06 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.35785430851e-05 (fail), W2 7.88219271686e-06 (pass), W3 -3.55443881565e-05 (fail), W4 -1.94974557412e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.94974557412e-06 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31804

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31803](#phase-31803) · [Follow 31806](#phase-31806)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 994 / 1013 | 6 |
| 2 | 0.173076923077 | pass | 998 / 1020 | 13 |
| 3 | -0.125 | fail | 987 / 1006 | 10 |
| 4 | 0.1 | insufficient | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0.173076923077 (pass), W3 -0.125 (fail), W4 0.1 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.1 (insufficient), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 65. UAD sphere (0.957264957265, 0.273504273504, -0.0940170940171).

## Phase 31805

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31803](#phase-31803) · [Follow 31807](#phase-31807)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.29668885945e-06 | pass | 994 / 1013 | 6 |
| 2 | -1.3643480644e-07 | fail | 998 / 1020 | 13 |
| 3 | 1.76881821265e-06 | pass | 987 / 1006 | 10 |
| 4 | 3.25469978995e-07 | pass | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.29668885945e-06 (pass), W2 -1.3643480644e-07 (fail), W3 1.76881821265e-06 (pass), W4 3.25469978995e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.25469978995e-07 (pass), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31806

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31804](#phase-31804)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.6615224381e-05 | fail | 994 / 1013 | 6 |
| 2 | -3.70680336364e-06 | fail | 998 / 1020 | 13 |
| 3 | -5.11468569881e-05 | fail | 987 / 1006 | 10 |
| 4 | -9.33284311323e-06 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.6615224381e-05 (fail), W2 -3.70680336364e-06 (fail), W3 -5.11468569881e-05 (fail), W4 -9.33284311323e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.33284311323e-06 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31807

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31805](#phase-31805)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.915640716e-05 | fail | 994 / 1013 | 6 |
| 2 | -5.05461612995e-05 | fail | 998 / 1020 | 13 |
| 3 | -3.03337706726e-05 | fail | 987 / 1006 | 10 |
| 4 | -3.90406930653e-05 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -3.915640716e-05 (fail), W2 -5.05461612995e-05 (fail), W3 -3.03337706726e-05 (fail), W4 -3.90406930653e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.90406930653e-05 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31808

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31809](#phase-31809) · [Follow 31810](#phase-31810)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.13308132543e-05 | fail | 994 / 1013 | 6 |
| 2 | 7.03996961528e-06 | pass | 998 / 1020 | 13 |
| 3 | -4.42047943078e-05 | fail | 987 / 1006 | 10 |
| 4 | -7.4382714737e-06 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.13308132543e-05 (fail), W2 7.03996961528e-06 (pass), W3 -4.42047943078e-05 (fail), W4 -7.4382714737e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.4382714737e-06 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31809

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31808](#phase-31808) · [Follow 31811](#phase-31811)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.333333333333 | insufficient | 994 / 1013 | 6 |
| 2 | 0.0961538461538 | pass | 998 / 1020 | 13 |
| 3 | -0.125 | fail | 987 / 1006 | 10 |
| 4 | 0.1 | insufficient | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.333333333333 (insufficient), W2 0.0961538461538 (pass), W3 -0.125 (fail), W4 0.1 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.1 (insufficient), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 65. UAD sphere (0.957264957265, 0.273504273504, -0.0940170940171).

## Phase 31810

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31808](#phase-31808) · [Follow 31812](#phase-31812)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.38878468075e-06 | pass | 994 / 1013 | 6 |
| 2 | -3.16671165422e-07 | fail | 998 / 1020 | 13 |
| 3 | 2.21273172569e-06 | pass | 987 / 1006 | 10 |
| 4 | 3.39183892777e-07 | pass | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.38878468075e-06 (pass), W2 -3.16671165422e-07 (fail), W3 2.21273172569e-06 (pass), W4 3.39183892777e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 3.39183892777e-07 (pass), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31811

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31809](#phase-31809)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.67611992987e-05 | fail | 994 / 1013 | 6 |
| 2 | -9.91779391107e-06 | fail | 998 / 1020 | 13 |
| 3 | -5.93982540939e-05 | fail | 987 / 1006 | 10 |
| 4 | -2.05204521127e-05 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -4.67611992987e-05 (fail), W2 -9.91779391107e-06 (fail), W3 -5.93982540939e-05 (fail), W4 -2.05204521127e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.05204521127e-05 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31812

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31810](#phase-31810)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.20229632393e-05 | fail | 994 / 1013 | 6 |
| 2 | -8.09650694329e-05 | fail | 998 / 1020 | 13 |
| 3 | -5.23216352535e-05 | fail | 987 / 1006 | 10 |
| 4 | -4.60418151265e-05 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -4.20229632393e-05 (fail), W2 -8.09650694329e-05 (fail), W3 -5.23216352535e-05 (fail), W4 -4.60418151265e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.60418151265e-05 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31813

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31814](#phase-31814) · [Follow 31815](#phase-31815)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.77075881951e-05 | fail | 994 / 1013 | 6 |
| 2 | -3.66072921597e-06 | fail | 998 / 1020 | 13 |
| 3 | -3.30952004977e-05 | fail | 987 / 1006 | 10 |
| 4 | -3.72802068083e-06 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.77075881951e-05 (fail), W2 -3.66072921597e-06 (fail), W3 -3.30952004977e-05 (fail), W4 -3.72802068083e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.72802068083e-06 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31814

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31813](#phase-31813) · [Follow 31816](#phase-31816)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 994 / 1013 | 6 |
| 2 | 0.173076923077 | pass | 998 / 1020 | 13 |
| 3 | -0.125 | fail | 987 / 1006 | 10 |
| 4 | 0.1 | insufficient | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0.173076923077 (pass), W3 -0.125 (fail), W4 0.1 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.1 (insufficient), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 65. UAD sphere (0.957264957265, 0.273504273504, -0.0940170940171).

## Phase 31815

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31813](#phase-31813) · [Follow 31817](#phase-31817)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.56181134405e-06 | pass | 994 / 1013 | 6 |
| 2 | 7.6330951155e-07 | pass | 998 / 1020 | 13 |
| 3 | 1.53298548683e-06 | pass | 987 / 1006 | 10 |
| 4 | 4.23251843207e-07 | pass | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.56181134405e-06 (pass), W2 7.6330951155e-07 (pass), W3 1.53298548683e-06 (pass), W4 4.23251843207e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.23251843207e-07 (pass), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31816

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31814](#phase-31814)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.28304296446e-05 | fail | 994 / 1013 | 6 |
| 2 | -1.7795647614e-05 | fail | 998 / 1020 | 13 |
| 3 | -2.76518336074e-05 | fail | 987 / 1006 | 10 |
| 4 | -6.15752121447e-06 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.28304296446e-05 (fail), W2 -1.7795647614e-05 (fail), W3 -2.76518336074e-05 (fail), W4 -6.15752121447e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -6.15752121447e-06 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31817

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31815](#phase-31815)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000178794782623 | fail | 994 / 1013 | 6 |
| 2 | -0.000255770590949 | fail | 998 / 1020 | 13 |
| 3 | -0.000138427237659 | fail | 987 / 1006 | 10 |
| 4 | -0.000201404141376 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000178794782623 (fail), W2 -0.000255770590949 (fail), W3 -0.000138427237659 (fail), W4 -0.000201404141376 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000201404141376 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31818

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31819](#phase-31819) · [Follow 31820](#phase-31820)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.16308770902e-05 | fail | 994 / 1013 | 6 |
| 2 | 5.37259811486e-06 | pass | 998 / 1020 | 13 |
| 3 | -3.30869208534e-05 | fail | 987 / 1006 | 10 |
| 4 | -7.56876488741e-07 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.16308770902e-05 (fail), W2 5.37259811486e-06 (pass), W3 -3.30869208534e-05 (fail), W4 -7.56876488741e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.56876488741e-07 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31819

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31818](#phase-31818) · [Follow 31821](#phase-31821)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | insufficient | 994 / 1013 | 6 |
| 2 | 0.173076923077 | pass | 998 / 1020 | 13 |
| 3 | -0.125 | fail | 987 / 1006 | 10 |
| 4 | 0.1 | insufficient | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (insufficient), W2 0.173076923077 (pass), W3 -0.125 (fail), W4 0.1 (insufficient). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.1 (insufficient), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 65. UAD sphere (0.957264957265, 0.273504273504, -0.0940170940171).

## Phase 31820

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 31818](#phase-31818) · [Follow 31822](#phase-31822)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.04957505942e-06 | pass | 994 / 1013 | 6 |
| 2 | 3.76424283333e-10 | pass | 998 / 1020 | 13 |
| 3 | 1.53292664354e-06 | pass | 987 / 1006 | 10 |
| 4 | 1.73010585442e-07 | pass | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.04957505942e-06 (pass), W2 3.76424283333e-10 (pass), W3 1.53292664354e-06 (pass), W4 1.73010585442e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.73010585442e-07 (pass), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31821

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 31819](#phase-31819)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.1573242022e-05 | fail | 994 / 1013 | 6 |
| 2 | -4.02984697166e-07 | fail | 998 / 1020 | 13 |
| 3 | -2.76474337823e-05 | fail | 987 / 1006 | 10 |
| 4 | -4.46846440076e-07 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -1.1573242022e-05 (fail), W2 -4.02984697166e-07 (fail), W3 -2.76474337823e-05 (fail), W4 -4.46846440076e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.46846440076e-07 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31822

K, 200 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31820](#phase-31820)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.88575634813e-05 | fail | 994 / 1013 | 6 |
| 2 | -4.15538513756e-05 | fail | 998 / 1020 | 13 |
| 3 | -2.08291669713e-05 | fail | 987 / 1006 | 10 |
| 4 | -2.9331405335e-05 | fail | 1020 / 1037 | 5 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -2.88575634813e-05 (fail), W2 -4.15538513756e-05 (fail), W3 -2.08291669713e-05 (fail), W4 -2.9331405335e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.9331405335e-05 (fail), with 1020 events among 1037 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).
