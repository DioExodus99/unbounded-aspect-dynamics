# First-snapshot water forecasts

## Phase 30423

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30424](#phase-30424) · [Follow 30425](#phase-30425)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.17876392544e-05 | fail | 3131 / 3609 | 148 |
| 2 | 4.28390919112e-05 | pass | 3067 / 3514 | 143 |
| 3 | -5.59036470644e-05 | fail | 3114 / 3580 | 157 |
| 4 | -2.29414868316e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.17876392544e-05 (fail), W2 4.28390919112e-05 (pass), W3 -5.59036470644e-05 (fail), W4 -2.29414868316e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.29414868316e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30424

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30423](#phase-30423) · [Follow 30426](#phase-30426)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0324887387387 | pass | 3131 / 3609 | 148 |
| 2 | 0.0508158508159 | pass | 3067 / 3514 | 143 |
| 3 | 0.00636942675159 | pass | 3114 / 3580 | 157 |
| 4 | 0.0276170798898 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0324887387387 (pass), W2 0.0508158508159 (pass), W3 0.00636942675159 (pass), W4 0.0276170798898 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0276170798898 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30425

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30423](#phase-30423) · [Follow 30427](#phase-30427)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.01364158878e-08 | pass | 3131 / 3609 | 148 |
| 2 | 2.01937801403e-07 | pass | 3067 / 3514 | 143 |
| 3 | 6.86481896766e-07 | pass | 3114 / 3580 | 157 |
| 4 | 1.74049816541e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 5.01364158878e-08 (pass), W2 2.01937801403e-07 (pass), W3 6.86481896766e-07 (pass), W4 1.74049816541e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 1.74049816541e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30426

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30424](#phase-30424)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.47911946467e-05 | fail | 3131 / 3609 | 148 |
| 2 | 4.97303259867e-05 | pass | 3067 / 3514 | 143 |
| 3 | -9.12142289176e-06 | fail | 3114 / 3580 | 157 |
| 4 | -2.28663856207e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.47911946467e-05 (fail), W2 4.97303259867e-05 (pass), W3 -9.12142289176e-06 (fail), W4 -2.28663856207e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.28663856207e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30427

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30425](#phase-30425)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.19597417058e-05 | pass | 3131 / 3609 | 148 |
| 2 | 0.000115268122748 | pass | 3067 / 3514 | 143 |
| 3 | 2.59554435498e-05 | pass | 3114 / 3580 | 157 |
| 4 | 9.30728304094e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 4.19597417058e-05 (pass), W2 0.000115268122748 (pass), W3 2.59554435498e-05 (pass), W4 9.30728304094e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 9.30728304094e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30428

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30429](#phase-30429) · [Follow 30430](#phase-30430)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.00156418589e-05 | fail | 3131 / 3609 | 148 |
| 2 | 4.74097636634e-05 | pass | 3067 / 3514 | 143 |
| 3 | -7.42400523899e-05 | fail | 3114 / 3580 | 157 |
| 4 | -2.61920181226e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -2.00156418589e-05 (fail), W2 4.74097636634e-05 (pass), W3 -7.42400523899e-05 (fail), W4 -2.61920181226e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.61920181226e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30429

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 30428](#phase-30428) · [Follow 30431](#phase-30431)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.04375 | pass | 3131 / 3609 | 148 |
| 2 | 0.00710955710956 | pass | 3067 / 3514 | 143 |
| 3 | -0.0403397027601 | fail | 3114 / 3580 | 157 |
| 4 | 0.0117768595041 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.04375 (pass), W2 0.00710955710956 (pass), W3 -0.0403397027601 (fail), W4 0.0117768595041 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0117768595041 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30430

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30428](#phase-30428) · [Follow 30432](#phase-30432)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.25649409602e-06 | pass | 3131 / 3609 | 148 |
| 2 | 2.94884727752e-07 | pass | 3067 / 3514 | 143 |
| 3 | -1.88193693291e-06 | fail | 3114 / 3580 | 157 |
| 4 | 3.25132621724e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.25649409602e-06 (pass), W2 2.94884727752e-07 (pass), W3 -1.88193693291e-06 (fail), W4 3.25132621724e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.25132621724e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30431

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30429](#phase-30429)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.35449588162e-05 | fail | 3131 / 3609 | 148 |
| 2 | 4.74773164754e-05 | pass | 3067 / 3514 | 143 |
| 3 | -3.23248172356e-05 | fail | 3114 / 3580 | 157 |
| 4 | -3.56164502288e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -2.35449588162e-05 (fail), W2 4.74773164754e-05 (pass), W3 -3.23248172356e-05 (fail), W4 -3.56164502288e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.56164502288e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30432

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30430](#phase-30430)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.38749951676e-05 | pass | 3131 / 3609 | 148 |
| 2 | 0.000125903388623 | pass | 3067 / 3514 | 143 |
| 3 | 4.06536064927e-05 | pass | 3114 / 3580 | 157 |
| 4 | 9.1250537617e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 4.38749951676e-05 (pass), W2 0.000125903388623 (pass), W3 4.06536064927e-05 (pass), W4 9.1250537617e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.1250537617e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30433

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30434](#phase-30434) · [Follow 30435](#phase-30435)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.47473220596e-05 | fail | 3131 / 3609 | 148 |
| 2 | -1.18282521556e-05 | fail | 3067 / 3514 | 143 |
| 3 | -9.33997677175e-06 | fail | 3114 / 3580 | 157 |
| 4 | -4.34968565783e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -5.47473220596e-05 (fail), W2 -1.18282521556e-05 (fail), W3 -9.33997677175e-06 (fail), W4 -4.34968565783e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.34968565783e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30434

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 30433](#phase-30433) · [Follow 30436](#phase-30436)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0121058558559 | pass | 3131 / 3609 | 148 |
| 2 | 0.0030303030303 | pass | 3067 / 3514 | 143 |
| 3 | -0.00339702760085 | fail | 3114 / 3580 | 157 |
| 4 | 0.0159090909091 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0121058558559 (pass), W2 0.0030303030303 (pass), W3 -0.00339702760085 (fail), W4 0.0159090909091 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0159090909091 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30435

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30433](#phase-30433) · [Follow 30437](#phase-30437)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.90757847527e-08 | pass | 3131 / 3609 | 148 |
| 2 | -3.46376851862e-07 | fail | 3067 / 3514 | 143 |
| 3 | 6.84951662803e-07 | pass | 3114 / 3580 | 157 |
| 4 | 5.06198311697e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.90757847527e-08 (pass), W2 -3.46376851862e-07 (fail), W3 6.84951662803e-07 (pass), W4 5.06198311697e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 5.06198311697e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 30436

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30434](#phase-30434)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -8.48452299548e-05 | fail | 3131 / 3609 | 148 |
| 2 | -7.80502530927e-05 | fail | 3067 / 3514 | 143 |
| 3 | 5.12254809713e-07 | pass | 3114 / 3580 | 157 |
| 4 | -0.000110286290357 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -8.48452299548e-05 (fail), W2 -7.80502530927e-05 (fail), W3 5.12254809713e-07 (pass), W4 -0.000110286290357 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000110286290357 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30437

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30435](#phase-30435)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000132073513139 | pass | 3131 / 3609 | 148 |
| 2 | 0.000126891486145 | pass | 3067 / 3514 | 143 |
| 3 | 3.62775548012e-05 | pass | 3114 / 3580 | 157 |
| 4 | 0.000114953470962 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000132073513139 (pass), W2 0.000126891486145 (pass), W3 3.62775548012e-05 (pass), W4 0.000114953470962 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000114953470962 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30438

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30439](#phase-30439) · [Follow 30440](#phase-30440)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.80805088254e-05 | fail | 3131 / 3609 | 148 |
| 2 | 0.000118249113518 | pass | 3067 / 3514 | 143 |
| 3 | -7.62548555875e-05 | fail | 3114 / 3580 | 157 |
| 4 | -7.12426953545e-06 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -4.80805088254e-05 (fail), W2 0.000118249113518 (pass), W3 -7.62548555875e-05 (fail), W4 -7.12426953545e-06 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.12426953545e-06 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30439

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30438](#phase-30438) · [Follow 30441](#phase-30441)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0392454954955 | pass | 3131 / 3609 | 148 |
| 2 | 0.0578088578089 | pass | 3067 / 3514 | 143 |
| 3 | 0.0254777070064 | pass | 3114 / 3580 | 157 |
| 4 | 0.0441460055096 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0392454954955 (pass), W2 0.0578088578089 (pass), W3 0.0254777070064 (pass), W4 0.0441460055096 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0441460055096 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30440

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30438](#phase-30438) · [Follow 30442](#phase-30442)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.12119336237e-06 | fail | 3131 / 3609 | 148 |
| 2 | 2.08747417809e-06 | pass | 3067 / 3514 | 143 |
| 3 | -6.93834407627e-07 | fail | 3114 / 3580 | 157 |
| 4 | 3.13538641959e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.12119336237e-06 (fail), W2 2.08747417809e-06 (pass), W3 -6.93834407627e-07 (fail), W4 3.13538641959e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.13538641959e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30441

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30439](#phase-30439)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.96194560368e-05 | fail | 3131 / 3609 | 148 |
| 2 | 6.94956094909e-05 | pass | 3067 / 3514 | 143 |
| 3 | -9.38433336511e-05 | fail | 3114 / 3580 | 157 |
| 4 | -2.61880533659e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.96194560368e-05 (fail), W2 6.94956094909e-05 (pass), W3 -9.38433336511e-05 (fail), W4 -2.61880533659e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.61880533659e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30442

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30440](#phase-30440)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000556479437672 | pass | 3131 / 3609 | 148 |
| 2 | 0.00101641516122 | pass | 3067 / 3514 | 143 |
| 3 | 0.000814146752458 | pass | 3114 / 3580 | 157 |
| 4 | 0.000977508973807 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000556479437672 (pass), W2 0.00101641516122 (pass), W3 0.000814146752458 (pass), W4 0.000977508973807 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000977508973807 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30443

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30444](#phase-30444) · [Follow 30445](#phase-30445)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.24908732285e-05 | fail | 3131 / 3609 | 148 |
| 2 | 1.83419232896e-05 | pass | 3067 / 3514 | 143 |
| 3 | -6.17636178482e-05 | fail | 3114 / 3580 | 157 |
| 4 | -1.0175186538e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -4.24908732285e-05 (fail), W2 1.83419232896e-05 (pass), W3 -6.17636178482e-05 (fail), W4 -1.0175186538e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.0175186538e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30444

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30443](#phase-30443) · [Follow 30446](#phase-30446)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0110923423423 | pass | 3131 / 3609 | 148 |
| 2 | 0.0146853146853 | pass | 3067 / 3514 | 143 |
| 3 | 0.0222929936306 | pass | 3114 / 3580 | 157 |
| 4 | 0.0248622589532 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0110923423423 (pass), W2 0.0146853146853 (pass), W3 0.0222929936306 (pass), W4 0.0248622589532 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0248622589532 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30445

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30443](#phase-30443) · [Follow 30447](#phase-30447)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.01295802752e-08 | pass | 3131 / 3609 | 148 |
| 2 | 2.86205943928e-07 | pass | 3067 / 3514 | 143 |
| 3 | 4.7406808021e-07 | pass | 3114 / 3580 | 157 |
| 4 | 1.69391912238e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 6.01295802752e-08 (pass), W2 2.86205943928e-07 (pass), W3 4.7406808021e-07 (pass), W4 1.69391912238e-06 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.69391912238e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30446

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30444](#phase-30444)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.13466312948e-05 | fail | 3131 / 3609 | 148 |
| 2 | -5.6533728606e-05 | fail | 3067 / 3514 | 143 |
| 3 | -7.79443024536e-05 | fail | 3114 / 3580 | 157 |
| 4 | -3.6983476582e-05 | fail | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.13466312948e-05 (fail), W2 -5.6533728606e-05 (fail), W3 -7.79443024536e-05 (fail), W4 -3.6983476582e-05 (fail). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.6983476582e-05 (fail), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30447

Na, 200 ps, shell, original water absent with a new water present, clue farther from the ion than the median starting member, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30445](#phase-30445)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.68937493347e-05 | pass | 3131 / 3609 | 148 |
| 2 | 0.00012306583074 | pass | 3067 / 3514 | 143 |
| 3 | -3.74953609206e-05 | fail | 3114 / 3580 | 157 |
| 4 | 7.94964059843e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 1.68937493347e-05 (pass), W2 0.00012306583074 (pass), W3 -3.74953609206e-05 (fail), W4 7.94964059843e-05 (pass). |
| When | When were the cues and outcomes read? Read farther from the ion than the median starting member at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 7.94964059843e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30448

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30449](#phase-30449) · [Follow 30450](#phase-30450)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.07860116358e-05 | fail | 3131 / 3609 | 148 |
| 2 | 0.000405832795188 | pass | 3067 / 3514 | 143 |
| 3 | 0.000106424473233 | pass | 3114 / 3580 | 157 |
| 4 | 0.000271143872264 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.07860116358e-05 (fail), W2 0.000405832795188 (pass), W3 0.000106424473233 (pass), W4 0.000271143872264 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000271143872264 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30449

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30448](#phase-30448) · [Follow 30451](#phase-30451)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0106981981982 | pass | 3131 / 3609 | 148 |
| 2 | 0.0384032634033 | pass | 3067 / 3514 | 143 |
| 3 | 0.0154989384289 | pass | 3114 / 3580 | 157 |
| 4 | 0.0505509641873 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0106981981982 (pass), W2 0.0384032634033 (pass), W3 0.0154989384289 (pass), W4 0.0505509641873 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0505509641873 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30450

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30448](#phase-30448) · [Follow 30452](#phase-30452)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.86173421672e-07 | pass | 3131 / 3609 | 148 |
| 2 | 3.61744895071e-06 | pass | 3067 / 3514 | 143 |
| 3 | 2.87187893572e-06 | pass | 3114 / 3580 | 157 |
| 4 | 7.60205504997e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.86173421672e-07 (pass), W2 3.61744895071e-06 (pass), W3 2.87187893572e-06 (pass), W4 7.60205504997e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 7.60205504997e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30451

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 30449](#phase-30449)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.44991616323e-05 | fail | 3131 / 3609 | 148 |
| 2 | 0.000399586014147 | pass | 3067 / 3514 | 143 |
| 3 | 7.03173692637e-05 | pass | 3114 / 3580 | 157 |
| 4 | 0.000368595294671 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -6.44991616323e-05 (fail), W2 0.000399586014147 (pass), W3 7.03173692637e-05 (pass), W4 0.000368595294671 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000368595294671 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30452

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30450](#phase-30450)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000154894317984 | fail | 3131 / 3609 | 148 |
| 2 | 0.000307521747431 | pass | 3067 / 3514 | 143 |
| 3 | 9.1590598228e-05 | pass | 3114 / 3580 | 157 |
| 4 | 2.48090741674e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000154894317984 (fail), W2 0.000307521747431 (pass), W3 9.1590598228e-05 (pass), W4 2.48090741674e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 2.48090741674e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30453

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30454](#phase-30454) · [Follow 30455](#phase-30455)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.5080595691e-05 | fail | 3131 / 3609 | 148 |
| 2 | 0.000396968590524 | pass | 3067 / 3514 | 143 |
| 3 | 0.000109409161888 | pass | 3114 / 3580 | 157 |
| 4 | 0.000276397467907 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -7.5080595691e-05 (fail), W2 0.000396968590524 (pass), W3 0.000109409161888 (pass), W4 0.000276397467907 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000276397467907 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30454

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30453](#phase-30453) · [Follow 30456](#phase-30456)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0079954954955 | pass | 3131 / 3609 | 148 |
| 2 | 0.0418997668998 | pass | 3067 / 3514 | 143 |
| 3 | 0.0145435244161 | pass | 3114 / 3580 | 157 |
| 4 | 0.0505509641873 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0079954954955 (pass), W2 0.0418997668998 (pass), W3 0.0145435244161 (pass), W4 0.0505509641873 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0505509641873 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30455

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30453](#phase-30453) · [Follow 30457](#phase-30457)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 8.76849704953e-07 | pass | 3131 / 3609 | 148 |
| 2 | 4.24233658955e-06 | pass | 3067 / 3514 | 143 |
| 3 | 3.03730670222e-06 | pass | 3114 / 3580 | 157 |
| 4 | 7.8821427531e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 8.76849704953e-07 (pass), W2 4.24233658955e-06 (pass), W3 3.03730670222e-06 (pass), W4 7.8821427531e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 7.8821427531e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30456

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 30454](#phase-30454)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -8.23108675354e-05 | fail | 3131 / 3609 | 148 |
| 2 | 0.000370529714129 | pass | 3067 / 3514 | 143 |
| 3 | 4.24471713468e-05 | pass | 3114 / 3580 | 157 |
| 4 | 0.000374319416945 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -8.23108675354e-05 (fail), W2 0.000370529714129 (pass), W3 4.24471713468e-05 (pass), W4 0.000374319416945 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000374319416945 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30457

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30455](#phase-30455)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000165754112953 | fail | 3131 / 3609 | 148 |
| 2 | 0.000348783656411 | pass | 3067 / 3514 | 143 |
| 3 | 0.000146851297201 | pass | 3114 / 3580 | 157 |
| 4 | 3.74570505684e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000165754112953 (fail), W2 0.000348783656411 (pass), W3 0.000146851297201 (pass), W4 3.74570505684e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.74570505684e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30458

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30459](#phase-30459) · [Follow 30460](#phase-30460)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000170988818714 | fail | 3131 / 3609 | 148 |
| 2 | 0.000303800622073 | pass | 3067 / 3514 | 143 |
| 3 | -1.04568671977e-05 | fail | 3114 / 3580 | 157 |
| 4 | 0.000102189443837 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000170988818714 (fail), W2 0.000303800622073 (pass), W3 -1.04568671977e-05 (fail), W4 0.000102189443837 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000102189443837 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30459

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30458](#phase-30458) · [Follow 30461](#phase-30461)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0106981981982 | pass | 3131 / 3609 | 148 |
| 2 | 0.0384032634033 | pass | 3067 / 3514 | 143 |
| 3 | 0.0144373673036 | pass | 3114 / 3580 | 157 |
| 4 | 0.0505509641873 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0106981981982 (pass), W2 0.0384032634033 (pass), W3 0.0144373673036 (pass), W4 0.0505509641873 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0505509641873 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30460

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30458](#phase-30458) · [Follow 30462](#phase-30462)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.18117825769e-06 | fail | 3131 / 3609 | 148 |
| 2 | 1.040201759e-06 | pass | 3067 / 3514 | 143 |
| 3 | 1.57215349734e-06 | pass | 3114 / 3580 | 157 |
| 4 | 1.51463553501e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -3.18117825769e-06 (fail), W2 1.040201759e-06 (pass), W3 1.57215349734e-06 (pass), W4 1.51463553501e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 1.51463553501e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30461

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 30459](#phase-30459)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000468094562409 | fail | 3131 / 3609 | 148 |
| 2 | 5.02993606593e-05 | pass | 3067 / 3514 | 143 |
| 3 | -0.000130332757426 | fail | 3114 / 3580 | 157 |
| 4 | 0.000152568973063 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000468094562409 (fail), W2 5.02993606593e-05 (pass), W3 -0.000130332757426 (fail), W4 0.000152568973063 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000152568973063 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30462

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30460](#phase-30460)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000228941293132 | fail | 3131 / 3609 | 148 |
| 2 | 0.000313559077506 | pass | 3067 / 3514 | 143 |
| 3 | 3.87279147065e-05 | pass | 3114 / 3580 | 157 |
| 4 | 1.13590755741e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000228941293132 (fail), W2 0.000313559077506 (pass), W3 3.87279147065e-05 (pass), W4 1.13590755741e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 1.13590755741e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30463

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30464](#phase-30464) · [Follow 30465](#phase-30465)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000147597880209 | fail | 3131 / 3609 | 148 |
| 2 | 0.000521038200883 | pass | 3067 / 3514 | 143 |
| 3 | 0.000156720056545 | pass | 3114 / 3580 | 157 |
| 4 | 0.000401210715902 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000147597880209 (fail), W2 0.000521038200883 (pass), W3 0.000156720056545 (pass), W4 0.000401210715902 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000401210715902 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30464

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30463](#phase-30463) · [Follow 30466](#phase-30466)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0106981981982 | pass | 3131 / 3609 | 148 |
| 2 | 0.0384032634033 | pass | 3067 / 3514 | 143 |
| 3 | 0.0154989384289 | pass | 3114 / 3580 | 157 |
| 4 | 0.0505509641873 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0106981981982 (pass), W2 0.0384032634033 (pass), W3 0.0154989384289 (pass), W4 0.0505509641873 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0505509641873 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30465

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30463](#phase-30463) · [Follow 30467](#phase-30467)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.78153595846e-06 | fail | 3131 / 3609 | 148 |
| 2 | 9.05837828578e-06 | pass | 3067 / 3514 | 143 |
| 3 | 1.00309695906e-06 | pass | 3114 / 3580 | 157 |
| 4 | 8.89650453642e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -6.78153595846e-06 (fail), W2 9.05837828578e-06 (pass), W3 1.00309695906e-06 (pass), W4 8.89650453642e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 8.89650453642e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30466

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 30464](#phase-30464)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000124570944967 | fail | 3131 / 3609 | 148 |
| 2 | 0.000504316832249 | pass | 3067 / 3514 | 143 |
| 3 | 0.000150371700985 | pass | 3114 / 3580 | 157 |
| 4 | 0.000489307843832 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000124570944967 (fail), W2 0.000504316832249 (pass), W3 0.000150371700985 (pass), W4 0.000489307843832 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000489307843832 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30467

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30465](#phase-30465)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000107633170213 | fail | 3131 / 3609 | 148 |
| 2 | 0.000144743144451 | pass | 3067 / 3514 | 143 |
| 3 | 3.20101111351e-05 | pass | 3114 / 3580 | 157 |
| 4 | 4.60289970493e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000107633170213 (fail), W2 0.000144743144451 (pass), W3 3.20101111351e-05 (pass), W4 4.60289970493e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.60289970493e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30468

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30469](#phase-30469) · [Follow 30470](#phase-30470)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.2977144383e-05 | fail | 3131 / 3609 | 148 |
| 2 | 0.000348219697991 | pass | 3067 / 3514 | 143 |
| 3 | 0.000166991953646 | pass | 3114 / 3580 | 157 |
| 4 | 0.000220065722026 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -5.2977144383e-05 (fail), W2 0.000348219697991 (pass), W3 0.000166991953646 (pass), W4 0.000220065722026 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000220065722026 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30469

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30468](#phase-30468) · [Follow 30471](#phase-30471)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00844594594595 | pass | 3131 / 3609 | 148 |
| 2 | 0.0325757575758 | pass | 3067 / 3514 | 143 |
| 3 | 0.0154989384289 | pass | 3114 / 3580 | 157 |
| 4 | 0.045041322314 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.00844594594595 (pass), W2 0.0325757575758 (pass), W3 0.0154989384289 (pass), W4 0.045041322314 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.045041322314 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30470

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30468](#phase-30468) · [Follow 30472](#phase-30472)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.22153794813e-07 | fail | 3131 / 3609 | 148 |
| 2 | 6.55352020387e-07 | pass | 3067 / 3514 | 143 |
| 3 | 1.1276046643e-06 | pass | 3114 / 3580 | 157 |
| 4 | 6.1192693939e-06 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -6.22153794813e-07 (fail), W2 6.55352020387e-07 (pass), W3 1.1276046643e-06 (pass), W4 6.1192693939e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 6.1192693939e-06 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30471

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 30469](#phase-30469)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.46396291065e-05 | fail | 3131 / 3609 | 148 |
| 2 | 0.000369883458141 | pass | 3067 / 3514 | 143 |
| 3 | 9.70982511803e-05 | pass | 3114 / 3580 | 157 |
| 4 | 0.000262470287341 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.46396291065e-05 (fail), W2 0.000369883458141 (pass), W3 9.70982511803e-05 (pass), W4 0.000262470287341 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000262470287341 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30472

Na, 200 ps, shell, original water absent with a new water present, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30470](#phase-30470)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00015075184425 | fail | 3131 / 3609 | 148 |
| 2 | 0.000338450171701 | pass | 3067 / 3514 | 143 |
| 3 | 0.000115610876444 | pass | 3114 / 3580 | 157 |
| 4 | 3.65196212444e-05 | pass | 2996 / 3511 | 121 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.00015075184425 (fail), W2 0.000338450171701 (pass), W3 0.000115610876444 (pass), W4 3.65196212444e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 3.65196212444e-05 (pass), with 2996 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).
