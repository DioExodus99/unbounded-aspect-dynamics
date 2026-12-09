# First-snapshot water forecasts

## Phase 29273

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29274](#phase-29274) · [Follow 29275](#phase-29275)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000416131027789 | pass | 716 / 916 | 15 |
| 2 | 0.000318083213678 | pass | 694 / 878 | 22 |
| 3 | 0.000583450517801 | pass | 707 / 903 | 17 |
| 4 | 0.000671620999064 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000416131027789 (pass), W2 0.000318083213678 (pass), W3 0.000583450517801 (pass), W4 0.000671620999064 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000671620999064 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29274

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 29273](#phase-29273) · [Follow 29276](#phase-29276)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.133333333333 | pass | 716 / 916 | 15 |
| 2 | 0.0795454545455 | pass | 694 / 878 | 22 |
| 3 | -0.0147058823529 | fail | 707 / 903 | 17 |
| 4 | -0.0138888888889 | fail | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.133333333333 (pass), W2 0.0795454545455 (pass), W3 -0.0147058823529 (fail), W4 -0.0138888888889 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0138888888889 (fail), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29275

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29273](#phase-29273) · [Follow 29277](#phase-29277)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.4389783068e-06 | pass | 716 / 916 | 15 |
| 2 | 2.09383323902e-06 | pass | 694 / 878 | 22 |
| 3 | 1.6901941296e-06 | pass | 707 / 903 | 17 |
| 4 | -3.59108419736e-07 | fail | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.4389783068e-06 (pass), W2 2.09383323902e-06 (pass), W3 1.6901941296e-06 (pass), W4 -3.59108419736e-07 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.59108419736e-07 (fail), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29276

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29274](#phase-29274)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000369488004039 | pass | 716 / 916 | 15 |
| 2 | 0.000140016483983 | pass | 694 / 878 | 22 |
| 3 | 0.000734426642417 | pass | 707 / 903 | 17 |
| 4 | 0.000896167122598 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000369488004039 (pass), W2 0.000140016483983 (pass), W3 0.000734426642417 (pass), W4 0.000896167122598 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000896167122598 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29277

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29275](#phase-29275)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000197628511843 | pass | 716 / 916 | 15 |
| 2 | 8.62868231522e-05 | pass | 694 / 878 | 22 |
| 3 | 0.000222077997869 | pass | 707 / 903 | 17 |
| 4 | 0.000401881606598 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000197628511843 (pass), W2 8.62868231522e-05 (pass), W3 0.000222077997869 (pass), W4 0.000401881606598 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000401881606598 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29278

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29279](#phase-29279) · [Follow 29280](#phase-29280)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000437856384778 | pass | 716 / 916 | 15 |
| 2 | 0.000262062887378 | pass | 694 / 878 | 22 |
| 3 | 0.000505674786518 | pass | 707 / 903 | 17 |
| 4 | 0.000762387241857 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000437856384778 (pass), W2 0.000262062887378 (pass), W3 0.000505674786518 (pass), W4 0.000762387241857 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000762387241857 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29279

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 29278](#phase-29278) · [Follow 29281](#phase-29281)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.133333333333 | pass | 716 / 916 | 15 |
| 2 | 0.0795454545455 | pass | 694 / 878 | 22 |
| 3 | -0.0147058823529 | fail | 707 / 903 | 17 |
| 4 | -0.0138888888889 | fail | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.133333333333 (pass), W2 0.0795454545455 (pass), W3 -0.0147058823529 (fail), W4 -0.0138888888889 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0138888888889 (fail), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29280

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29278](#phase-29278) · [Follow 29282](#phase-29282)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.00199260231e-06 | pass | 716 / 916 | 15 |
| 2 | 1.34560803673e-06 | pass | 694 / 878 | 22 |
| 3 | 3.54490289516e-06 | pass | 707 / 903 | 17 |
| 4 | -1.31256090336e-05 | fail | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.00199260231e-06 (pass), W2 1.34560803673e-06 (pass), W3 3.54490289516e-06 (pass), W4 -1.31256090336e-05 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.31256090336e-05 (fail), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29281

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29279](#phase-29279)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00048921575028 | pass | 716 / 916 | 15 |
| 2 | 4.68362850789e-05 | pass | 694 / 878 | 22 |
| 3 | 0.000591853927341 | pass | 707 / 903 | 17 |
| 4 | 0.0009962272718 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00048921575028 (pass), W2 4.68362850789e-05 (pass), W3 0.000591853927341 (pass), W4 0.0009962272718 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0009962272718 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29282

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29280](#phase-29280)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000185518000473 | pass | 716 / 916 | 15 |
| 2 | 7.20690443183e-05 | pass | 694 / 878 | 22 |
| 3 | 0.000195870470827 | pass | 707 / 903 | 17 |
| 4 | 0.000413076113912 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000185518000473 (pass), W2 7.20690443183e-05 (pass), W3 0.000195870470827 (pass), W4 0.000413076113912 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000413076113912 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29283

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29284](#phase-29284) · [Follow 29285](#phase-29285)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.64746574461e-05 | fail | 716 / 916 | 15 |
| 2 | -0.000170291359794 | fail | 694 / 878 | 22 |
| 3 | -9.70360544845e-05 | fail | 707 / 903 | 17 |
| 4 | 0.00023212527563 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -5.64746574461e-05 (fail), W2 -0.000170291359794 (fail), W3 -9.70360544845e-05 (fail), W4 0.00023212527563 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00023212527563 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29284

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29283](#phase-29283) · [Follow 29286](#phase-29286)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.133333333333 | pass | 716 / 916 | 15 |
| 2 | 0.0568181818182 | pass | 694 / 878 | 22 |
| 3 | -0.0147058823529 | fail | 707 / 903 | 17 |
| 4 | 0.0138888888889 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.133333333333 (pass), W2 0.0568181818182 (pass), W3 -0.0147058823529 (fail), W4 0.0138888888889 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0138888888889 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29285

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29283](#phase-29283) · [Follow 29287](#phase-29287)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.49282744348e-06 | pass | 716 / 916 | 15 |
| 2 | -5.48585649325e-06 | fail | 694 / 878 | 22 |
| 3 | 4.06228298126e-06 | pass | 707 / 903 | 17 |
| 4 | 1.77645490072e-06 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.49282744348e-06 (pass), W2 -5.48585649325e-06 (fail), W3 4.06228298126e-06 (pass), W4 1.77645490072e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 1.77645490072e-06 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29286

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 29284](#phase-29284)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000382691688968 | pass | 716 / 916 | 15 |
| 2 | -0.000414610720954 | fail | 694 / 878 | 22 |
| 3 | 0.0004227414758 | pass | 707 / 903 | 17 |
| 4 | 0.000822224464717 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000382691688968 (pass), W2 -0.000414610720954 (fail), W3 0.0004227414758 (pass), W4 0.000822224464717 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000822224464717 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29287

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29285](#phase-29285)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000226586675078 | pass | 716 / 916 | 15 |
| 2 | -0.000329660954419 | fail | 694 / 878 | 22 |
| 3 | 0.000267656593328 | pass | 707 / 903 | 17 |
| 4 | 0.000589583190085 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000226586675078 (pass), W2 -0.000329660954419 (fail), W3 0.000267656593328 (pass), W4 0.000589583190085 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000589583190085 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29288

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29289](#phase-29289) · [Follow 29290](#phase-29290)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 8.26832641131e-05 | pass | 716 / 916 | 15 |
| 2 | 0.000378184958384 | pass | 694 / 878 | 22 |
| 3 | 9.15865166754e-05 | pass | 707 / 903 | 17 |
| 4 | 0.00064346461915 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 8.26832641131e-05 (pass), W2 0.000378184958384 (pass), W3 9.15865166754e-05 (pass), W4 0.00064346461915 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00064346461915 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29289

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 29288](#phase-29288) · [Follow 29291](#phase-29291)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 716 / 916 | 15 |
| 2 | 0.0340909090909 | pass | 694 / 878 | 22 |
| 3 | -0.0441176470588 | fail | 707 / 903 | 17 |
| 4 | 0.0138888888889 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0.0340909090909 (pass), W3 -0.0441176470588 (fail), W4 0.0138888888889 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0138888888889 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 29290

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29288](#phase-29288) · [Follow 29292](#phase-29292)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.03622671901e-06 | pass | 716 / 916 | 15 |
| 2 | -9.74082283995e-06 | fail | 694 / 878 | 22 |
| 3 | 1.60790316496e-05 | pass | 707 / 903 | 17 |
| 4 | 3.95153663678e-06 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 3.03622671901e-06 (pass), W2 -9.74082283995e-06 (fail), W3 1.60790316496e-05 (pass), W4 3.95153663678e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.95153663678e-06 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29291

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29289](#phase-29289)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000266256040047 | fail | 716 / 916 | 15 |
| 2 | 0.000218826171524 | pass | 694 / 878 | 22 |
| 3 | -3.84641988101e-05 | fail | 707 / 903 | 17 |
| 4 | 0.00115297431807 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000266256040047 (fail), W2 0.000218826171524 (pass), W3 -3.84641988101e-05 (fail), W4 0.00115297431807 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00115297431807 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 29292

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29290](#phase-29290)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00367767868758 | pass | 716 / 916 | 15 |
| 2 | 0.00262177848835 | pass | 694 / 878 | 22 |
| 3 | 0.003171130136 | pass | 707 / 903 | 17 |
| 4 | 0.00401381141861 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00367767868758 (pass), W2 0.00262177848835 (pass), W3 0.003171130136 (pass), W4 0.00401381141861 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00401381141861 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29293

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29294](#phase-29294) · [Follow 29295](#phase-29295)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000416131027789 | pass | 716 / 916 | 15 |
| 2 | 0.000318083213678 | pass | 694 / 878 | 22 |
| 3 | 0.000583450517801 | pass | 707 / 903 | 17 |
| 4 | 0.000671620999064 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000416131027789 (pass), W2 0.000318083213678 (pass), W3 0.000583450517801 (pass), W4 0.000671620999064 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000671620999064 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29294

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 29293](#phase-29293) · [Follow 29296](#phase-29296)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.133333333333 | pass | 716 / 916 | 15 |
| 2 | 0.0795454545455 | pass | 694 / 878 | 22 |
| 3 | -0.0147058823529 | fail | 707 / 903 | 17 |
| 4 | -0.0138888888889 | fail | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.133333333333 (pass), W2 0.0795454545455 (pass), W3 -0.0147058823529 (fail), W4 -0.0138888888889 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0138888888889 (fail), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29295

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29293](#phase-29293) · [Follow 29297](#phase-29297)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.4389783068e-06 | pass | 716 / 916 | 15 |
| 2 | 2.09383323902e-06 | pass | 694 / 878 | 22 |
| 3 | 1.6901941296e-06 | pass | 707 / 903 | 17 |
| 4 | -3.59108419736e-07 | fail | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.4389783068e-06 (pass), W2 2.09383323902e-06 (pass), W3 1.6901941296e-06 (pass), W4 -3.59108419736e-07 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.59108419736e-07 (fail), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29296

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29294](#phase-29294)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000369488004039 | pass | 716 / 916 | 15 |
| 2 | 0.000140016483983 | pass | 694 / 878 | 22 |
| 3 | 0.000734426642417 | pass | 707 / 903 | 17 |
| 4 | 0.000896167122598 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000369488004039 (pass), W2 0.000140016483983 (pass), W3 0.000734426642417 (pass), W4 0.000896167122598 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000896167122598 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29297

Na, 50 ps, cone, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29295](#phase-29295)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000197628511843 | pass | 716 / 916 | 15 |
| 2 | 8.62868231522e-05 | pass | 694 / 878 | 22 |
| 3 | 0.000222077997869 | pass | 707 / 903 | 17 |
| 4 | 0.000401881606598 | pass | 677 / 884 | 18 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000197628511843 (pass), W2 8.62868231522e-05 (pass), W3 0.000222077997869 (pass), W4 0.000401881606598 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000401881606598 (pass), with 677 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29298

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29299](#phase-29299) · [Follow 29300](#phase-29300)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.07429563435e-06 | fail | 780 / 916 | 39 |
| 2 | -6.49430803824e-06 | fail | 743 / 878 | 36 |
| 3 | -3.80835522265e-06 | fail | 761 / 903 | 35 |
| 4 | -2.99097158754e-06 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.07429563435e-06 (fail), W2 -6.49430803824e-06 (fail), W3 -3.80835522265e-06 (fail), W4 -2.99097158754e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.99097158754e-06 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29299

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29298](#phase-29298) · [Follow 29301](#phase-29301)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0641025641026 | fail | 780 / 916 | 39 |
| 2 | -0.0347222222222 | fail | 743 / 878 | 36 |
| 3 | -0.0428571428571 | fail | 761 / 903 | 35 |
| 4 | 0.0609756097561 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0641025641026 (fail), W2 -0.0347222222222 (fail), W3 -0.0428571428571 (fail), W4 0.0609756097561 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0609756097561 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29300

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29298](#phase-29298) · [Follow 29302](#phase-29302)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.11729641114e-09 | pass | 780 / 916 | 39 |
| 2 | 1.61331327638e-08 | pass | 743 / 878 | 36 |
| 3 | 3.65476247892e-09 | pass | 761 / 903 | 35 |
| 4 | 3.36701744638e-09 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 6.11729641114e-09 (pass), W2 1.61331327638e-08 (pass), W3 3.65476247892e-09 (pass), W4 3.36701744638e-09 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 3.36701744638e-09 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29301

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 29299](#phase-29299)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.58160304319e-05 | fail | 780 / 916 | 39 |
| 2 | -5.16508225501e-05 | fail | 743 / 878 | 36 |
| 3 | -2.29359549302e-05 | fail | 761 / 903 | 35 |
| 4 | -5.32816881992e-06 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -2.58160304319e-05 (fail), W2 -5.16508225501e-05 (fail), W3 -2.29359549302e-05 (fail), W4 -5.32816881992e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.32816881992e-06 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29302

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29300](#phase-29300)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.25800621943e-05 | pass | 780 / 916 | 39 |
| 2 | 3.41571102149e-05 | pass | 743 / 878 | 36 |
| 3 | 2.09102524393e-05 | pass | 761 / 903 | 35 |
| 4 | -1.03777020369e-05 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 2.25800621943e-05 (pass), W2 3.41571102149e-05 (pass), W3 2.09102524393e-05 (pass), W4 -1.03777020369e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.03777020369e-05 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29303

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29304](#phase-29304) · [Follow 29305](#phase-29305)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.51523601218e-05 | fail | 780 / 916 | 39 |
| 2 | -6.01227143588e-06 | fail | 743 / 878 | 36 |
| 3 | 1.9348978175e-05 | pass | 761 / 903 | 35 |
| 4 | 1.65891958196e-05 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -5.51523601218e-05 (fail), W2 -6.01227143588e-06 (fail), W3 1.9348978175e-05 (pass), W4 1.65891958196e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.65891958196e-05 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29304

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29303](#phase-29303) · [Follow 29306](#phase-29306)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0384615384615 | pass | 780 / 916 | 39 |
| 2 | -0.00694444444444 | fail | 743 / 878 | 36 |
| 3 | 0.0714285714286 | pass | 761 / 903 | 35 |
| 4 | 0.0121951219512 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0384615384615 (pass), W2 -0.00694444444444 (fail), W3 0.0714285714286 (pass), W4 0.0121951219512 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0121951219512 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29305

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29303](#phase-29303) · [Follow 29307](#phase-29307)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.16809181081e-07 | pass | 780 / 916 | 39 |
| 2 | 3.33460710572e-06 | pass | 743 / 878 | 36 |
| 3 | 2.33898461017e-06 | pass | 761 / 903 | 35 |
| 4 | -7.99946280068e-07 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 9.16809181081e-07 (pass), W2 3.33460710572e-06 (pass), W3 2.33898461017e-06 (pass), W4 -7.99946280068e-07 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.99946280068e-07 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29306

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 29304](#phase-29304)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.62291208395e-05 | fail | 780 / 916 | 39 |
| 2 | -7.16444416714e-05 | fail | 743 / 878 | 36 |
| 3 | -1.13765292804e-06 | fail | 761 / 903 | 35 |
| 4 | 1.58719598867e-05 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -6.62291208395e-05 (fail), W2 -7.16444416714e-05 (fail), W3 -1.13765292804e-06 (fail), W4 1.58719598867e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.58719598867e-05 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29307

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29305](#phase-29305)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.91316574839e-05 | pass | 780 / 916 | 39 |
| 2 | 2.91703546557e-05 | pass | 743 / 878 | 36 |
| 3 | 2.32298764122e-05 | pass | 761 / 903 | 35 |
| 4 | -1.24094246563e-06 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 2.91316574839e-05 (pass), W2 2.91703546557e-05 (pass), W3 2.32298764122e-05 (pass), W4 -1.24094246563e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.24094246563e-06 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29308

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29309](#phase-29309) · [Follow 29310](#phase-29310)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.9126191987e-05 | pass | 780 / 916 | 39 |
| 2 | -5.62091778371e-05 | fail | 743 / 878 | 36 |
| 3 | 7.78743922948e-05 | pass | 761 / 903 | 35 |
| 4 | -6.81642772811e-05 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 4.9126191987e-05 (pass), W2 -5.62091778371e-05 (fail), W3 7.78743922948e-05 (pass), W4 -6.81642772811e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -6.81642772811e-05 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29309

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 29308](#phase-29308) · [Follow 29311](#phase-29311)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.141025641026 | pass | 780 / 916 | 39 |
| 2 | -0.118055555556 | fail | 743 / 878 | 36 |
| 3 | 0.157142857143 | pass | 761 / 903 | 35 |
| 4 | -0.109756097561 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.141025641026 (pass), W2 -0.118055555556 (fail), W3 0.157142857143 (pass), W4 -0.109756097561 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.109756097561 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29310

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29308](#phase-29308) · [Follow 29312](#phase-29312)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.67401506165e-07 | pass | 780 / 916 | 39 |
| 2 | -2.93845911078e-08 | fail | 743 / 878 | 36 |
| 3 | -1.66587684774e-07 | fail | 761 / 903 | 35 |
| 4 | 1.89303124657e-07 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.67401506165e-07 (pass), W2 -2.93845911078e-08 (fail), W3 -1.66587684774e-07 (fail), W4 1.89303124657e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 1.89303124657e-07 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 28. UAD sphere (0.648648648649, 0.216216216216, -0.72972972973).

## Phase 29311

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29309](#phase-29309)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.02775981236e-05 | pass | 780 / 916 | 39 |
| 2 | -0.000166654647514 | fail | 743 / 878 | 36 |
| 3 | 0.000100287818393 | pass | 761 / 903 | 35 |
| 4 | -7.61390465522e-05 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 7.02775981236e-05 (pass), W2 -0.000166654647514 (fail), W3 0.000100287818393 (pass), W4 -7.61390465522e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.61390465522e-05 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29312

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29310](#phase-29310)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000217189513515 | pass | 780 / 916 | 39 |
| 2 | 0.000184710844933 | pass | 743 / 878 | 36 |
| 3 | -8.88213120691e-05 | fail | 761 / 903 | 35 |
| 4 | 6.20099574442e-05 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000217189513515 (pass), W2 0.000184710844933 (pass), W3 -8.88213120691e-05 (fail), W4 6.20099574442e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 6.20099574442e-05 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29313

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29314](#phase-29314) · [Follow 29315](#phase-29315)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.77070673353e-05 | pass | 780 / 916 | 39 |
| 2 | 8.90576636113e-05 | pass | 743 / 878 | 36 |
| 3 | 1.28254242266e-05 | pass | 761 / 903 | 35 |
| 4 | 9.23397561142e-05 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 4.77070673353e-05 (pass), W2 8.90576636113e-05 (pass), W3 1.28254242266e-05 (pass), W4 9.23397561142e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.23397561142e-05 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29314

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29313](#phase-29313) · [Follow 29316](#phase-29316)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0641025641026 | pass | 780 / 916 | 39 |
| 2 | 0.00694444444444 | pass | 743 / 878 | 36 |
| 3 | 0.0571428571429 | pass | 761 / 903 | 35 |
| 4 | 0.0365853658537 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0641025641026 (pass), W2 0.00694444444444 (pass), W3 0.0571428571429 (pass), W4 0.0365853658537 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0365853658537 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29315

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29313](#phase-29313) · [Follow 29317](#phase-29317)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.31168750745e-06 | pass | 780 / 916 | 39 |
| 2 | -6.05023300842e-06 | fail | 743 / 878 | 36 |
| 3 | 9.97835178509e-06 | pass | 761 / 903 | 35 |
| 4 | 4.74766231913e-06 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.31168750745e-06 (pass), W2 -6.05023300842e-06 (fail), W3 9.97835178509e-06 (pass), W4 4.74766231913e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.74766231913e-06 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 29316

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29314](#phase-29314)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000111918522342 | fail | 780 / 916 | 39 |
| 2 | -2.04805658799e-05 | fail | 743 / 878 | 36 |
| 3 | 4.59570950455e-05 | pass | 761 / 903 | 35 |
| 4 | 7.28057841372e-07 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000111918522342 (fail), W2 -2.04805658799e-05 (fail), W3 4.59570950455e-05 (pass), W4 7.28057841372e-07 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 7.28057841372e-07 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 29317

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29315](#phase-29315)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00104080877332 | pass | 780 / 916 | 39 |
| 2 | 0.000731503279566 | pass | 743 / 878 | 36 |
| 3 | 0.000982894154 | pass | 761 / 903 | 35 |
| 4 | 0.0011270175599 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00104080877332 (pass), W2 0.000731503279566 (pass), W3 0.000982894154 (pass), W4 0.0011270175599 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0011270175599 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29318

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29319](#phase-29319) · [Follow 29320](#phase-29320)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.07429563435e-06 | fail | 780 / 916 | 39 |
| 2 | -6.49430803824e-06 | fail | 743 / 878 | 36 |
| 3 | -3.80835522265e-06 | fail | 761 / 903 | 35 |
| 4 | -2.99097158754e-06 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.07429563435e-06 (fail), W2 -6.49430803824e-06 (fail), W3 -3.80835522265e-06 (fail), W4 -2.99097158754e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.99097158754e-06 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29319

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 29318](#phase-29318) · [Follow 29321](#phase-29321)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0641025641026 | fail | 780 / 916 | 39 |
| 2 | -0.0347222222222 | fail | 743 / 878 | 36 |
| 3 | -0.0428571428571 | fail | 761 / 903 | 35 |
| 4 | 0.0609756097561 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0641025641026 (fail), W2 -0.0347222222222 (fail), W3 -0.0428571428571 (fail), W4 0.0609756097561 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0609756097561 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 29320

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29318](#phase-29318) · [Follow 29322](#phase-29322)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.11729641114e-09 | pass | 780 / 916 | 39 |
| 2 | 1.61331327638e-08 | pass | 743 / 878 | 36 |
| 3 | 3.65476247892e-09 | pass | 761 / 903 | 35 |
| 4 | 3.36701744638e-09 | pass | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 6.11729641114e-09 (pass), W2 1.61331327638e-08 (pass), W3 3.65476247892e-09 (pass), W4 3.36701744638e-09 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 3.36701744638e-09 (pass), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29321

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 29319](#phase-29319)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.58160304319e-05 | fail | 780 / 916 | 39 |
| 2 | -5.16508225501e-05 | fail | 743 / 878 | 36 |
| 3 | -2.29359549302e-05 | fail | 761 / 903 | 35 |
| 4 | -5.32816881992e-06 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -2.58160304319e-05 (fail), W2 -5.16508225501e-05 (fail), W3 -2.29359549302e-05 (fail), W4 -5.32816881992e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.32816881992e-06 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29322

Na, 50 ps, cone, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 29320](#phase-29320)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.25800621943e-05 | pass | 780 / 916 | 39 |
| 2 | 3.41571102149e-05 | pass | 743 / 878 | 36 |
| 3 | 2.09102524393e-05 | pass | 761 / 903 | 35 |
| 4 | -1.03777020369e-05 | fail | 742 / 884 | 41 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 2.25800621943e-05 (pass), W2 3.41571102149e-05 (pass), W3 2.09102524393e-05 (pass), W4 -1.03777020369e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.03777020369e-05 (fail), with 742 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).
