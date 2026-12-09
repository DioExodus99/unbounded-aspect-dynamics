# First-snapshot water forecasts

## Phase 29473

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29474](#phase-29474) · [Follow 29475](#phase-29475)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000377693510773 | pass | 2528 / 3609 | 374 |
| 2 | 0.000120100547869 | pass | 2481 / 3514 | 384 |
| 3 | 4.69700206306e-05 | pass | 2513 / 3580 | 390 |
| 4 | -0.000173836704109 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000377693510773 (pass), W2 0.000120100547869 (pass), W3 4.69700206306e-05 (pass), W4 -0.000173836704109 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000173836704109 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29474

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29473](#phase-29473) · [Follow 29476](#phase-29476)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0141934046346 | pass | 2528 / 3609 | 374 |
| 2 | 0.0217013888889 | pass | 2481 / 3514 | 384 |
| 3 | 0.0231196581197 | pass | 2513 / 3580 | 390 |
| 4 | -0.0051724137931 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0141934046346 (pass), W2 0.0217013888889 (pass), W3 0.0231196581197 (pass), W4 -0.0051724137931 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0051724137931 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29475

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29473](#phase-29473) · [Follow 29477](#phase-29477)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.22029230631e-07 | pass | 2528 / 3609 | 374 |
| 2 | 4.08756676623e-06 | pass | 2481 / 3514 | 384 |
| 3 | 4.75114697595e-06 | pass | 2513 / 3580 | 390 |
| 4 | 7.22849999656e-06 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.22029230631e-07 (pass), W2 4.08756676623e-06 (pass), W3 4.75114697595e-06 (pass), W4 7.22849999656e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 7.22849999656e-06 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29476

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 29474](#phase-29474)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00039207535101 | pass | 2528 / 3609 | 374 |
| 2 | 0.000108317907724 | pass | 2481 / 3514 | 384 |
| 3 | 0.000106283804185 | pass | 2513 / 3580 | 390 |
| 4 | -0.000133625279747 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00039207535101 (pass), W2 0.000108317907724 (pass), W3 0.000106283804185 (pass), W4 -0.000133625279747 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000133625279747 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29477

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29475](#phase-29475)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000494686369089 | fail | 2528 / 3609 | 374 |
| 2 | -0.000416978476871 | fail | 2481 / 3514 | 384 |
| 3 | -0.000263185304191 | fail | 2513 / 3580 | 390 |
| 4 | -9.08341309506e-05 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000494686369089 (fail), W2 -0.000416978476871 (fail), W3 -0.000263185304191 (fail), W4 -9.08341309506e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.08341309506e-05 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29478

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29479](#phase-29479) · [Follow 29480](#phase-29480)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00043459634635 | pass | 2528 / 3609 | 374 |
| 2 | 7.62366908774e-05 | pass | 2481 / 3514 | 384 |
| 3 | 4.57862428725e-05 | pass | 2513 / 3580 | 390 |
| 4 | -0.000172765186604 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00043459634635 (pass), W2 7.62366908774e-05 (pass), W3 4.57862428725e-05 (pass), W4 -0.000172765186604 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000172765186604 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29479

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29478](#phase-29478) · [Follow 29481](#phase-29481)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0141934046346 | pass | 2528 / 3609 | 374 |
| 2 | 0.0212673611111 | pass | 2481 / 3514 | 384 |
| 3 | 0.0231196581197 | pass | 2513 / 3580 | 390 |
| 4 | -0.0051724137931 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0141934046346 (pass), W2 0.0212673611111 (pass), W3 0.0231196581197 (pass), W4 -0.0051724137931 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0051724137931 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29480

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29478](#phase-29478) · [Follow 29482](#phase-29482)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.84928068346e-07 | pass | 2528 / 3609 | 374 |
| 2 | 3.64888071095e-06 | pass | 2481 / 3514 | 384 |
| 3 | 3.72656274805e-06 | pass | 2513 / 3580 | 390 |
| 4 | 6.4108014574e-06 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.84928068346e-07 (pass), W2 3.64888071095e-06 (pass), W3 3.72656274805e-06 (pass), W4 6.4108014574e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 6.4108014574e-06 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29481

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 29479](#phase-29479)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000469716872244 | pass | 2528 / 3609 | 374 |
| 2 | 0.000151417345313 | pass | 2481 / 3514 | 384 |
| 3 | 0.000104851288512 | pass | 2513 / 3580 | 390 |
| 4 | -0.000118865602828 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000469716872244 (pass), W2 0.000151417345313 (pass), W3 0.000104851288512 (pass), W4 -0.000118865602828 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000118865602828 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29482

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29480](#phase-29480)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000435152586326 | fail | 2528 / 3609 | 374 |
| 2 | -0.000358260632598 | fail | 2481 / 3514 | 384 |
| 3 | -0.000252270839834 | fail | 2513 / 3580 | 390 |
| 4 | -8.97818213604e-05 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000435152586326 (fail), W2 -0.000358260632598 (fail), W3 -0.000252270839834 (fail), W4 -8.97818213604e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -8.97818213604e-05 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29483

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29484](#phase-29484) · [Follow 29485](#phase-29485)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000487330533083 | pass | 2528 / 3609 | 374 |
| 2 | 0.000226615407822 | pass | 2481 / 3514 | 384 |
| 3 | 0.000160325517785 | pass | 2513 / 3580 | 390 |
| 4 | 0.000105787931057 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000487330533083 (pass), W2 0.000226615407822 (pass), W3 0.000160325517785 (pass), W4 0.000105787931057 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000105787931057 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29484

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29483](#phase-29483) · [Follow 29486](#phase-29486)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0182040998217 | pass | 2528 / 3609 | 374 |
| 2 | 0.0186631944444 | pass | 2481 / 3514 | 384 |
| 3 | 0.00816239316239 | pass | 2513 / 3580 | 390 |
| 4 | 0.00897435897436 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0182040998217 (pass), W2 0.0186631944444 (pass), W3 0.00816239316239 (pass), W4 0.00897435897436 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00897435897436 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29485

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29483](#phase-29483) · [Follow 29487](#phase-29487)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.83986598893e-06 | fail | 2528 / 3609 | 374 |
| 2 | 2.6181429648e-06 | pass | 2481 / 3514 | 384 |
| 3 | 7.14442471159e-06 | pass | 2513 / 3580 | 390 |
| 4 | 2.66913850204e-05 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -6.83986598893e-06 (fail), W2 2.6181429648e-06 (pass), W3 7.14442471159e-06 (pass), W4 2.66913850204e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.66913850204e-05 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 29486

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29484](#phase-29484)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000378421686201 | pass | 2528 / 3609 | 374 |
| 2 | 0.000174627609786 | pass | 2481 / 3514 | 384 |
| 3 | 0.000193550755268 | pass | 2513 / 3580 | 390 |
| 4 | 0.000106671876739 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000378421686201 (pass), W2 0.000174627609786 (pass), W3 0.000193550755268 (pass), W4 0.000106671876739 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000106671876739 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29487

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29485](#phase-29485)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000685866675051 | fail | 2528 / 3609 | 374 |
| 2 | -0.000314636282773 | fail | 2481 / 3514 | 384 |
| 3 | -0.000214920382357 | fail | 2513 / 3580 | 390 |
| 4 | -0.00014401972661 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000685866675051 (fail), W2 -0.000314636282773 (fail), W3 -0.000214920382357 (fail), W4 -0.00014401972661 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00014401972661 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29488

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29489](#phase-29489) · [Follow 29490](#phase-29490)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000329987855396 | pass | 2528 / 3609 | 374 |
| 2 | 1.62499424289e-05 | pass | 2481 / 3514 | 384 |
| 3 | -0.00010533460428 | fail | 2513 / 3580 | 390 |
| 4 | -0.000343542948412 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000329987855396 (pass), W2 1.62499424289e-05 (pass), W3 -0.00010533460428 (fail), W4 -0.000343542948412 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000343542948412 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29489

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29488](#phase-29488) · [Follow 29491](#phase-29491)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0141934046346 | pass | 2528 / 3609 | 374 |
| 2 | 0.0121527777778 | pass | 2481 / 3514 | 384 |
| 3 | 0.0188461538462 | pass | 2513 / 3580 | 390 |
| 4 | -0.00738284703802 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0141934046346 (pass), W2 0.0121527777778 (pass), W3 0.0188461538462 (pass), W4 -0.00738284703802 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00738284703802 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29490

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29488](#phase-29488) · [Follow 29492](#phase-29492)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.78888935936e-06 | pass | 2528 / 3609 | 374 |
| 2 | -6.60797556177e-07 | fail | 2481 / 3514 | 384 |
| 3 | 5.05981295303e-06 | pass | 2513 / 3580 | 390 |
| 4 | -1.62083391243e-06 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 3.78888935936e-06 (pass), W2 -6.60797556177e-07 (fail), W3 5.05981295303e-06 (pass), W4 -1.62083391243e-06 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.62083391243e-06 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29491

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29489](#phase-29489)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000417561395419 | pass | 2528 / 3609 | 374 |
| 2 | 4.79555897682e-05 | pass | 2481 / 3514 | 384 |
| 3 | -9.3488269862e-05 | fail | 2513 / 3580 | 390 |
| 4 | -0.000290815544265 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000417561395419 (pass), W2 4.79555897682e-05 (pass), W3 -9.3488269862e-05 (fail), W4 -0.000290815544265 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000290815544265 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29492

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 29490](#phase-29490)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.82319315574e-06 | fail | 2528 / 3609 | 374 |
| 2 | 4.67500476008e-06 | pass | 2481 / 3514 | 384 |
| 3 | -1.44113760011e-05 | fail | 2513 / 3580 | 390 |
| 4 | -3.16595691795e-05 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -4.82319315574e-06 (fail), W2 4.67500476008e-06 (pass), W3 -1.44113760011e-05 (fail), W4 -3.16595691795e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.16595691795e-05 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 29493

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29494](#phase-29494) · [Follow 29495](#phase-29495)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000357216789575 | pass | 2528 / 3609 | 374 |
| 2 | 4.87146666314e-05 | pass | 2481 / 3514 | 384 |
| 3 | 5.01525194324e-05 | pass | 2513 / 3580 | 390 |
| 4 | -0.000140761437806 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000357216789575 (pass), W2 4.87146666314e-05 (pass), W3 5.01525194324e-05 (pass), W4 -0.000140761437806 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000140761437806 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29494

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29493](#phase-29493) · [Follow 29496](#phase-29496)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0115196078431 | pass | 2528 / 3609 | 374 |
| 2 | 0.0190972222222 | pass | 2481 / 3514 | 384 |
| 3 | 0.0231196581197 | pass | 2513 / 3580 | 390 |
| 4 | -0.00428824049514 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0115196078431 (pass), W2 0.0190972222222 (pass), W3 0.0231196581197 (pass), W4 -0.00428824049514 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00428824049514 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29495

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29493](#phase-29493) · [Follow 29497](#phase-29497)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.18939200825e-06 | fail | 2528 / 3609 | 374 |
| 2 | 3.55038908725e-06 | pass | 2481 / 3514 | 384 |
| 3 | 3.45612056899e-06 | pass | 2513 / 3580 | 390 |
| 4 | 5.73987160978e-06 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.18939200825e-06 (fail), W2 3.55038908725e-06 (pass), W3 3.45612056899e-06 (pass), W4 5.73987160978e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 5.73987160978e-06 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 29496

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29494](#phase-29494)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000350001576968 | pass | 2528 / 3609 | 374 |
| 2 | -4.35662684693e-05 | fail | 2481 / 3514 | 384 |
| 3 | 4.59752974257e-05 | pass | 2513 / 3580 | 390 |
| 4 | -7.0099210115e-05 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000350001576968 (pass), W2 -4.35662684693e-05 (fail), W3 4.59752974257e-05 (pass), W4 -7.0099210115e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.0099210115e-05 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29497

Na, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29495](#phase-29495)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000565721824296 | fail | 2528 / 3609 | 374 |
| 2 | -0.000367548674305 | fail | 2481 / 3514 | 384 |
| 3 | -0.000421456311152 | fail | 2513 / 3580 | 390 |
| 4 | -0.000152614743885 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000565721824296 (fail), W2 -0.000367548674305 (fail), W3 -0.000421456311152 (fail), W4 -0.000152614743885 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000152614743885 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29498

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29499](#phase-29499) · [Follow 29500](#phase-29500)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00068070140559 | pass | 2528 / 3609 | 374 |
| 2 | 0.000895789063385 | pass | 2481 / 3514 | 384 |
| 3 | 0.00123738686871 | pass | 2513 / 3580 | 390 |
| 4 | 0.00103825732211 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00068070140559 (pass), W2 0.000895789063385 (pass), W3 0.00123738686871 (pass), W4 0.00103825732211 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00103825732211 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29499

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29498](#phase-29498) · [Follow 29501](#phase-29501)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0239973262032 | pass | 2528 / 3609 | 374 |
| 2 | 0.0202473958333 | pass | 2481 / 3514 | 384 |
| 3 | 0.00457264957265 | pass | 2513 / 3580 | 390 |
| 4 | 0.0137709991158 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0239973262032 (pass), W2 0.0202473958333 (pass), W3 0.00457264957265 (pass), W4 0.0137709991158 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0137709991158 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29500

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29498](#phase-29498) · [Follow 29502](#phase-29502)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.05304048357e-05 | pass | 2528 / 3609 | 374 |
| 2 | 1.56613874509e-05 | pass | 2481 / 3514 | 384 |
| 3 | 1.22600590285e-05 | pass | 2513 / 3580 | 390 |
| 4 | 9.32223359639e-07 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.05304048357e-05 (pass), W2 1.56613874509e-05 (pass), W3 1.22600590285e-05 (pass), W4 9.32223359639e-07 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 9.32223359639e-07 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29501

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29499](#phase-29499)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000624423744436 | pass | 2528 / 3609 | 374 |
| 2 | 0.000815998206913 | pass | 2481 / 3514 | 384 |
| 3 | 0.00121755963203 | pass | 2513 / 3580 | 390 |
| 4 | 0.000972826837387 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000624423744436 (pass), W2 0.000815998206913 (pass), W3 0.00121755963203 (pass), W4 0.000972826837387 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000972826837387 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29502

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29500](#phase-29500)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0013800762198 | pass | 2528 / 3609 | 374 |
| 2 | 0.00128023856193 | pass | 2481 / 3514 | 384 |
| 3 | 0.00176702912205 | pass | 2513 / 3580 | 390 |
| 4 | 0.00149719939414 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.0013800762198 (pass), W2 0.00128023856193 (pass), W3 0.00176702912205 (pass), W4 0.00149719939414 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00149719939414 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29503

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29504](#phase-29504) · [Follow 29505](#phase-29505)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00059096527106 | pass | 2528 / 3609 | 374 |
| 2 | 0.000917083344306 | pass | 2481 / 3514 | 384 |
| 3 | 0.00124735951908 | pass | 2513 / 3580 | 390 |
| 4 | 0.00113518085572 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00059096527106 (pass), W2 0.000917083344306 (pass), W3 0.00124735951908 (pass), W4 0.00113518085572 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00113518085572 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29504

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29503](#phase-29503) · [Follow 29506](#phase-29506)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0242201426025 | pass | 2528 / 3609 | 374 |
| 2 | 0.0174262152778 | pass | 2481 / 3514 | 384 |
| 3 | 0.00457264957265 | pass | 2513 / 3580 | 390 |
| 4 | 0.0120026525199 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0242201426025 (pass), W2 0.0174262152778 (pass), W3 0.00457264957265 (pass), W4 0.0120026525199 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0120026525199 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29505

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29503](#phase-29503) · [Follow 29507](#phase-29507)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.457591085e-05 | pass | 2528 / 3609 | 374 |
| 2 | 1.9567097127e-05 | pass | 2481 / 3514 | 384 |
| 3 | 1.96209687613e-05 | pass | 2513 / 3580 | 390 |
| 4 | -2.58213445766e-06 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.457591085e-05 (pass), W2 1.9567097127e-05 (pass), W3 1.96209687613e-05 (pass), W4 -2.58213445766e-06 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.58213445766e-06 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29506

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29504](#phase-29504)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000523719030362 | pass | 2528 / 3609 | 374 |
| 2 | 0.000814731298661 | pass | 2481 / 3514 | 384 |
| 3 | 0.00122503920377 | pass | 2513 / 3580 | 390 |
| 4 | 0.00107003061625 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000523719030362 (pass), W2 0.000814731298661 (pass), W3 0.00122503920377 (pass), W4 0.00107003061625 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00107003061625 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29507

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29505](#phase-29505)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00138315989506 | pass | 2528 / 3609 | 374 |
| 2 | 0.00132517690445 | pass | 2481 / 3514 | 384 |
| 3 | 0.00181236329405 | pass | 2513 / 3580 | 390 |
| 4 | 0.0015314366677 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00138315989506 (pass), W2 0.00132517690445 (pass), W3 0.00181236329405 (pass), W4 0.0015314366677 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0015314366677 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29508

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29509](#phase-29509) · [Follow 29510](#phase-29510)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000713057101231 | pass | 2528 / 3609 | 374 |
| 2 | 0.000617565188448 | pass | 2481 / 3514 | 384 |
| 3 | 0.00156343454886 | pass | 2513 / 3580 | 390 |
| 4 | 0.00104790858786 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000713057101231 (pass), W2 0.000617565188448 (pass), W3 0.00156343454886 (pass), W4 0.00104790858786 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00104790858786 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29509

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29508](#phase-29508) · [Follow 29511](#phase-29511)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0239973262032 | pass | 2528 / 3609 | 374 |
| 2 | 0.0202473958333 | pass | 2481 / 3514 | 384 |
| 3 | 0.00457264957265 | pass | 2513 / 3580 | 390 |
| 4 | 0.0137709991158 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0239973262032 (pass), W2 0.0202473958333 (pass), W3 0.00457264957265 (pass), W4 0.0137709991158 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0137709991158 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29510

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29508](#phase-29508) · [Follow 29512](#phase-29512)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.33203516296e-05 | pass | 2528 / 3609 | 374 |
| 2 | 1.61137291889e-05 | pass | 2481 / 3514 | 384 |
| 3 | 1.26815794961e-05 | pass | 2513 / 3580 | 390 |
| 4 | -6.74671336935e-06 | fail | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.33203516296e-05 (pass), W2 1.61137291889e-05 (pass), W3 1.26815794961e-05 (pass), W4 -6.74671336935e-06 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -6.74671336935e-06 (fail), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29511

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29509](#phase-29509)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000478439731851 | pass | 2528 / 3609 | 374 |
| 2 | 0.000373853927868 | pass | 2481 / 3514 | 384 |
| 3 | 0.00144779159964 | pass | 2513 / 3580 | 390 |
| 4 | 0.000901601739483 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000478439731851 (pass), W2 0.000373853927868 (pass), W3 0.00144779159964 (pass), W4 0.000901601739483 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000901601739483 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29512

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29510](#phase-29510)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00152265342964 | pass | 2528 / 3609 | 374 |
| 2 | 0.00125001074917 | pass | 2481 / 3514 | 384 |
| 3 | 0.00188307813063 | pass | 2513 / 3580 | 390 |
| 4 | 0.00150123909933 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00152265342964 (pass), W2 0.00125001074917 (pass), W3 0.00188307813063 (pass), W4 0.00150123909933 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00150123909933 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29513

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29514](#phase-29514) · [Follow 29515](#phase-29515)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000639534988089 | pass | 2528 / 3609 | 374 |
| 2 | 0.000963763816645 | pass | 2481 / 3514 | 384 |
| 3 | 0.0010677000981 | pass | 2513 / 3580 | 390 |
| 4 | 0.0011197559553 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000639534988089 (pass), W2 0.000963763816645 (pass), W3 0.0010677000981 (pass), W4 0.0011197559553 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0011197559553 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29514

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29513](#phase-29513) · [Follow 29516](#phase-29516)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0247994652406 | pass | 2528 / 3609 | 374 |
| 2 | 0.0227647569444 | pass | 2481 / 3514 | 384 |
| 3 | 0.00179487179487 | pass | 2513 / 3580 | 390 |
| 4 | 0.0104995579134 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0247994652406 (pass), W2 0.0227647569444 (pass), W3 0.00179487179487 (pass), W4 0.0104995579134 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0104995579134 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29515

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29513](#phase-29513) · [Follow 29517](#phase-29517)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.34311172998e-05 | pass | 2528 / 3609 | 374 |
| 2 | 2.03194758152e-05 | pass | 2481 / 3514 | 384 |
| 3 | 1.82775589093e-05 | pass | 2513 / 3580 | 390 |
| 4 | 4.12576257245e-06 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.34311172998e-05 (pass), W2 2.03194758152e-05 (pass), W3 1.82775589093e-05 (pass), W4 4.12576257245e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.12576257245e-06 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29516

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29514](#phase-29514)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000560988015131 | pass | 2528 / 3609 | 374 |
| 2 | 0.000832773626031 | pass | 2481 / 3514 | 384 |
| 3 | 0.00102045972805 | pass | 2513 / 3580 | 390 |
| 4 | 0.00105793993465 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000560988015131 (pass), W2 0.000832773626031 (pass), W3 0.00102045972805 (pass), W4 0.00105793993465 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00105793993465 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29517

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29515](#phase-29515)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00012596927129 | pass | 2528 / 3609 | 374 |
| 2 | 0.000108528492344 | pass | 2481 / 3514 | 384 |
| 3 | 6.34978257122e-05 | pass | 2513 / 3580 | 390 |
| 4 | 2.24217754067e-05 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00012596927129 (pass), W2 0.000108528492344 (pass), W3 6.34978257122e-05 (pass), W4 2.24217754067e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.24217754067e-05 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29518

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29519](#phase-29519) · [Follow 29520](#phase-29520)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000575593087551 | pass | 2528 / 3609 | 374 |
| 2 | 0.000818027560231 | pass | 2481 / 3514 | 384 |
| 3 | 0.00132415971833 | pass | 2513 / 3580 | 390 |
| 4 | 0.00103793778621 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000575593087551 (pass), W2 0.000818027560231 (pass), W3 0.00132415971833 (pass), W4 0.00103793778621 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00103793778621 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29519

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29518](#phase-29518) · [Follow 29521](#phase-29521)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0222147950089 | pass | 2528 / 3609 | 374 |
| 2 | 0.0180772569444 | pass | 2481 / 3514 | 384 |
| 3 | 0.00457264957265 | pass | 2513 / 3580 | 390 |
| 4 | 0.0146551724138 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0222147950089 (pass), W2 0.0180772569444 (pass), W3 0.00457264957265 (pass), W4 0.0146551724138 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0146551724138 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29520

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29518](#phase-29518) · [Follow 29522](#phase-29522)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.74606894557e-05 | pass | 2528 / 3609 | 374 |
| 2 | 1.39999459705e-05 | pass | 2481 / 3514 | 384 |
| 3 | 1.29136861728e-05 | pass | 2513 / 3580 | 390 |
| 4 | 1.56412850412e-06 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.74606894557e-05 (pass), W2 1.39999459705e-05 (pass), W3 1.29136861728e-05 (pass), W4 1.56412850412e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.56412850412e-06 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29521

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29519](#phase-29519)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000553545644631 | pass | 2528 / 3609 | 374 |
| 2 | 0.000671096909585 | pass | 2481 / 3514 | 384 |
| 3 | 0.00125452268026 | pass | 2513 / 3580 | 390 |
| 4 | 0.00100522645937 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000553545644631 (pass), W2 0.000671096909585 (pass), W3 0.00125452268026 (pass), W4 0.00100522645937 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00100522645937 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29522

Na, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 29520](#phase-29520)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00126191223155 | pass | 2528 / 3609 | 374 |
| 2 | 0.00118032736654 | pass | 2481 / 3514 | 384 |
| 3 | 0.00173034743444 | pass | 2513 / 3580 | 390 |
| 4 | 0.00146967324607 | pass | 2429 / 3511 | 377 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00126191223155 (pass), W2 0.00118032736654 (pass), W3 0.00173034743444 (pass), W4 0.00146967324607 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00146967324607 (pass), with 2429 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
