# First-snapshot water forecasts

## Phase 29973

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29974](#phase-29974) · [Follow 29975](#phase-29975)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000280716192104 | pass | 2915 / 3609 | 217 |
| 2 | 0.000340733971981 | pass | 2879 / 3514 | 203 |
| 3 | 0.000154068764718 | pass | 2923 / 3580 | 209 |
| 4 | -0.0001773226785 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000280716192104 (pass), W2 0.000340733971981 (pass), W3 0.000154068764718 (pass), W4 -0.0001773226785 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0001773226785 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29974

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29973](#phase-29973) · [Follow 29976](#phase-29976)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00860215053763 | pass | 2915 / 3609 | 217 |
| 2 | 0.0447865353038 | pass | 2879 / 3514 | 203 |
| 3 | 0.019298245614 | pass | 2923 / 3580 | 209 |
| 4 | -0.0142182130584 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.00860215053763 (pass), W2 0.0447865353038 (pass), W3 0.019298245614 (pass), W4 -0.0142182130584 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0142182130584 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29975

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29973](#phase-29973) · [Follow 29977](#phase-29977)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.98356613458e-06 | pass | 2915 / 3609 | 217 |
| 2 | 6.54856082468e-06 | pass | 2879 / 3514 | 203 |
| 3 | -1.84435750609e-06 | fail | 2923 / 3580 | 209 |
| 4 | 8.58409745341e-06 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.98356613458e-06 (pass), W2 6.54856082468e-06 (pass), W3 -1.84435750609e-06 (fail), W4 8.58409745341e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 8.58409745341e-06 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29976

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29974](#phase-29974)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000304337013017 | pass | 2915 / 3609 | 217 |
| 2 | 0.000292507487393 | pass | 2879 / 3514 | 203 |
| 3 | -1.25908805159e-05 | fail | 2923 / 3580 | 209 |
| 4 | -0.000223088323363 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000304337013017 (pass), W2 0.000292507487393 (pass), W3 -1.25908805159e-05 (fail), W4 -0.000223088323363 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000223088323363 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29977

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29975](#phase-29975)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000330112457736 | fail | 2915 / 3609 | 217 |
| 2 | -0.000347333450704 | fail | 2879 / 3514 | 203 |
| 3 | -5.8891969864e-05 | fail | 2923 / 3580 | 209 |
| 4 | -0.000171798719133 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000330112457736 (fail), W2 -0.000347333450704 (fail), W3 -5.8891969864e-05 (fail), W4 -0.000171798719133 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000171798719133 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29978

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29979](#phase-29979) · [Follow 29980](#phase-29980)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000256400650355 | pass | 2915 / 3609 | 217 |
| 2 | 0.000361031758617 | pass | 2879 / 3514 | 203 |
| 3 | 0.000138039180271 | pass | 2923 / 3580 | 209 |
| 4 | -0.00019862206197 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000256400650355 (pass), W2 0.000361031758617 (pass), W3 0.000138039180271 (pass), W4 -0.00019862206197 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00019862206197 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29979

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29978](#phase-29978) · [Follow 29981](#phase-29981)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000384024577573 | pass | 2915 / 3609 | 217 |
| 2 | 0.0454433497537 | pass | 2879 / 3514 | 203 |
| 3 | 0.0165071770335 | pass | 2923 / 3580 | 209 |
| 4 | -0.0310567010309 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.000384024577573 (pass), W2 0.0454433497537 (pass), W3 0.0165071770335 (pass), W4 -0.0310567010309 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0310567010309 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29980

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29978](#phase-29978) · [Follow 29982](#phase-29982)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.23120325725e-06 | pass | 2915 / 3609 | 217 |
| 2 | 6.99852854272e-06 | pass | 2879 / 3514 | 203 |
| 3 | -1.27576246913e-06 | fail | 2923 / 3580 | 209 |
| 4 | 8.52239256511e-06 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 3.23120325725e-06 (pass), W2 6.99852854272e-06 (pass), W3 -1.27576246913e-06 (fail), W4 8.52239256511e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 8.52239256511e-06 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29981

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29979](#phase-29979)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000283980435492 | pass | 2915 / 3609 | 217 |
| 2 | 0.000274821243 | pass | 2879 / 3514 | 203 |
| 3 | -2.96698342836e-05 | fail | 2923 / 3580 | 209 |
| 4 | -0.000231467754659 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000283980435492 (pass), W2 0.000274821243 (pass), W3 -2.96698342836e-05 (fail), W4 -0.000231467754659 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000231467754659 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29982

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29980](#phase-29980)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000313917920238 | fail | 2915 / 3609 | 217 |
| 2 | -0.000314873418566 | fail | 2879 / 3514 | 203 |
| 3 | -7.35651654342e-05 | fail | 2923 / 3580 | 209 |
| 4 | -0.000181922246432 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000313917920238 (fail), W2 -0.000314873418566 (fail), W3 -7.35651654342e-05 (fail), W4 -0.000181922246432 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000181922246432 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29983

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29984](#phase-29984) · [Follow 29985](#phase-29985)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000297707293029 | pass | 2915 / 3609 | 217 |
| 2 | 0.000337228078233 | pass | 2879 / 3514 | 203 |
| 3 | 0.000262018725565 | pass | 2923 / 3580 | 209 |
| 4 | -0.000233654590022 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000297707293029 (pass), W2 0.000337228078233 (pass), W3 0.000262018725565 (pass), W4 -0.000233654590022 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000233654590022 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29984

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29983](#phase-29983) · [Follow 29986](#phase-29986)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00706605222734 | pass | 2915 / 3609 | 217 |
| 2 | 0.0480706075534 | pass | 2879 / 3514 | 203 |
| 3 | 0.0212918660287 | pass | 2923 / 3580 | 209 |
| 4 | -0.0176546391753 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.00706605222734 (pass), W2 0.0480706075534 (pass), W3 0.0212918660287 (pass), W4 -0.0176546391753 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0176546391753 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29985

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29983](#phase-29983) · [Follow 29987](#phase-29987)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.16872886381e-06 | pass | 2915 / 3609 | 217 |
| 2 | 3.53958792767e-06 | pass | 2879 / 3514 | 203 |
| 3 | -5.52744035636e-06 | fail | 2923 / 3580 | 209 |
| 4 | 2.32944694521e-05 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.16872886381e-06 (pass), W2 3.53958792767e-06 (pass), W3 -5.52744035636e-06 (fail), W4 2.32944694521e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.32944694521e-05 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29986

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29984](#phase-29984)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000409269050785 | pass | 2915 / 3609 | 217 |
| 2 | 0.0003971754102 | pass | 2879 / 3514 | 203 |
| 3 | -4.45523409722e-06 | fail | 2923 / 3580 | 209 |
| 4 | -6.89397225337e-05 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000409269050785 (pass), W2 0.0003971754102 (pass), W3 -4.45523409722e-06 (fail), W4 -6.89397225337e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -6.89397225337e-05 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29987

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29985](#phase-29985)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0003040854575 | fail | 2915 / 3609 | 217 |
| 2 | -0.000323077260786 | fail | 2879 / 3514 | 203 |
| 3 | -4.30266961445e-05 | fail | 2923 / 3580 | 209 |
| 4 | -0.000215797797112 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.0003040854575 (fail), W2 -0.000323077260786 (fail), W3 -4.30266961445e-05 (fail), W4 -0.000215797797112 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000215797797112 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29988

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29989](#phase-29989) · [Follow 29990](#phase-29990)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000173175691779 | pass | 2915 / 3609 | 217 |
| 2 | 0.00016512518299 | pass | 2879 / 3514 | 203 |
| 3 | -2.92454369774e-06 | fail | 2923 / 3580 | 209 |
| 4 | -0.000212772937445 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000173175691779 (pass), W2 0.00016512518299 (pass), W3 -2.92454369774e-06 (fail), W4 -0.000212772937445 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000212772937445 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29989

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

3 of four windows passed. Four-window answer: no. [Parent 29988](#phase-29988) · [Follow 29991](#phase-29991)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000153609831029 | pass | 2915 / 3609 | 217 |
| 2 | 0.0365763546798 | pass | 2879 / 3514 | 203 |
| 3 | 0.0141148325359 | pass | 2923 / 3580 | 209 |
| 4 | -0.0185137457045 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.000153609831029 (pass), W2 0.0365763546798 (pass), W3 0.0141148325359 (pass), W4 -0.0185137457045 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0185137457045 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29990

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 29988](#phase-29988) · [Follow 29992](#phase-29992)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.36184679876e-06 | pass | 2915 / 3609 | 217 |
| 2 | -3.47770885861e-06 | fail | 2879 / 3514 | 203 |
| 3 | 1.04491662495e-06 | pass | 2923 / 3580 | 209 |
| 4 | -1.2237046305e-06 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.36184679876e-06 (pass), W2 -3.47770885861e-06 (fail), W3 1.04491662495e-06 (pass), W4 -1.2237046305e-06 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.2237046305e-06 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 30. UAD sphere (0.585365853659, 0.585365853659, -0.560975609756).

## Phase 29991

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 29989](#phase-29989)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000149051441005 | pass | 2915 / 3609 | 217 |
| 2 | 0.000239930220691 | pass | 2879 / 3514 | 203 |
| 3 | -0.00014424268643 | fail | 2923 / 3580 | 209 |
| 4 | -0.000153702198621 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000149051441005 (pass), W2 0.000239930220691 (pass), W3 -0.00014424268643 (fail), W4 -0.000153702198621 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000153702198621 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 29992

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 29990](#phase-29990)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.91956991027e-05 | fail | 2915 / 3609 | 217 |
| 2 | -1.74694858921e-05 | fail | 2879 / 3514 | 203 |
| 3 | 6.88627446377e-06 | pass | 2923 / 3580 | 209 |
| 4 | -2.88225960501e-05 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -2.91956991027e-05 (fail), W2 -1.74694858921e-05 (fail), W3 6.88627446377e-06 (pass), W4 -2.88225960501e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.88225960501e-05 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 29993

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29994](#phase-29994) · [Follow 29995](#phase-29995)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000176213020684 | pass | 2915 / 3609 | 217 |
| 2 | 0.000220626789431 | pass | 2879 / 3514 | 203 |
| 3 | 0.000165514296962 | pass | 2923 / 3580 | 209 |
| 4 | -0.000111680314261 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000176213020684 (pass), W2 0.000220626789431 (pass), W3 0.000165514296962 (pass), W4 -0.000111680314261 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000111680314261 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29994

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 29993](#phase-29993) · [Follow 29996](#phase-29996)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00522273425499 | fail | 2915 / 3609 | 217 |
| 2 | 0.0160509031199 | pass | 2879 / 3514 | 203 |
| 3 | 0.0145135566188 | pass | 2923 / 3580 | 209 |
| 4 | -0.00992268041237 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.00522273425499 (fail), W2 0.0160509031199 (pass), W3 0.0145135566188 (pass), W4 -0.00992268041237 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00992268041237 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 29995

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 29993](#phase-29993) · [Follow 29997](#phase-29997)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.7547154337e-06 | pass | 2915 / 3609 | 217 |
| 2 | 7.87868773548e-06 | pass | 2879 / 3514 | 203 |
| 3 | -1.46490658961e-06 | fail | 2923 / 3580 | 209 |
| 4 | 6.73569044607e-06 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.7547154337e-06 (pass), W2 7.87868773548e-06 (pass), W3 -1.46490658961e-06 (fail), W4 6.73569044607e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 6.73569044607e-06 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 29996

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 29994](#phase-29994)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000277735687297 | pass | 2915 / 3609 | 217 |
| 2 | 0.000184661952808 | pass | 2879 / 3514 | 203 |
| 3 | 7.14136525989e-06 | pass | 2923 / 3580 | 209 |
| 4 | -0.000223867319929 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000277735687297 (pass), W2 0.000184661952808 (pass), W3 7.14136525989e-06 (pass), W4 -0.000223867319929 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000223867319929 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 29997

Na, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 29995](#phase-29995)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000305382753865 | fail | 2915 / 3609 | 217 |
| 2 | -0.000376541591609 | fail | 2879 / 3514 | 203 |
| 3 | -8.76626770312e-05 | fail | 2923 / 3580 | 209 |
| 4 | -0.000109386144712 | fail | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000305382753865 (fail), W2 -0.000376541591609 (fail), W3 -8.76626770312e-05 (fail), W4 -0.000109386144712 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000109386144712 (fail), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 29998

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 29999](#phase-29999) · [Follow 30000](#phase-30000)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00111338158941 | pass | 2915 / 3609 | 217 |
| 2 | 0.00108399623109 | pass | 2879 / 3514 | 203 |
| 3 | 0.00135439058602 | pass | 2923 / 3580 | 209 |
| 4 | 0.000930905228667 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00111338158941 (pass), W2 0.00108399623109 (pass), W3 0.00135439058602 (pass), W4 0.000930905228667 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000930905228667 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 29999

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 29998](#phase-29998) · [Follow 30001](#phase-30001)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0391705069124 | pass | 2915 / 3609 | 217 |
| 2 | 0.035960591133 | pass | 2879 / 3514 | 203 |
| 3 | 0.0232057416268 | pass | 2923 / 3580 | 209 |
| 4 | 0.0115549828179 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0391705069124 (pass), W2 0.035960591133 (pass), W3 0.0232057416268 (pass), W4 0.0115549828179 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0115549828179 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30000

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 29998](#phase-29998) · [Follow 30002](#phase-30002)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.62762672919e-05 | pass | 2915 / 3609 | 217 |
| 2 | 3.78689738076e-05 | pass | 2879 / 3514 | 203 |
| 3 | 1.66129880612e-05 | pass | 2923 / 3580 | 209 |
| 4 | 1.14361479064e-05 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.62762672919e-05 (pass), W2 3.78689738076e-05 (pass), W3 1.66129880612e-05 (pass), W4 1.14361479064e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 1.14361479064e-05 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30001

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 29999](#phase-29999)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00106341185299 | pass | 2915 / 3609 | 217 |
| 2 | 0.0011095034764 | pass | 2879 / 3514 | 203 |
| 3 | 0.00136156390533 | pass | 2923 / 3580 | 209 |
| 4 | 0.00100031745127 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00106341185299 (pass), W2 0.0011095034764 (pass), W3 0.00136156390533 (pass), W4 0.00100031745127 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00100031745127 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30002

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30000](#phase-30000)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00135329502224 | pass | 2915 / 3609 | 217 |
| 2 | 0.00105578733526 | pass | 2879 / 3514 | 203 |
| 3 | 0.00142740859904 | pass | 2923 / 3580 | 209 |
| 4 | 0.000886233178598 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00135329502224 (pass), W2 0.00105578733526 (pass), W3 0.00142740859904 (pass), W4 0.000886233178598 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000886233178598 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30003

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30004](#phase-30004) · [Follow 30005](#phase-30005)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00112874303328 | pass | 2915 / 3609 | 217 |
| 2 | 0.00113703342605 | pass | 2879 / 3514 | 203 |
| 3 | 0.00136957388098 | pass | 2923 / 3580 | 209 |
| 4 | 0.000982520532239 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00112874303328 (pass), W2 0.00113703342605 (pass), W3 0.00136957388098 (pass), W4 0.000982520532239 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000982520532239 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30004

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30003](#phase-30003) · [Follow 30006](#phase-30006)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0391705069124 | pass | 2915 / 3609 | 217 |
| 2 | 0.0343185550082 | pass | 2879 / 3514 | 203 |
| 3 | 0.0232057416268 | pass | 2923 / 3580 | 209 |
| 4 | 0.0115549828179 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0391705069124 (pass), W2 0.0343185550082 (pass), W3 0.0232057416268 (pass), W4 0.0115549828179 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0115549828179 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30005

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30003](#phase-30003) · [Follow 30007](#phase-30007)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.77354837657e-05 | pass | 2915 / 3609 | 217 |
| 2 | 4.21682745961e-05 | pass | 2879 / 3514 | 203 |
| 3 | 1.86847129144e-05 | pass | 2923 / 3580 | 209 |
| 4 | 9.01285925498e-06 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.77354837657e-05 (pass), W2 4.21682745961e-05 (pass), W3 1.86847129144e-05 (pass), W4 9.01285925498e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.01285925498e-06 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30006

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30004](#phase-30004)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00108034792767 | pass | 2915 / 3609 | 217 |
| 2 | 0.00118486109267 | pass | 2879 / 3514 | 203 |
| 3 | 0.00140409228823 | pass | 2923 / 3580 | 209 |
| 4 | 0.00106835732029 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00108034792767 (pass), W2 0.00118486109267 (pass), W3 0.00140409228823 (pass), W4 0.00106835732029 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00106835732029 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30007

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30005](#phase-30005)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00140777937089 | pass | 2915 / 3609 | 217 |
| 2 | 0.00115438325132 | pass | 2879 / 3514 | 203 |
| 3 | 0.00146719267487 | pass | 2923 / 3580 | 209 |
| 4 | 0.000966588090861 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00140777937089 (pass), W2 0.00115438325132 (pass), W3 0.00146719267487 (pass), W4 0.000966588090861 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000966588090861 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30008

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30009](#phase-30009) · [Follow 30010](#phase-30010)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00116632926695 | pass | 2915 / 3609 | 217 |
| 2 | 0.000975946337792 | pass | 2879 / 3514 | 203 |
| 3 | 0.00163045142071 | pass | 2923 / 3580 | 209 |
| 4 | 0.00106419208313 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00116632926695 (pass), W2 0.000975946337792 (pass), W3 0.00163045142071 (pass), W4 0.00106419208313 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00106419208313 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30009

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30008](#phase-30008) · [Follow 30011](#phase-30011)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0391705069124 | pass | 2915 / 3609 | 217 |
| 2 | 0.035960591133 | pass | 2879 / 3514 | 203 |
| 3 | 0.0232057416268 | pass | 2923 / 3580 | 209 |
| 4 | 0.0115549828179 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0391705069124 (pass), W2 0.035960591133 (pass), W3 0.0232057416268 (pass), W4 0.0115549828179 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0115549828179 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30010

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30008](#phase-30008) · [Follow 30012](#phase-30012)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.23839501447e-05 | pass | 2915 / 3609 | 217 |
| 2 | 3.88072553642e-05 | pass | 2879 / 3514 | 203 |
| 3 | 1.75357033543e-05 | pass | 2923 / 3580 | 209 |
| 4 | 5.87964000968e-06 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 3.23839501447e-05 (pass), W2 3.88072553642e-05 (pass), W3 1.75357033543e-05 (pass), W4 5.87964000968e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 5.87964000968e-06 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30011

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30009](#phase-30009)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000993106072477 | pass | 2915 / 3609 | 217 |
| 2 | 0.00085810850309 | pass | 2879 / 3514 | 203 |
| 3 | 0.00157581514938 | pass | 2923 / 3580 | 209 |
| 4 | 0.00106601955249 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000993106072477 (pass), W2 0.00085810850309 (pass), W3 0.00157581514938 (pass), W4 0.00106601955249 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00106601955249 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30012

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30010](#phase-30010)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00140692495747 | pass | 2915 / 3609 | 217 |
| 2 | 0.000935456646035 | pass | 2879 / 3514 | 203 |
| 3 | 0.00158913223596 | pass | 2923 / 3580 | 209 |
| 4 | 0.000959860346798 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00140692495747 (pass), W2 0.000935456646035 (pass), W3 0.00158913223596 (pass), W4 0.000959860346798 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000959860346798 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30013

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30014](#phase-30014) · [Follow 30015](#phase-30015)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00110924888519 | pass | 2915 / 3609 | 217 |
| 2 | 0.00121397886005 | pass | 2879 / 3514 | 203 |
| 3 | 0.00129454168378 | pass | 2923 / 3580 | 209 |
| 4 | 0.000955865373955 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00110924888519 (pass), W2 0.00121397886005 (pass), W3 0.00129454168378 (pass), W4 0.000955865373955 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000955865373955 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30014

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30013](#phase-30013) · [Follow 30016](#phase-30016)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0391705069124 | pass | 2915 / 3609 | 217 |
| 2 | 0.035960591133 | pass | 2879 / 3514 | 203 |
| 3 | 0.0232057416268 | pass | 2923 / 3580 | 209 |
| 4 | 0.0115549828179 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0391705069124 (pass), W2 0.035960591133 (pass), W3 0.0232057416268 (pass), W4 0.0115549828179 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0115549828179 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30015

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30013](#phase-30013) · [Follow 30017](#phase-30017)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.54328169062e-05 | pass | 2915 / 3609 | 217 |
| 2 | 4.85699377549e-05 | pass | 2879 / 3514 | 203 |
| 3 | 2.91919470182e-05 | pass | 2923 / 3580 | 209 |
| 4 | 2.19228507282e-05 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.54328169062e-05 (pass), W2 4.85699377549e-05 (pass), W3 2.91919470182e-05 (pass), W4 2.19228507282e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.19228507282e-05 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30016

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30014](#phase-30014)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00104889046921 | pass | 2915 / 3609 | 217 |
| 2 | 0.00118782611175 | pass | 2879 / 3514 | 203 |
| 3 | 0.00134256131278 | pass | 2923 / 3580 | 209 |
| 4 | 0.00120398999652 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00104889046921 (pass), W2 0.00118782611175 (pass), W3 0.00134256131278 (pass), W4 0.00120398999652 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00120398999652 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30017

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30015](#phase-30015)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000119153940284 | pass | 2915 / 3609 | 217 |
| 2 | 0.000159095731801 | pass | 2879 / 3514 | 203 |
| 3 | 7.13760394021e-05 | pass | 2923 / 3580 | 209 |
| 4 | 8.43121846708e-06 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000119153940284 (pass), W2 0.000159095731801 (pass), W3 7.13760394021e-05 (pass), W4 8.43121846708e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 8.43121846708e-06 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30018

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30019](#phase-30019) · [Follow 30020](#phase-30020)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00113117024307 | pass | 2915 / 3609 | 217 |
| 2 | 0.00103887091216 | pass | 2879 / 3514 | 203 |
| 3 | 0.00142032548531 | pass | 2923 / 3580 | 209 |
| 4 | 0.000952220379856 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00113117024307 (pass), W2 0.00103887091216 (pass), W3 0.00142032548531 (pass), W4 0.000952220379856 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000952220379856 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30019

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30018](#phase-30018) · [Follow 30021](#phase-30021)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0391705069124 | pass | 2915 / 3609 | 217 |
| 2 | 0.0343185550082 | pass | 2879 / 3514 | 203 |
| 3 | 0.0232057416268 | pass | 2923 / 3580 | 209 |
| 4 | 0.0132731958763 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0391705069124 (pass), W2 0.0343185550082 (pass), W3 0.0232057416268 (pass), W4 0.0132731958763 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0132731958763 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30020

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30018](#phase-30018) · [Follow 30022](#phase-30022)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.44269899157e-05 | pass | 2915 / 3609 | 217 |
| 2 | 3.57146352159e-05 | pass | 2879 / 3514 | 203 |
| 3 | 1.36869716817e-05 | pass | 2923 / 3580 | 209 |
| 4 | 9.40345768488e-06 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.44269899157e-05 (pass), W2 3.57146352159e-05 (pass), W3 1.36869716817e-05 (pass), W4 9.40345768488e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 9.40345768488e-06 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30021

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30019](#phase-30019)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0010356594728 | pass | 2915 / 3609 | 217 |
| 2 | 0.00103888257499 | pass | 2879 / 3514 | 203 |
| 3 | 0.00156282821824 | pass | 2923 / 3580 | 209 |
| 4 | 0.00118173982073 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.0010356594728 (pass), W2 0.00103888257499 (pass), W3 0.00156282821824 (pass), W4 0.00118173982073 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00118173982073 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30022

Na, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30020](#phase-30020)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00126259750187 | pass | 2915 / 3609 | 217 |
| 2 | 0.000819033998052 | pass | 2879 / 3514 | 203 |
| 3 | 0.0014078407891 | pass | 2923 / 3580 | 209 |
| 4 | 0.000918150186699 | pass | 2824 / 3511 | 194 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00126259750187 (pass), W2 0.000819033998052 (pass), W3 0.0014078407891 (pass), W4 0.000918150186699 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000918150186699 (pass), with 2824 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
