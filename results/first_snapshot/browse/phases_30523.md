# First-snapshot water forecasts

## Phase 30523

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30524](#phase-30524) · [Follow 30525](#phase-30525)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.88628628508e-05 | fail | 3131 / 3609 | 148 |
| 2 | -0.0001166722744 | fail | 3067 / 3514 | 143 |
| 3 | 1.80380831976e-06 | pass | 3114 / 3580 | 157 |
| 4 | -0.000114878365913 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.88628628508e-05 (fail), W2 -0.0001166722744 (fail), W3 1.80380831976e-06 (pass), W4 -0.000114878365913 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000114878365913 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30524

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30523](#phase-30523) · [Follow 30526](#phase-30526)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0147522522523 | fail | 3131 / 3609 | 148 |
| 2 | -0.0170745920746 | fail | 3067 / 3514 | 143 |
| 3 | -0.0246815286624 | fail | 3114 / 3580 | 157 |
| 4 | -0.00619834710744 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0147522522523 (fail), W2 -0.0170745920746 (fail), W3 -0.0246815286624 (fail), W4 -0.00619834710744 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00619834710744 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30525

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30523](#phase-30523) · [Follow 30527](#phase-30527)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.40413707136e-07 | pass | 3131 / 3609 | 148 |
| 2 | 1.57831475167e-06 | pass | 3067 / 3514 | 143 |
| 3 | 2.34836385086e-06 | pass | 3114 / 3580 | 157 |
| 4 | 4.28958620212e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 5.40413707136e-07 (pass), W2 1.57831475167e-06 (pass), W3 2.34836385086e-06 (pass), W4 4.28958620212e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 4.28958620212e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30526

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30524](#phase-30524)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000253534715071 | fail | 3131 / 3609 | 148 |
| 2 | -0.000149921444972 | fail | 3067 / 3514 | 143 |
| 3 | -7.46306070435e-05 | fail | 3114 / 3580 | 157 |
| 4 | -0.00020653836036 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000253534715071 (fail), W2 -0.000149921444972 (fail), W3 -7.46306070435e-05 (fail), W4 -0.00020653836036 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00020653836036 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30527

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30525](#phase-30525)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.40025230778e-05 | fail | 3131 / 3609 | 148 |
| 2 | -0.000219793292916 | fail | 3067 / 3514 | 143 |
| 3 | -0.000135572507394 | fail | 3114 / 3580 | 157 |
| 4 | -0.000196391938711 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -9.40025230778e-05 (fail), W2 -0.000219793292916 (fail), W3 -0.000135572507394 (fail), W4 -0.000196391938711 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000196391938711 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30528

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30529](#phase-30529) · [Follow 30530](#phase-30530)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.78049166236e-05 | fail | 3131 / 3609 | 148 |
| 2 | -0.00015451854584 | fail | 3067 / 3514 | 143 |
| 3 | -5.66032198955e-06 | fail | 3114 / 3580 | 157 |
| 4 | -0.000106709376038 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.78049166236e-05 (fail), W2 -0.00015451854584 (fail), W3 -5.66032198955e-06 (fail), W4 -0.000106709376038 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000106709376038 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30529

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30528](#phase-30528) · [Follow 30531](#phase-30531)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0125 | fail | 3131 / 3609 | 148 |
| 2 | -0.0194055944056 | fail | 3067 / 3514 | 143 |
| 3 | -0.0230891719745 | fail | 3114 / 3580 | 157 |
| 4 | -0.00619834710744 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0125 (fail), W2 -0.0194055944056 (fail), W3 -0.0230891719745 (fail), W4 -0.00619834710744 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00619834710744 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30530

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30528](#phase-30528) · [Follow 30532](#phase-30532)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.2285309913e-07 | pass | 3131 / 3609 | 148 |
| 2 | 1.85144006133e-06 | pass | 3067 / 3514 | 143 |
| 3 | 2.86445868423e-06 | pass | 3114 / 3580 | 157 |
| 4 | 4.52765877925e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.2285309913e-07 (pass), W2 1.85144006133e-06 (pass), W3 2.86445868423e-06 (pass), W4 4.52765877925e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.52765877925e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30531

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30529](#phase-30529)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000263022951763 | fail | 3131 / 3609 | 148 |
| 2 | -0.000289546033123 | fail | 3067 / 3514 | 143 |
| 3 | -0.000107542057607 | fail | 3114 / 3580 | 157 |
| 4 | -0.000185164239858 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000263022951763 (fail), W2 -0.000289546033123 (fail), W3 -0.000107542057607 (fail), W4 -0.000185164239858 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000185164239858 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30532

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30530](#phase-30530)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.63033538871e-05 | fail | 3131 / 3609 | 148 |
| 2 | -0.000187781537185 | fail | 3067 / 3514 | 143 |
| 3 | -0.000122394900375 | fail | 3114 / 3580 | 157 |
| 4 | -0.000193376333498 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -9.63033538871e-05 (fail), W2 -0.000187781537185 (fail), W3 -0.000122394900375 (fail), W4 -0.000193376333498 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000193376333498 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30533

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30534](#phase-30534) · [Follow 30535](#phase-30535)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.06303005974e-05 | pass | 3131 / 3609 | 148 |
| 2 | 1.66909737001e-05 | pass | 3067 / 3514 | 143 |
| 3 | -8.30972625737e-05 | fail | 3114 / 3580 | 157 |
| 4 | -0.000236579374588 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 1.06303005974e-05 (pass), W2 1.66909737001e-05 (pass), W3 -8.30972625737e-05 (fail), W4 -0.000236579374588 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000236579374588 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 30534

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 30533](#phase-30533) · [Follow 30536](#phase-30536)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0136261261261 | fail | 3131 / 3609 | 148 |
| 2 | -0.0217365967366 | fail | 3067 / 3514 | 143 |
| 3 | 0.00291932059448 | pass | 3114 / 3580 | 157 |
| 4 | -0.0144628099174 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0136261261261 (fail), W2 -0.0217365967366 (fail), W3 0.00291932059448 (pass), W4 -0.0144628099174 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0144628099174 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30535

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30533](#phase-30533) · [Follow 30537](#phase-30537)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.60477592379e-07 | pass | 3131 / 3609 | 148 |
| 2 | 6.58497956987e-06 | pass | 3067 / 3514 | 143 |
| 3 | 2.90376550263e-06 | pass | 3114 / 3580 | 157 |
| 4 | 8.81652924881e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 4.60477592379e-07 (pass), W2 6.58497956987e-06 (pass), W3 2.90376550263e-06 (pass), W4 8.81652924881e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 8.81652924881e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30536

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30534](#phase-30534)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000394002482996 | fail | 3131 / 3609 | 148 |
| 2 | -0.000250200751472 | fail | 3067 / 3514 | 143 |
| 3 | -0.000181280461229 | fail | 3114 / 3580 | 157 |
| 4 | -0.000238250185817 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000394002482996 (fail), W2 -0.000250200751472 (fail), W3 -0.000181280461229 (fail), W4 -0.000238250185817 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000238250185817 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30537

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30535](#phase-30535)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00013445440056 | fail | 3131 / 3609 | 148 |
| 2 | -4.43321631748e-05 | fail | 3067 / 3514 | 143 |
| 3 | -0.00024046717285 | fail | 3114 / 3580 | 157 |
| 4 | -0.000302758091084 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.00013445440056 (fail), W2 -4.43321631748e-05 (fail), W3 -0.00024046717285 (fail), W4 -0.000302758091084 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000302758091084 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30538

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30539](#phase-30539) · [Follow 30540](#phase-30540)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.26914333571e-05 | fail | 3131 / 3609 | 148 |
| 2 | -0.000108674024815 | fail | 3067 / 3514 | 143 |
| 3 | -1.8678123815e-05 | fail | 3114 / 3580 | 157 |
| 4 | -0.000271114284621 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -7.26914333571e-05 (fail), W2 -0.000108674024815 (fail), W3 -1.8678123815e-05 (fail), W4 -0.000271114284621 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000271114284621 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30539

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30538](#phase-30538) · [Follow 30541](#phase-30541)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0125 | fail | 3131 / 3609 | 148 |
| 2 | -0.0164918414918 | fail | 3067 / 3514 | 143 |
| 3 | -0.0342356687898 | fail | 3114 / 3580 | 157 |
| 4 | -0.0144628099174 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0125 (fail), W2 -0.0164918414918 (fail), W3 -0.0342356687898 (fail), W4 -0.0144628099174 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0144628099174 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30540

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30538](#phase-30538) · [Follow 30542](#phase-30542)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.10429681184e-06 | pass | 3131 / 3609 | 148 |
| 2 | 1.85607239573e-06 | pass | 3067 / 3514 | 143 |
| 3 | 7.43076718375e-07 | pass | 3114 / 3580 | 157 |
| 4 | 3.72947561156e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.10429681184e-06 (pass), W2 1.85607239573e-06 (pass), W3 7.43076718375e-07 (pass), W4 3.72947561156e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.72947561156e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30541

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30539](#phase-30539)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000202579727064 | fail | 3131 / 3609 | 148 |
| 2 | -0.000250830375803 | fail | 3067 / 3514 | 143 |
| 3 | -0.000127441464284 | fail | 3114 / 3580 | 157 |
| 4 | -0.000579321534587 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000202579727064 (fail), W2 -0.000250830375803 (fail), W3 -0.000127441464284 (fail), W4 -0.000579321534587 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000579321534587 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30542

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30540](#phase-30540)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000508261646114 | pass | 3131 / 3609 | 148 |
| 2 | 0.000991543705482 | pass | 3067 / 3514 | 143 |
| 3 | 0.000772371919578 | pass | 3114 / 3580 | 157 |
| 4 | 0.000958973758163 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000508261646114 (pass), W2 0.000991543705482 (pass), W3 0.000772371919578 (pass), W4 0.000958973758163 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000958973758163 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30543

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30544](#phase-30544) · [Follow 30545](#phase-30545)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.47573601028e-05 | fail | 3131 / 3609 | 148 |
| 2 | -0.000224584078128 | fail | 3067 / 3514 | 143 |
| 3 | -5.22342673489e-05 | fail | 3114 / 3580 | 157 |
| 4 | -0.000148812806864 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.47573601028e-05 (fail), W2 -0.000224584078128 (fail), W3 -5.22342673489e-05 (fail), W4 -0.000148812806864 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000148812806864 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30544

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30543](#phase-30543) · [Follow 30546](#phase-30546)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0079954954955 | fail | 3131 / 3609 | 148 |
| 2 | -0.0229020979021 | fail | 3067 / 3514 | 143 |
| 3 | -0.0183121019108 | fail | 3114 / 3580 | 157 |
| 4 | -0.017217630854 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0079954954955 (fail), W2 -0.0229020979021 (fail), W3 -0.0183121019108 (fail), W4 -0.017217630854 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.017217630854 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30545

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30543](#phase-30543) · [Follow 30547](#phase-30547)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.21625033852e-07 | pass | 3131 / 3609 | 148 |
| 2 | 1.55020964652e-06 | pass | 3067 / 3514 | 143 |
| 3 | 5.80865794818e-08 | pass | 3114 / 3580 | 157 |
| 4 | 4.16389454029e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 4.21625033852e-07 (pass), W2 1.55020964652e-06 (pass), W3 5.80865794818e-08 (pass), W4 4.16389454029e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 4.16389454029e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30546

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30544](#phase-30544)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000109156266645 | fail | 3131 / 3609 | 148 |
| 2 | -0.000206928918688 | fail | 3067 / 3514 | 143 |
| 3 | -0.000169809967653 | fail | 3114 / 3580 | 157 |
| 4 | -0.000231167491317 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000109156266645 (fail), W2 -0.000206928918688 (fail), W3 -0.000169809967653 (fail), W4 -0.000231167491317 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000231167491317 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30547

Na, 200 ps, shell, original water absent with a new water present, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30545](#phase-30545)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.24853277499e-05 | fail | 3131 / 3609 | 148 |
| 2 | -0.000213629189131 | fail | 3067 / 3514 | 143 |
| 3 | -9.96383249383e-05 | fail | 3114 / 3580 | 157 |
| 4 | -0.000206861895434 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -7.24853277499e-05 (fail), W2 -0.000213629189131 (fail), W3 -9.96383249383e-05 (fail), W4 -0.000206861895434 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000206861895434 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30548

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30549](#phase-30549) · [Follow 30550](#phase-30550)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.64171839185e-05 | fail | 3145 / 3609 | 159 |
| 2 | 8.31909426602e-05 | pass | 3082 / 3514 | 157 |
| 3 | -5.42487420264e-05 | fail | 3129 / 3580 | 169 |
| 4 | -3.67908504012e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.64171839185e-05 (fail), W2 8.31909426602e-05 (pass), W3 -5.42487420264e-05 (fail), W4 -3.67908504012e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.67908504012e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30549

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30548](#phase-30548) · [Follow 30551](#phase-30551)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0350104821803 | pass | 3145 / 3609 | 159 |
| 2 | 0.0768577494692 | pass | 3082 / 3514 | 157 |
| 3 | 0.0379684418146 | pass | 3129 / 3580 | 169 |
| 4 | 0.0386419753086 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0350104821803 (pass), W2 0.0768577494692 (pass), W3 0.0379684418146 (pass), W4 0.0386419753086 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0386419753086 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30550

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30548](#phase-30548) · [Follow 30552](#phase-30552)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.89026563838e-08 | fail | 3145 / 3609 | 159 |
| 2 | 2.17083373742e-07 | pass | 3082 / 3514 | 157 |
| 3 | 7.43444862772e-07 | pass | 3129 / 3580 | 169 |
| 4 | 1.84001466957e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -6.89026563838e-08 (fail), W2 2.17083373742e-07 (pass), W3 7.43444862772e-07 (pass), W4 1.84001466957e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 1.84001466957e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30551

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 30549](#phase-30549)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.05125334733e-05 | fail | 3145 / 3609 | 159 |
| 2 | 8.13207985901e-05 | pass | 3082 / 3514 | 157 |
| 3 | 3.69216789773e-06 | pass | 3129 / 3580 | 169 |
| 4 | -1.28804806261e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -4.05125334733e-05 (fail), W2 8.13207985901e-05 (pass), W3 3.69216789773e-06 (pass), W4 -1.28804806261e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.28804806261e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 30552

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30550](#phase-30550)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.89468133442e-05 | pass | 3145 / 3609 | 159 |
| 2 | 0.000205284021716 | pass | 3082 / 3514 | 157 |
| 3 | 8.71155482438e-06 | pass | 3129 / 3580 | 169 |
| 4 | 3.90471469178e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 3.89468133442e-05 (pass), W2 0.000205284021716 (pass), W3 8.71155482438e-06 (pass), W4 3.90471469178e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 3.90471469178e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30553

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30554](#phase-30554) · [Follow 30555](#phase-30555)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.41863802327e-05 | fail | 3145 / 3609 | 159 |
| 2 | 8.76441397695e-05 | pass | 3082 / 3514 | 157 |
| 3 | -7.0520252395e-05 | fail | 3129 / 3580 | 169 |
| 4 | -4.28328424031e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -1.41863802327e-05 (fail), W2 8.76441397695e-05 (pass), W3 -7.0520252395e-05 (fail), W4 -4.28328424031e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.28328424031e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30554

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 30553](#phase-30553) · [Follow 30556](#phase-30556)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0407756813417 | pass | 3145 / 3609 | 159 |
| 2 | 0.0370488322718 | pass | 3082 / 3514 | 157 |
| 3 | -0.00246548323471 | fail | 3129 / 3580 | 169 |
| 4 | 0.0127160493827 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0407756813417 (pass), W2 0.0370488322718 (pass), W3 -0.00246548323471 (fail), W4 0.0127160493827 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0127160493827 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30555

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30553](#phase-30553) · [Follow 30557](#phase-30557)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.10435283742e-06 | pass | 3145 / 3609 | 159 |
| 2 | 2.6458501522e-07 | pass | 3082 / 3514 | 157 |
| 3 | -1.8642777384e-06 | fail | 3129 / 3580 | 169 |
| 4 | 3.34506222159e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.10435283742e-06 (pass), W2 2.6458501522e-07 (pass), W3 -1.8642777384e-06 (fail), W4 3.34506222159e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.34506222159e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30556

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30554](#phase-30554)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.80384151495e-05 | fail | 3145 / 3609 | 159 |
| 2 | 7.89557010506e-05 | pass | 3082 / 3514 | 157 |
| 3 | -1.89462283792e-05 | fail | 3129 / 3580 | 169 |
| 4 | -2.66275288769e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -2.80384151495e-05 (fail), W2 7.89557010506e-05 (pass), W3 -1.89462283792e-05 (fail), W4 -2.66275288769e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.66275288769e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30557

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30555](#phase-30555)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.19612461919e-05 | pass | 3145 / 3609 | 159 |
| 2 | 0.000215675132932 | pass | 3082 / 3514 | 157 |
| 3 | 2.54640175613e-05 | pass | 3129 / 3580 | 169 |
| 4 | 3.81783666953e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 4.19612461919e-05 (pass), W2 0.000215675132932 (pass), W3 2.54640175613e-05 (pass), W4 3.81783666953e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.81783666953e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30558

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30559](#phase-30559) · [Follow 30560](#phase-30560)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.23666290701e-05 | fail | 3145 / 3609 | 159 |
| 2 | 1.86631550354e-05 | pass | 3082 / 3514 | 157 |
| 3 | -2.30344281683e-05 | fail | 3129 / 3580 | 169 |
| 4 | -5.45395701015e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -4.23666290701e-05 (fail), W2 1.86631550354e-05 (pass), W3 -2.30344281683e-05 (fail), W4 -5.45395701015e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.45395701015e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30559

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 30558](#phase-30558) · [Follow 30561](#phase-30561)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00660377358491 | fail | 3145 / 3609 | 159 |
| 2 | 0.0756900212314 | pass | 3082 / 3514 | 157 |
| 3 | 0.0481262327416 | pass | 3129 / 3580 | 169 |
| 4 | 0.0108641975309 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.00660377358491 (fail), W2 0.0756900212314 (pass), W3 0.0481262327416 (pass), W4 0.0108641975309 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0108641975309 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30560

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30558](#phase-30558) · [Follow 30562](#phase-30562)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.62794931437e-07 | fail | 3145 / 3609 | 159 |
| 2 | -2.42274176669e-07 | fail | 3082 / 3514 | 157 |
| 3 | 6.33219939723e-07 | pass | 3129 / 3580 | 169 |
| 4 | 5.27182271151e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.62794931437e-07 (fail), W2 -2.42274176669e-07 (fail), W3 6.33219939723e-07 (pass), W4 5.27182271151e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 5.27182271151e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 30561

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30559](#phase-30559)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.75810836207e-05 | fail | 3145 / 3609 | 159 |
| 2 | -8.38435832498e-05 | fail | 3082 / 3514 | 157 |
| 3 | 3.68960823725e-05 | pass | 3129 / 3580 | 169 |
| 4 | -2.54475541687e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -7.75810836207e-05 (fail), W2 -8.38435832498e-05 (fail), W3 3.68960823725e-05 (pass), W4 -2.54475541687e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.54475541687e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30562

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30560](#phase-30560)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00012761240537 | pass | 3145 / 3609 | 159 |
| 2 | 0.000200450702933 | pass | 3082 / 3514 | 157 |
| 3 | 6.11364850402e-05 | pass | 3129 / 3580 | 169 |
| 4 | 4.24157877826e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00012761240537 (pass), W2 0.000200450702933 (pass), W3 6.11364850402e-05 (pass), W4 4.24157877826e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 4.24157877826e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30563

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30564](#phase-30564) · [Follow 30565](#phase-30565)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.32055838155e-05 | fail | 3145 / 3609 | 159 |
| 2 | 0.000257515979932 | pass | 3082 / 3514 | 157 |
| 3 | -5.0443395807e-05 | fail | 3129 / 3580 | 169 |
| 4 | -1.4080434148e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -5.32055838155e-05 (fail), W2 0.000257515979932 (pass), W3 -5.0443395807e-05 (fail), W4 -1.4080434148e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.4080434148e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30564

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30563](#phase-30563) · [Follow 30566](#phase-30566)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0350104821803 | pass | 3145 / 3609 | 159 |
| 2 | 0.0704883227176 | pass | 3082 / 3514 | 157 |
| 3 | 0.026134122288 | pass | 3129 / 3580 | 169 |
| 4 | 0.0386419753086 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0350104821803 (pass), W2 0.0704883227176 (pass), W3 0.026134122288 (pass), W4 0.0386419753086 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0386419753086 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30565

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30563](#phase-30563) · [Follow 30567](#phase-30567)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.25014820362e-06 | fail | 3145 / 3609 | 159 |
| 2 | 2.0239778938e-06 | pass | 3082 / 3514 | 157 |
| 3 | -2.01597009949e-06 | fail | 3129 / 3580 | 169 |
| 4 | 3.15720278485e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.25014820362e-06 (fail), W2 2.0239778938e-06 (pass), W3 -2.01597009949e-06 (fail), W4 3.15720278485e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.15720278485e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30566

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 30564](#phase-30564)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.84764703499e-05 | fail | 3145 / 3609 | 159 |
| 2 | 0.000215245866115 | pass | 3082 / 3514 | 157 |
| 3 | -4.70240458172e-05 | fail | 3129 / 3580 | 169 |
| 4 | 1.58046266602e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.84764703499e-05 (fail), W2 0.000215245866115 (pass), W3 -4.70240458172e-05 (fail), W4 1.58046266602e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.58046266602e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30567

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30565](#phase-30565)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000526994282147 | pass | 3145 / 3609 | 159 |
| 2 | 0.00102926940465 | pass | 3082 / 3514 | 157 |
| 3 | 0.000764567579931 | pass | 3129 / 3580 | 169 |
| 4 | 0.000925099577925 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000526994282147 (pass), W2 0.00102926940465 (pass), W3 0.000764567579931 (pass), W4 0.000925099577925 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000925099577925 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30568

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30569](#phase-30569) · [Follow 30570](#phase-30570)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.55645174413e-05 | fail | 3145 / 3609 | 159 |
| 2 | 6.3199670743e-05 | pass | 3082 / 3514 | 157 |
| 3 | -4.73766747216e-05 | fail | 3129 / 3580 | 169 |
| 4 | -2.91909234428e-06 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.55645174413e-05 (fail), W2 6.3199670743e-05 (pass), W3 -4.73766747216e-05 (fail), W4 -2.91909234428e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.91909234428e-06 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30569

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30568](#phase-30568) · [Follow 30571](#phase-30571)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0412997903564 | pass | 3145 / 3609 | 159 |
| 2 | 0.0577494692144 | pass | 3082 / 3514 | 157 |
| 3 | 0.026134122288 | pass | 3129 / 3580 | 169 |
| 4 | 0.0312345679012 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0412997903564 (pass), W2 0.0577494692144 (pass), W3 0.026134122288 (pass), W4 0.0312345679012 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0312345679012 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30570

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30568](#phase-30568) · [Follow 30572](#phase-30572)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.7632845471e-08 | fail | 3145 / 3609 | 159 |
| 2 | 3.07568148613e-07 | pass | 3082 / 3514 | 157 |
| 3 | 1.64807906814e-07 | pass | 3129 / 3580 | 169 |
| 4 | 1.78334836383e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -7.7632845471e-08 (fail), W2 3.07568148613e-07 (pass), W3 1.64807906814e-07 (pass), W4 1.78334836383e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.78334836383e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30571

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30569](#phase-30569)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.962785438e-05 | fail | 3145 / 3609 | 159 |
| 2 | 3.45293019324e-06 | pass | 3082 / 3514 | 157 |
| 3 | -1.41886449299e-05 | fail | 3129 / 3580 | 169 |
| 4 | -9.4953082716e-06 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -4.962785438e-05 (fail), W2 3.45293019324e-06 (pass), W3 -1.41886449299e-05 (fail), W4 -9.4953082716e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.4953082716e-06 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30572

Na, 200 ps, shell, original water absent at the endpoint, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

2 of four windows passed. Four-window answer: no. [Parent 30570](#phase-30570)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.2390898043e-05 | pass | 3145 / 3609 | 159 |
| 2 | 0.00023945445775 | pass | 3082 / 3514 | 157 |
| 3 | -3.36668180323e-05 | fail | 3129 / 3580 | 169 |
| 4 | -3.78807300454e-05 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 3.2390898043e-05 (pass), W2 0.00023945445775 (pass), W3 -3.36668180323e-05 (fail), W4 -3.78807300454e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.78807300454e-05 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).
