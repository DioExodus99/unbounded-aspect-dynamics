# First-snapshot water forecasts

## Phase 32073

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32074](#phase-32074) · [Follow 32075](#phase-32075)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000104256584778 | pass | 3802 / 3984 | 97 |
| 2 | 6.21562480557e-06 | pass | 3763 / 3892 | 79 |
| 3 | -0.000127076250358 | fail | 3788 / 3933 | 89 |
| 4 | 8.2384810797e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000104256584778 (pass), W2 6.21562480557e-06 (pass), W3 -0.000127076250358 (fail), W4 8.2384810797e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 8.2384810797e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32074

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 32073](#phase-32073) · [Follow 32076](#phase-32076)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.042439862543 | pass | 3802 / 3984 | 97 |
| 2 | 0.00727848101266 | pass | 3763 / 3892 | 79 |
| 3 | 0.0201177100054 | pass | 3788 / 3933 | 89 |
| 4 | 0.0171653796654 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.042439862543 (pass), W2 0.00727848101266 (pass), W3 0.0201177100054 (pass), W4 0.0171653796654 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0171653796654 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 32075

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 32073](#phase-32073) · [Follow 32077](#phase-32077)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.74551431773e-05 | fail | 3802 / 3984 | 97 |
| 2 | -2.40664269359e-05 | fail | 3763 / 3892 | 79 |
| 3 | -2.69459083526e-05 | fail | 3788 / 3933 | 89 |
| 4 | 9.3690941238e-06 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.74551431773e-05 (fail), W2 -2.40664269359e-05 (fail), W3 -2.69459083526e-05 (fail), W4 9.3690941238e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 9.3690941238e-06 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 32076

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 32074](#phase-32074)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000115530439625 | pass | 3802 / 3984 | 97 |
| 2 | 7.80726489236e-05 | pass | 3763 / 3892 | 79 |
| 3 | -0.000146587573731 | fail | 3788 / 3933 | 89 |
| 4 | 3.72277739425e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000115530439625 (pass), W2 7.80726489236e-05 (pass), W3 -0.000146587573731 (fail), W4 3.72277739425e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 3.72277739425e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32077

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 32075](#phase-32075)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.19783362419e-05 | fail | 3802 / 3984 | 97 |
| 2 | -0.000104355677037 | fail | 3763 / 3892 | 79 |
| 3 | -0.000216225105299 | fail | 3788 / 3933 | 89 |
| 4 | -3.68599614279e-05 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -5.19783362419e-05 (fail), W2 -0.000104355677037 (fail), W3 -0.000216225105299 (fail), W4 -3.68599614279e-05 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.68599614279e-05 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 32078

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32079](#phase-32079) · [Follow 32080](#phase-32080)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000101232571199 | pass | 3802 / 3984 | 97 |
| 2 | -9.73107147732e-06 | fail | 3763 / 3892 | 79 |
| 3 | -0.000127397728466 | fail | 3788 / 3933 | 89 |
| 4 | 8.33687728753e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000101232571199 (pass), W2 -9.73107147732e-06 (fail), W3 -0.000127397728466 (fail), W4 8.33687728753e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 8.33687728753e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 28. UAD sphere (0.648648648649, 0.216216216216, -0.72972972973).

## Phase 32079

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 32078](#phase-32078) · [Follow 32081](#phase-32081)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0465635738832 | pass | 3802 / 3984 | 97 |
| 2 | 0.00411392405063 | pass | 3763 / 3892 | 79 |
| 3 | 0.0173087212413 | pass | 3788 / 3933 | 89 |
| 4 | 0.0104086229086 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0465635738832 (pass), W2 0.00411392405063 (pass), W3 0.0173087212413 (pass), W4 0.0104086229086 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0104086229086 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 32080

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 32078](#phase-32078) · [Follow 32082](#phase-32082)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.68188651139e-05 | fail | 3802 / 3984 | 97 |
| 2 | -2.35963079967e-05 | fail | 3763 / 3892 | 79 |
| 3 | -2.61914315185e-05 | fail | 3788 / 3933 | 89 |
| 4 | 1.03086313421e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.68188651139e-05 (fail), W2 -2.35963079967e-05 (fail), W3 -2.61914315185e-05 (fail), W4 1.03086313421e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.03086313421e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 32081

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 32079](#phase-32079)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000103852627759 | pass | 3802 / 3984 | 97 |
| 2 | 3.95470681933e-05 | pass | 3763 / 3892 | 79 |
| 3 | -0.000154581309247 | fail | 3788 / 3933 | 89 |
| 4 | 2.20993774969e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000103852627759 (pass), W2 3.95470681933e-05 (pass), W3 -0.000154581309247 (fail), W4 2.20993774969e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.20993774969e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32082

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 32080](#phase-32080)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.03212959364e-05 | fail | 3802 / 3984 | 97 |
| 2 | -0.000135901087898 | fail | 3763 / 3892 | 79 |
| 3 | -0.000225201421386 | fail | 3788 / 3933 | 89 |
| 4 | -2.87406656383e-05 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -4.03212959364e-05 (fail), W2 -0.000135901087898 (fail), W3 -0.000225201421386 (fail), W4 -2.87406656383e-05 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.87406656383e-05 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 32083

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32084](#phase-32084) · [Follow 32085](#phase-32085)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.98690190652e-05 | pass | 3802 / 3984 | 97 |
| 2 | -9.19725575305e-05 | fail | 3763 / 3892 | 79 |
| 3 | -9.32755118463e-05 | fail | 3788 / 3933 | 89 |
| 4 | 9.32690727348e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 5.98690190652e-05 (pass), W2 -9.19725575305e-05 (fail), W3 -9.32755118463e-05 (fail), W4 9.32690727348e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 9.32690727348e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 28. UAD sphere (0.648648648649, 0.216216216216, -0.72972972973).

## Phase 32084

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 32083](#phase-32083) · [Follow 32086](#phase-32086)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.042439862543 | pass | 3802 / 3984 | 97 |
| 2 | 0.00727848101266 | pass | 3763 / 3892 | 79 |
| 3 | 0.0201177100054 | pass | 3788 / 3933 | 89 |
| 4 | 0.0171653796654 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.042439862543 (pass), W2 0.00727848101266 (pass), W3 0.0201177100054 (pass), W4 0.0171653796654 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0171653796654 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 32085

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 32083](#phase-32083) · [Follow 32087](#phase-32087)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.44517584546e-05 | fail | 3802 / 3984 | 97 |
| 2 | -7.69075596953e-06 | fail | 3763 / 3892 | 79 |
| 3 | -1.94629332962e-05 | fail | 3788 / 3933 | 89 |
| 4 | 2.28214332284e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.44517584546e-05 (fail), W2 -7.69075596953e-06 (fail), W3 -1.94629332962e-05 (fail), W4 2.28214332284e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.28214332284e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 32086

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 32084](#phase-32084)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.00707871284e-05 | pass | 3802 / 3984 | 97 |
| 2 | 7.29258491545e-05 | pass | 3763 / 3892 | 79 |
| 3 | -0.000152238235972 | fail | 3788 / 3933 | 89 |
| 4 | 7.98187718832e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 9.00707871284e-05 (pass), W2 7.29258491545e-05 (pass), W3 -0.000152238235972 (fail), W4 7.98187718832e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 7.98187718832e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32087

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 32085](#phase-32085)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000116094034398 | fail | 3802 / 3984 | 97 |
| 2 | -0.000119160207886 | fail | 3763 / 3892 | 79 |
| 3 | -0.000227921455104 | fail | 3788 / 3933 | 89 |
| 4 | -0.000123225724437 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000116094034398 (fail), W2 -0.000119160207886 (fail), W3 -0.000227921455104 (fail), W4 -0.000123225724437 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000123225724437 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 32088

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32089](#phase-32089) · [Follow 32090](#phase-32090)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000103655125493 | pass | 3802 / 3984 | 97 |
| 2 | 8.55833302442e-06 | pass | 3763 / 3892 | 79 |
| 3 | -0.000128070568714 | fail | 3788 / 3933 | 89 |
| 4 | 8.1705474698e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000103655125493 (pass), W2 8.55833302442e-06 (pass), W3 -0.000128070568714 (fail), W4 8.1705474698e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 8.1705474698e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32089

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 32088](#phase-32088) · [Follow 32091](#phase-32091)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.042439862543 | pass | 3802 / 3984 | 97 |
| 2 | 0.00727848101266 | pass | 3763 / 3892 | 79 |
| 3 | 0.0201177100054 | pass | 3788 / 3933 | 89 |
| 4 | 0.0171653796654 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.042439862543 (pass), W2 0.00727848101266 (pass), W3 0.0201177100054 (pass), W4 0.0171653796654 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0171653796654 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 32090

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 32088](#phase-32088) · [Follow 32092](#phase-32092)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.73836792545e-05 | fail | 3802 / 3984 | 97 |
| 2 | -2.37021795495e-05 | fail | 3763 / 3892 | 79 |
| 3 | -2.69676908116e-05 | fail | 3788 / 3933 | 89 |
| 4 | 9.49091874277e-06 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.73836792545e-05 (fail), W2 -2.37021795495e-05 (fail), W3 -2.69676908116e-05 (fail), W4 9.49091874277e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.49091874277e-06 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 32091

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 32089](#phase-32089)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000116043472299 | pass | 3802 / 3984 | 97 |
| 2 | 7.33834823771e-05 | pass | 3763 / 3892 | 79 |
| 3 | -0.000148650849338 | fail | 3788 / 3933 | 89 |
| 4 | 3.73153223134e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000116043472299 (pass), W2 7.33834823771e-05 (pass), W3 -0.000148650849338 (fail), W4 3.73153223134e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.73153223134e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32092

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 32090](#phase-32090)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000293113667855 | fail | 3802 / 3984 | 97 |
| 2 | -0.000696083847381 | fail | 3763 / 3892 | 79 |
| 3 | -0.00070828735407 | fail | 3788 / 3933 | 89 |
| 4 | -0.000422434063087 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000293113667855 (fail), W2 -0.000696083847381 (fail), W3 -0.00070828735407 (fail), W4 -0.000422434063087 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000422434063087 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 32093

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32094](#phase-32094) · [Follow 32095](#phase-32095)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.78998912318e-05 | pass | 3802 / 3984 | 97 |
| 2 | -2.59008903928e-05 | fail | 3763 / 3892 | 79 |
| 3 | -8.66035089829e-05 | fail | 3788 / 3933 | 89 |
| 4 | 7.13408983616e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 9.78998912318e-05 (pass), W2 -2.59008903928e-05 (fail), W3 -8.66035089829e-05 (fail), W4 7.13408983616e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 7.13408983616e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 28. UAD sphere (0.648648648649, 0.216216216216, -0.72972972973).

## Phase 32094

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 32093](#phase-32093) · [Follow 32096](#phase-32096)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0390034364261 | pass | 3802 / 3984 | 97 |
| 2 | 0.00727848101266 | pass | 3763 / 3892 | 79 |
| 3 | 0.0201177100054 | pass | 3788 / 3933 | 89 |
| 4 | 0.0171653796654 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0390034364261 (pass), W2 0.00727848101266 (pass), W3 0.0201177100054 (pass), W4 0.0171653796654 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0171653796654 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 32095

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 32093](#phase-32093) · [Follow 32097](#phase-32097)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.67111933602e-05 | fail | 3802 / 3984 | 97 |
| 2 | -1.76058092362e-05 | fail | 3763 / 3892 | 79 |
| 3 | -1.29458977277e-05 | fail | 3788 / 3933 | 89 |
| 4 | 6.77586933422e-06 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.67111933602e-05 (fail), W2 -1.76058092362e-05 (fail), W3 -1.29458977277e-05 (fail), W4 6.77586933422e-06 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 6.77586933422e-06 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 32096

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 32094](#phase-32094)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000134692986993 | pass | 3802 / 3984 | 97 |
| 2 | 7.91094482338e-05 | pass | 3763 / 3892 | 79 |
| 3 | -8.73983633943e-05 | fail | 3788 / 3933 | 89 |
| 4 | 2.48135087228e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000134692986993 (pass), W2 7.91094482338e-05 (pass), W3 -8.73983633943e-05 (fail), W4 2.48135087228e-05 (pass). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 2.48135087228e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32097

K, 200 ps, shell, original water absent at the endpoint, clue within about 41 degrees of the starting chloride direction (cosine at least 0.75), baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 32095](#phase-32095)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.41494115499e-05 | fail | 3802 / 3984 | 97 |
| 2 | -6.57318756479e-05 | fail | 3763 / 3892 | 79 |
| 3 | -0.000226502079186 | fail | 3788 / 3933 | 89 |
| 4 | -8.96681743022e-05 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -4.41494115499e-05 (fail), W2 -6.57318756479e-05 (fail), W3 -0.000226502079186 (fail), W4 -8.96681743022e-05 (fail). |
| When | When were the cues and outcomes read? Read within about 41 degrees of the starting chloride direction (cosine at least 0.75) at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -8.96681743022e-05 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 32098

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32099](#phase-32099) · [Follow 32100](#phase-32100)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.65452436504e-05 | fail | 3802 / 3984 | 97 |
| 2 | -1.58661054942e-05 | fail | 3763 / 3892 | 79 |
| 3 | 2.99419350327e-05 | pass | 3788 / 3933 | 89 |
| 4 | 2.69266609084e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -7.65452436504e-05 (fail), W2 -1.58661054942e-05 (fail), W3 2.99419350327e-05 (pass), W4 2.69266609084e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 2.69266609084e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32099

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 32098](#phase-32098) · [Follow 32101](#phase-32101)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0810996563574 | fail | 3802 / 3984 | 97 |
| 2 | -0.007805907173 | fail | 3763 / 3892 | 79 |
| 3 | 0.0246655965757 | pass | 3788 / 3933 | 89 |
| 4 | -0.00212355212355 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0810996563574 (fail), W2 -0.007805907173 (fail), W3 0.0246655965757 (pass), W4 -0.00212355212355 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00212355212355 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 32100

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 32098](#phase-32098) · [Follow 32102](#phase-32102)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.73363868773e-07 | fail | 3802 / 3984 | 97 |
| 2 | 6.77443808645e-07 | pass | 3763 / 3892 | 79 |
| 3 | 2.63990537792e-07 | pass | 3788 / 3933 | 89 |
| 4 | 3.62667944854e-07 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -3.73363868773e-07 (fail), W2 6.77443808645e-07 (pass), W3 2.63990537792e-07 (pass), W4 3.62667944854e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 3.62667944854e-07 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 32101

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 32099](#phase-32099)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.26372548323e-05 | fail | 3802 / 3984 | 97 |
| 2 | -5.77139012974e-05 | fail | 3763 / 3892 | 79 |
| 3 | 3.23720649068e-05 | pass | 3788 / 3933 | 89 |
| 4 | 4.00939608594e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.26372548323e-05 (fail), W2 -5.77139012974e-05 (fail), W3 3.23720649068e-05 (pass), W4 4.00939608594e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 4.00939608594e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32102

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 32100](#phase-32100)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000258409058399 | fail | 3802 / 3984 | 97 |
| 2 | -0.000239975928721 | fail | 3763 / 3892 | 79 |
| 3 | 4.54614531051e-05 | pass | 3788 / 3933 | 89 |
| 4 | -0.000205756931929 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000258409058399 (fail), W2 -0.000239975928721 (fail), W3 4.54614531051e-05 (pass), W4 -0.000205756931929 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000205756931929 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 32103

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32104](#phase-32104) · [Follow 32105](#phase-32105)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.82108199981e-05 | fail | 3802 / 3984 | 97 |
| 2 | -1.53561560336e-05 | fail | 3763 / 3892 | 79 |
| 3 | 3.00168206663e-05 | pass | 3788 / 3933 | 89 |
| 4 | 2.41394333594e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -7.82108199981e-05 (fail), W2 -1.53561560336e-05 (fail), W3 3.00168206663e-05 (pass), W4 2.41394333594e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.41394333594e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32104

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 32103](#phase-32103) · [Follow 32106](#phase-32106)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0790378006873 | fail | 3802 / 3984 | 97 |
| 2 | -0.00527426160338 | fail | 3763 / 3892 | 79 |
| 3 | 0.0269127875869 | pass | 3788 / 3933 | 89 |
| 4 | -0.00212355212355 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0790378006873 (fail), W2 -0.00527426160338 (fail), W3 0.0269127875869 (pass), W4 -0.00212355212355 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00212355212355 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 32105

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 32103](#phase-32103) · [Follow 32107](#phase-32107)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 8.00275274019e-08 | pass | 3802 / 3984 | 97 |
| 2 | 7.80469007071e-07 | pass | 3763 / 3892 | 79 |
| 3 | 8.06766931837e-07 | pass | 3788 / 3933 | 89 |
| 4 | 6.68404758447e-07 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 8.00275274019e-08 (pass), W2 7.80469007071e-07 (pass), W3 8.06766931837e-07 (pass), W4 6.68404758447e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 6.68404758447e-07 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 32106

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 32104](#phase-32104)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.53404456335e-05 | fail | 3802 / 3984 | 97 |
| 2 | -5.50171517856e-05 | fail | 3763 / 3892 | 79 |
| 3 | 2.99644803556e-05 | pass | 3788 / 3933 | 89 |
| 4 | 3.11568801308e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.53404456335e-05 (fail), W2 -5.50171517856e-05 (fail), W3 2.99644803556e-05 (pass), W4 3.11568801308e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.11568801308e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32107

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 32105](#phase-32105)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00023197611554 | fail | 3802 / 3984 | 97 |
| 2 | -0.000229635247545 | fail | 3763 / 3892 | 79 |
| 3 | 2.80617327074e-05 | pass | 3788 / 3933 | 89 |
| 4 | -0.000191813264091 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.00023197611554 (fail), W2 -0.000229635247545 (fail), W3 2.80617327074e-05 (pass), W4 -0.000191813264091 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000191813264091 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 32108

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32109](#phase-32109) · [Follow 32110](#phase-32110)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.84098253376e-05 | fail | 3802 / 3984 | 97 |
| 2 | -3.24660523563e-05 | fail | 3763 / 3892 | 79 |
| 3 | -1.21463190833e-05 | fail | 3788 / 3933 | 89 |
| 4 | 4.11335752771e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -7.84098253376e-05 (fail), W2 -3.24660523563e-05 (fail), W3 -1.21463190833e-05 (fail), W4 4.11335752771e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 4.11335752771e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 32109

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 32108](#phase-32108) · [Follow 32111](#phase-32111)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0312714776632 | fail | 3802 / 3984 | 97 |
| 2 | -0.0170886075949 | fail | 3763 / 3892 | 79 |
| 3 | 0.0610219368646 | pass | 3788 / 3933 | 89 |
| 4 | 0.016537966538 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0312714776632 (fail), W2 -0.0170886075949 (fail), W3 0.0610219368646 (pass), W4 0.016537966538 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.016537966538 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32110

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 32108](#phase-32108) · [Follow 32112](#phase-32112)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.05464202595e-07 | fail | 3802 / 3984 | 97 |
| 2 | 9.25618536097e-07 | pass | 3763 / 3892 | 79 |
| 3 | 5.34092508684e-07 | pass | 3788 / 3933 | 89 |
| 4 | -3.94296579187e-07 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.05464202595e-07 (fail), W2 9.25618536097e-07 (pass), W3 5.34092508684e-07 (pass), W4 -3.94296579187e-07 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.94296579187e-07 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 32111

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 32109](#phase-32109)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000110663145869 | fail | 3802 / 3984 | 97 |
| 2 | -0.00016951097529 | fail | 3763 / 3892 | 79 |
| 3 | 8.54079103877e-06 | pass | 3788 / 3933 | 89 |
| 4 | 3.08590587342e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000110663145869 (fail), W2 -0.00016951097529 (fail), W3 8.54079103877e-06 (pass), W4 3.08590587342e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 3.08590587342e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32112

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 32110](#phase-32110)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00026392508497 | fail | 3802 / 3984 | 97 |
| 2 | -0.000197179255025 | fail | 3763 / 3892 | 79 |
| 3 | 0.000112947777556 | pass | 3788 / 3933 | 89 |
| 4 | -0.000172841162977 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.00026392508497 (fail), W2 -0.000197179255025 (fail), W3 0.000112947777556 (pass), W4 -0.000172841162977 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000172841162977 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 32113

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32114](#phase-32114) · [Follow 32115](#phase-32115)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.51747241391e-05 | fail | 3802 / 3984 | 97 |
| 2 | -1.82355678567e-05 | fail | 3763 / 3892 | 79 |
| 3 | 2.91531821831e-05 | pass | 3788 / 3933 | 89 |
| 4 | 2.4634802914e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -7.51747241391e-05 (fail), W2 -1.82355678567e-05 (fail), W3 2.91531821831e-05 (pass), W4 2.4634802914e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 2.4634802914e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32114

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 32113](#phase-32113) · [Follow 32116](#phase-32116)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0810996563574 | fail | 3802 / 3984 | 97 |
| 2 | -0.007805907173 | fail | 3763 / 3892 | 79 |
| 3 | 0.0246655965757 | pass | 3788 / 3933 | 89 |
| 4 | -0.00212355212355 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0810996563574 (fail), W2 -0.007805907173 (fail), W3 0.0246655965757 (pass), W4 -0.00212355212355 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00212355212355 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 32115

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 32113](#phase-32113) · [Follow 32117](#phase-32117)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.77440815071e-07 | fail | 3802 / 3984 | 97 |
| 2 | 6.5982245907e-07 | pass | 3763 / 3892 | 79 |
| 3 | 2.617343946e-07 | pass | 3788 / 3933 | 89 |
| 4 | 3.5877929799e-07 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -3.77440815071e-07 (fail), W2 6.5982245907e-07 (pass), W3 2.617343946e-07 (pass), W4 3.5877929799e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.5877929799e-07 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 32116

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 32114](#phase-32114)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.09450866521e-05 | fail | 3802 / 3984 | 97 |
| 2 | -5.6982826923e-05 | fail | 3763 / 3892 | 79 |
| 3 | 2.97829638859e-05 | pass | 3788 / 3933 | 89 |
| 4 | 3.59437170555e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -5.09450866521e-05 (fail), W2 -5.6982826923e-05 (fail), W3 2.97829638859e-05 (pass), W4 3.59437170555e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 3.59437170555e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 32117

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 32115](#phase-32115)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.61967666881e-05 | fail | 3802 / 3984 | 97 |
| 2 | -0.000157582390806 | fail | 3763 / 3892 | 79 |
| 3 | -0.000287519118857 | fail | 3788 / 3933 | 89 |
| 4 | -0.000506919902389 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -3.61967666881e-05 (fail), W2 -0.000157582390806 (fail), W3 -0.000287519118857 (fail), W4 -0.000506919902389 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000506919902389 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 32118

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 32119](#phase-32119) · [Follow 32120](#phase-32120)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.48569419807e-05 | pass | 3802 / 3984 | 97 |
| 2 | 7.52049820529e-05 | pass | 3763 / 3892 | 79 |
| 3 | 9.93123664095e-07 | pass | 3788 / 3933 | 89 |
| 4 | 7.77639829336e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 2.48569419807e-05 (pass), W2 7.52049820529e-05 (pass), W3 9.93123664095e-07 (pass), W4 7.77639829336e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 7.77639829336e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 32119

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 32118](#phase-32118) · [Follow 32121](#phase-32121)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0604810996564 | fail | 3802 / 3984 | 97 |
| 2 | -0.00147679324895 | fail | 3763 / 3892 | 79 |
| 3 | 0.0190476190476 | pass | 3788 / 3933 | 89 |
| 4 | -0.00888030888031 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0604810996564 (fail), W2 -0.00147679324895 (fail), W3 0.0190476190476 (pass), W4 -0.00888030888031 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00888030888031 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 32120

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 32118](#phase-32118) · [Follow 32122](#phase-32122)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.36876216248e-06 | fail | 3802 / 3984 | 97 |
| 2 | 1.63394259294e-06 | pass | 3763 / 3892 | 79 |
| 3 | 7.11385705587e-07 | pass | 3788 / 3933 | 89 |
| 4 | 1.59164938137e-07 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.36876216248e-06 (fail), W2 1.63394259294e-06 (pass), W3 7.11385705587e-07 (pass), W4 1.59164938137e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.59164938137e-07 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 32121

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 32119](#phase-32119)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.60092036569e-05 | pass | 3802 / 3984 | 97 |
| 2 | 1.4427205388e-05 | pass | 3763 / 3892 | 79 |
| 3 | -1.00234573694e-05 | fail | 3788 / 3933 | 89 |
| 4 | 8.91700238001e-05 | pass | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 6.60092036569e-05 (pass), W2 1.4427205388e-05 (pass), W3 -1.00234573694e-05 (fail), W4 8.91700238001e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 8.91700238001e-05 (pass), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 32122

K, 200 ps, shell, original water absent at the endpoint, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 32120](#phase-32120)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000175978719385 | fail | 3802 / 3984 | 97 |
| 2 | -0.000205290838442 | fail | 3763 / 3892 | 79 |
| 3 | 4.26078301542e-05 | pass | 3788 / 3933 | 89 |
| 4 | -0.000265677954765 | fail | 3867 / 4013 | 74 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000175978719385 (fail), W2 -0.000205290838442 (fail), W3 4.26078301542e-05 (pass), W4 -0.000265677954765 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000265677954765 (fail), with 3867 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).
