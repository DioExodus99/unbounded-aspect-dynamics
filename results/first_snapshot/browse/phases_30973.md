# First-snapshot water forecasts

## Phase 30973

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30974](#phase-30974) · [Follow 30975](#phase-30975)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000148175485902 | fail | 3572 / 3984 | 179 |
| 2 | -3.96958076311e-05 | fail | 3587 / 3892 | 150 |
| 3 | 7.79401268957e-05 | pass | 3585 / 3933 | 166 |
| 4 | -2.17712693238e-05 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000148175485902 (fail), W2 -3.96958076311e-05 (fail), W3 7.79401268957e-05 (pass), W4 -2.17712693238e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.17712693238e-05 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30974

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 30973](#phase-30973) · [Follow 30976](#phase-30976)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0158153764299 | fail | 3572 / 3984 | 179 |
| 2 | 0.0270873015873 | pass | 3587 / 3892 | 150 |
| 3 | 0.0323651749857 | pass | 3585 / 3933 | 166 |
| 4 | -0.0146362839614 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0158153764299 (fail), W2 0.0270873015873 (pass), W3 0.0323651749857 (pass), W4 -0.0146362839614 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0146362839614 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 30975

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 30973](#phase-30973) · [Follow 30977](#phase-30977)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.69226285002e-06 | fail | 3572 / 3984 | 179 |
| 2 | -1.17901496083e-06 | fail | 3587 / 3892 | 150 |
| 3 | 1.4533312115e-07 | pass | 3585 / 3933 | 166 |
| 4 | -2.14958530312e-07 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.69226285002e-06 (fail), W2 -1.17901496083e-06 (fail), W3 1.4533312115e-07 (pass), W4 -2.14958530312e-07 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.14958530312e-07 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30976

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30974](#phase-30974)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000128835379881 | fail | 3572 / 3984 | 179 |
| 2 | -4.56190859106e-05 | fail | 3587 / 3892 | 150 |
| 3 | 8.1026723578e-05 | pass | 3585 / 3933 | 166 |
| 4 | -7.09138155334e-05 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000128835379881 (fail), W2 -4.56190859106e-05 (fail), W3 8.1026723578e-05 (pass), W4 -7.09138155334e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.09138155334e-05 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30977

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30975](#phase-30975)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000178496746537 | fail | 3572 / 3984 | 179 |
| 2 | -0.000433560852701 | fail | 3587 / 3892 | 150 |
| 3 | -0.000502660521187 | fail | 3585 / 3933 | 166 |
| 4 | -0.000415575132346 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000178496746537 (fail), W2 -0.000433560852701 (fail), W3 -0.000502660521187 (fail), W4 -0.000415575132346 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000415575132346 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30978

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30979](#phase-30979) · [Follow 30980](#phase-30980)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000147918970229 | fail | 3572 / 3984 | 179 |
| 2 | -5.17506561707e-05 | fail | 3587 / 3892 | 150 |
| 3 | 8.31192845091e-05 | pass | 3585 / 3933 | 166 |
| 4 | -2.35534413871e-05 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000147918970229 (fail), W2 -5.17506561707e-05 (fail), W3 8.31192845091e-05 (pass), W4 -2.35534413871e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.35534413871e-05 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30979

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 30978](#phase-30978) · [Follow 30981](#phase-30981)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0517557861133 | fail | 3572 / 3984 | 179 |
| 2 | 0.0105317460317 | pass | 3587 / 3892 | 150 |
| 3 | 0.0217226047045 | pass | 3585 / 3933 | 166 |
| 4 | -0.0289073911773 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0517557861133 (fail), W2 0.0105317460317 (pass), W3 0.0217226047045 (pass), W4 -0.0289073911773 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0289073911773 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 30980

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

0 of four windows passed. Four-window answer: no. [Parent 30978](#phase-30978) · [Follow 30982](#phase-30982)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.57128870241e-06 | fail | 3572 / 3984 | 179 |
| 2 | -9.85745659261e-07 | fail | 3587 / 3892 | 150 |
| 3 | -1.95943669663e-06 | fail | 3585 / 3933 | 166 |
| 4 | -1.23450508177e-07 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.57128870241e-06 (fail), W2 -9.85745659261e-07 (fail), W3 -1.95943669663e-06 (fail), W4 -1.23450508177e-07 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.23450508177e-07 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30981

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30979](#phase-30979)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000136172237051 | fail | 3572 / 3984 | 179 |
| 2 | -6.23463140928e-05 | fail | 3587 / 3892 | 150 |
| 3 | 8.17143061954e-05 | pass | 3585 / 3933 | 166 |
| 4 | -9.47948930759e-05 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000136172237051 (fail), W2 -6.23463140928e-05 (fail), W3 8.17143061954e-05 (pass), W4 -9.47948930759e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -9.47948930759e-05 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30982

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30980](#phase-30980)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000120477892465 | fail | 3572 / 3984 | 179 |
| 2 | -0.000408109073847 | fail | 3587 / 3892 | 150 |
| 3 | -0.00051598129954 | fail | 3585 / 3933 | 166 |
| 4 | -0.000468738536082 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000120477892465 (fail), W2 -0.000408109073847 (fail), W3 -0.00051598129954 (fail), W4 -0.000468738536082 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000468738536082 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30983

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30984](#phase-30984) · [Follow 30985](#phase-30985)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.37412500726e-05 | fail | 3572 / 3984 | 179 |
| 2 | 7.59999991219e-05 | pass | 3587 / 3892 | 150 |
| 3 | 8.44597280104e-05 | pass | 3585 / 3933 | 166 |
| 4 | 0.000243705825661 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -4.37412500726e-05 (fail), W2 7.59999991219e-05 (pass), W3 8.44597280104e-05 (pass), W4 0.000243705825661 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000243705825661 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30984

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30983](#phase-30983) · [Follow 30986](#phase-30986)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.022891726523 | pass | 3572 / 3984 | 179 |
| 2 | 0.0100396825397 | pass | 3587 / 3892 | 150 |
| 3 | 0.0177352266208 | pass | 3585 / 3933 | 166 |
| 4 | 0.0324276950044 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.022891726523 (pass), W2 0.0100396825397 (pass), W3 0.0177352266208 (pass), W4 0.0324276950044 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0324276950044 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30985

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30983](#phase-30983) · [Follow 30987](#phase-30987)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.15783856594e-06 | fail | 3572 / 3984 | 179 |
| 2 | 1.38972210406e-06 | pass | 3587 / 3892 | 150 |
| 3 | 6.89135954007e-07 | pass | 3585 / 3933 | 166 |
| 4 | 2.87456370837e-06 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.15783856594e-06 (fail), W2 1.38972210406e-06 (pass), W3 6.89135954007e-07 (pass), W4 2.87456370837e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.87456370837e-06 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30986

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 30984](#phase-30984)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.54902073611e-05 | fail | 3572 / 3984 | 179 |
| 2 | 3.50541540951e-05 | pass | 3587 / 3892 | 150 |
| 3 | 0.000132745186554 | pass | 3585 / 3933 | 166 |
| 4 | 0.000143988763644 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -2.54902073611e-05 (fail), W2 3.50541540951e-05 (pass), W3 0.000132745186554 (pass), W4 0.000143988763644 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000143988763644 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 30987

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30985](#phase-30985)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000184272976295 | fail | 3572 / 3984 | 179 |
| 2 | -0.000317903808872 | fail | 3587 / 3892 | 150 |
| 3 | -0.000443611926548 | fail | 3585 / 3933 | 166 |
| 4 | -0.00029777180383 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000184272976295 (fail), W2 -0.000317903808872 (fail), W3 -0.000443611926548 (fail), W4 -0.00029777180383 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00029777180383 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30988

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

1 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30989](#phase-30989) · [Follow 30990](#phase-30990)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000148319746119 | fail | 3572 / 3984 | 179 |
| 2 | -3.78364054442e-05 | fail | 3587 / 3892 | 150 |
| 3 | 7.98015393757e-05 | pass | 3585 / 3933 | 166 |
| 4 | -2.16901645758e-05 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000148319746119 (fail), W2 -3.78364054442e-05 (fail), W3 7.98015393757e-05 (pass), W4 -2.16901645758e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.16901645758e-05 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30989

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 30988](#phase-30988) · [Follow 30991](#phase-30991)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0158153764299 | fail | 3572 / 3984 | 179 |
| 2 | 0.0270873015873 | pass | 3587 / 3892 | 150 |
| 3 | 0.0323651749857 | pass | 3585 / 3933 | 166 |
| 4 | -0.0146362839614 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0158153764299 (fail), W2 0.0270873015873 (pass), W3 0.0323651749857 (pass), W4 -0.0146362839614 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0146362839614 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 30990

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 30988](#phase-30988) · [Follow 30992](#phase-30992)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.69693867875e-06 | fail | 3572 / 3984 | 179 |
| 2 | -1.21383737484e-06 | fail | 3587 / 3892 | 150 |
| 3 | 1.25936402354e-07 | pass | 3585 / 3933 | 166 |
| 4 | -2.2582459272e-07 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.69693867875e-06 (fail), W2 -1.21383737484e-06 (fail), W3 1.25936402354e-07 (pass), W4 -2.2582459272e-07 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.2582459272e-07 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30991

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30989](#phase-30989)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00012893835227 | fail | 3572 / 3984 | 179 |
| 2 | -4.52088687672e-05 | fail | 3587 / 3892 | 150 |
| 3 | 8.35892523447e-05 | pass | 3585 / 3933 | 166 |
| 4 | -7.37469538241e-05 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.00012893835227 (fail), W2 -4.52088687672e-05 (fail), W3 8.35892523447e-05 (pass), W4 -7.37469538241e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.37469538241e-05 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30992

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 30990](#phase-30990)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000391259184078 | fail | 3572 / 3984 | 179 |
| 2 | -7.93856802355e-05 | fail | 3587 / 3892 | 150 |
| 3 | 0.000251032483919 | pass | 3585 / 3933 | 166 |
| 4 | -5.74287971175e-05 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000391259184078 (fail), W2 -7.93856802355e-05 (fail), W3 0.000251032483919 (pass), W4 -5.74287971175e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.74287971175e-05 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30993

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30994](#phase-30994) · [Follow 30995](#phase-30995)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000164903588662 | fail | 3572 / 3984 | 179 |
| 2 | -2.42519876672e-05 | fail | 3587 / 3892 | 150 |
| 3 | 9.12879032468e-05 | pass | 3585 / 3933 | 166 |
| 4 | 8.52683565658e-05 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -0.000164903588662 (fail), W2 -2.42519876672e-05 (fail), W3 9.12879032468e-05 (pass), W4 8.52683565658e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 8.52683565658e-05 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 30994

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

2 of four windows passed. Four-window answer: no. [Parent 30993](#phase-30993) · [Follow 30996](#phase-30996)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0232641660016 | fail | 3572 / 3984 | 179 |
| 2 | 0.0181984126984 | pass | 3587 / 3892 | 150 |
| 3 | 0.0293531267929 | pass | 3585 / 3933 | 166 |
| 4 | -0.0207712532866 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0232641660016 (fail), W2 0.0181984126984 (pass), W3 0.0293531267929 (pass), W4 -0.0207712532866 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0207712532866 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 30995

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30993](#phase-30993) · [Follow 30997](#phase-30997)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.43631762158e-06 | fail | 3572 / 3984 | 179 |
| 2 | -1.84428251014e-06 | fail | 3587 / 3892 | 150 |
| 3 | 2.14935386103e-07 | pass | 3585 / 3933 | 166 |
| 4 | 1.2491033411e-06 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -3.43631762158e-06 (fail), W2 -1.84428251014e-06 (fail), W3 2.14935386103e-07 (pass), W4 1.2491033411e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 1.2491033411e-06 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 30996

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 30994](#phase-30994)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00010626968168 | fail | 3572 / 3984 | 179 |
| 2 | -1.6008481302e-05 | fail | 3587 / 3892 | 150 |
| 3 | 0.000124093777463 | pass | 3585 / 3933 | 166 |
| 4 | 0.000102589350248 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.00010626968168 (fail), W2 -1.6008481302e-05 (fail), W3 0.000124093777463 (pass), W4 0.000102589350248 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000102589350248 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 30997

K, 50 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30995](#phase-30995)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000205463619879 | fail | 3572 / 3984 | 179 |
| 2 | -0.000518388366931 | fail | 3587 / 3892 | 150 |
| 3 | -0.000545077305501 | fail | 3585 / 3933 | 166 |
| 4 | -0.000597062946083 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000205463619879 (fail), W2 -0.000518388366931 (fail), W3 -0.000545077305501 (fail), W4 -0.000597062946083 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000597062946083 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30998

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30999](#phase-30999) · [Follow 31000](#phase-31000)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000713078738422 | pass | 3572 / 3984 | 179 |
| 2 | 0.000485120983578 | pass | 3587 / 3892 | 150 |
| 3 | 0.000130902990387 | pass | 3585 / 3933 | 166 |
| 4 | 0.000500646164464 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000713078738422 (pass), W2 0.000485120983578 (pass), W3 0.000130902990387 (pass), W4 0.000500646164464 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000500646164464 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30999

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30998](#phase-30998) · [Follow 31001](#phase-31001)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0196262303804 | pass | 3572 / 3984 | 179 |
| 2 | 0.0631349206349 | pass | 3587 / 3892 | 150 |
| 3 | 0.0207544463569 | pass | 3585 / 3933 | 166 |
| 4 | 0.02131171487 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0196262303804 (pass), W2 0.0631349206349 (pass), W3 0.0207544463569 (pass), W4 0.02131171487 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.02131171487 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31000

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30998](#phase-30998) · [Follow 31002](#phase-31002)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.42848288108e-06 | fail | 3572 / 3984 | 179 |
| 2 | 2.68789744854e-06 | pass | 3587 / 3892 | 150 |
| 3 | 4.97124202615e-06 | pass | 3585 / 3933 | 166 |
| 4 | 9.02285539547e-07 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -9.42848288108e-06 (fail), W2 2.68789744854e-06 (pass), W3 4.97124202615e-06 (pass), W4 9.02285539547e-07 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 9.02285539547e-07 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 31001

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30999](#phase-30999)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000696950689746 | pass | 3572 / 3984 | 179 |
| 2 | 0.000379202180732 | pass | 3587 / 3892 | 150 |
| 3 | 0.000129451815167 | pass | 3585 / 3933 | 166 |
| 4 | 0.000523298055699 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000696950689746 (pass), W2 0.000379202180732 (pass), W3 0.000129451815167 (pass), W4 0.000523298055699 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000523298055699 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31002

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31000](#phase-31000)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000872959834277 | pass | 3572 / 3984 | 179 |
| 2 | 0.000951441453083 | pass | 3587 / 3892 | 150 |
| 3 | 0.000817235669771 | pass | 3585 / 3933 | 166 |
| 4 | 0.0010143576957 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000872959834277 (pass), W2 0.000951441453083 (pass), W3 0.000817235669771 (pass), W4 0.0010143576957 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0010143576957 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31003

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31004](#phase-31004) · [Follow 31005](#phase-31005)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000765514367344 | pass | 3572 / 3984 | 179 |
| 2 | 0.000472031757658 | pass | 3587 / 3892 | 150 |
| 3 | 0.000138232761767 | pass | 3585 / 3933 | 166 |
| 4 | 0.000488382851343 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000765514367344 (pass), W2 0.000472031757658 (pass), W3 0.000138232761767 (pass), W4 0.000488382851343 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000488382851343 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31004

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31003](#phase-31003) · [Follow 31006](#phase-31006)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0196262303804 | pass | 3572 / 3984 | 179 |
| 2 | 0.0614682539683 | pass | 3587 / 3892 | 150 |
| 3 | 0.0207544463569 | pass | 3585 / 3933 | 166 |
| 4 | 0.02131171487 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0196262303804 (pass), W2 0.0614682539683 (pass), W3 0.0207544463569 (pass), W4 0.02131171487 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.02131171487 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31005

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 31003](#phase-31003) · [Follow 31007](#phase-31007)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.05359909309e-05 | fail | 3572 / 3984 | 179 |
| 2 | 3.95137418415e-06 | pass | 3587 / 3892 | 150 |
| 3 | 3.60627980182e-06 | pass | 3585 / 3933 | 166 |
| 4 | -7.403297716e-09 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.05359909309e-05 (fail), W2 3.95137418415e-06 (pass), W3 3.60627980182e-06 (pass), W4 -7.403297716e-09 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.403297716e-09 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31006

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31004](#phase-31004)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00072759785109 | pass | 3572 / 3984 | 179 |
| 2 | 0.000351774447362 | pass | 3587 / 3892 | 150 |
| 3 | 0.000112112909923 | pass | 3585 / 3933 | 166 |
| 4 | 0.000524222096791 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00072759785109 (pass), W2 0.000351774447362 (pass), W3 0.000112112909923 (pass), W4 0.000524222096791 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000524222096791 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31007

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31005](#phase-31005)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000908546004274 | pass | 3572 / 3984 | 179 |
| 2 | 0.000715945692929 | pass | 3587 / 3892 | 150 |
| 3 | 0.000667156299918 | pass | 3585 / 3933 | 166 |
| 4 | 0.000855669467046 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000908546004274 (pass), W2 0.000715945692929 (pass), W3 0.000667156299918 (pass), W4 0.000855669467046 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000855669467046 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31008

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31009](#phase-31009) · [Follow 31010](#phase-31010)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000640467183365 | pass | 3572 / 3984 | 179 |
| 2 | 0.000693732237259 | pass | 3587 / 3892 | 150 |
| 3 | 0.00014035532446 | pass | 3585 / 3933 | 166 |
| 4 | 0.000583673157705 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000640467183365 (pass), W2 0.000693732237259 (pass), W3 0.00014035532446 (pass), W4 0.000583673157705 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000583673157705 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31009

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31008](#phase-31008) · [Follow 31011](#phase-31011)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0196262303804 | pass | 3572 / 3984 | 179 |
| 2 | 0.0631349206349 | pass | 3587 / 3892 | 150 |
| 3 | 0.0207544463569 | pass | 3585 / 3933 | 166 |
| 4 | 0.02131171487 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0196262303804 (pass), W2 0.0631349206349 (pass), W3 0.0207544463569 (pass), W4 0.02131171487 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.02131171487 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31010

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 31008](#phase-31008) · [Follow 31012](#phase-31012)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -8.95118469434e-06 | fail | 3572 / 3984 | 179 |
| 2 | 2.92281366649e-06 | pass | 3587 / 3892 | 150 |
| 3 | 4.06216700332e-06 | pass | 3585 / 3933 | 166 |
| 4 | -5.75685702598e-06 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -8.95118469434e-06 (fail), W2 2.92281366649e-06 (pass), W3 4.06216700332e-06 (pass), W4 -5.75685702598e-06 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.75685702598e-06 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 31011

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31009](#phase-31009)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000676736486786 | pass | 3572 / 3984 | 179 |
| 2 | 0.000607162083457 | pass | 3587 / 3892 | 150 |
| 3 | 0.000155242124296 | pass | 3585 / 3933 | 166 |
| 4 | 0.00058195436196 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000676736486786 (pass), W2 0.000607162083457 (pass), W3 0.000155242124296 (pass), W4 0.00058195436196 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00058195436196 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31012

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31010](#phase-31010)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000925967777692 | pass | 3572 / 3984 | 179 |
| 2 | 0.000977848278652 | pass | 3587 / 3892 | 150 |
| 3 | 0.000893516076772 | pass | 3585 / 3933 | 166 |
| 4 | 0.00109919478155 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000925967777692 (pass), W2 0.000977848278652 (pass), W3 0.000893516076772 (pass), W4 0.00109919478155 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00109919478155 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31013

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31014](#phase-31014) · [Follow 31015](#phase-31015)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000710758978976 | pass | 3572 / 3984 | 179 |
| 2 | 0.000526046154629 | pass | 3587 / 3892 | 150 |
| 3 | 0.000130519247232 | pass | 3585 / 3933 | 166 |
| 4 | 0.000492669187683 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000710758978976 (pass), W2 0.000526046154629 (pass), W3 0.000130519247232 (pass), W4 0.000492669187683 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000492669187683 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31014

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31013](#phase-31013) · [Follow 31016](#phase-31016)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0196262303804 | pass | 3572 / 3984 | 179 |
| 2 | 0.0631349206349 | pass | 3587 / 3892 | 150 |
| 3 | 0.0207544463569 | pass | 3585 / 3933 | 166 |
| 4 | 0.02131171487 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0196262303804 (pass), W2 0.0631349206349 (pass), W3 0.0207544463569 (pass), W4 0.02131171487 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.02131171487 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31015

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31013](#phase-31013) · [Follow 31017](#phase-31017)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.62014590342e-06 | fail | 3572 / 3984 | 179 |
| 2 | 3.16410122283e-06 | pass | 3587 / 3892 | 150 |
| 3 | 4.92405194326e-06 | pass | 3585 / 3933 | 166 |
| 4 | 5.74373877601e-07 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -9.62014590342e-06 (fail), W2 3.16410122283e-06 (pass), W3 4.92405194326e-06 (pass), W4 5.74373877601e-07 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 5.74373877601e-07 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 31016

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31014](#phase-31014)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000697633084779 | pass | 3572 / 3984 | 179 |
| 2 | 0.000380926608162 | pass | 3587 / 3892 | 150 |
| 3 | 0.000128663735593 | pass | 3585 / 3933 | 166 |
| 4 | 0.000520343221483 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000697633084779 (pass), W2 0.000380926608162 (pass), W3 0.000128663735593 (pass), W4 0.000520343221483 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000520343221483 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31017

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31015](#phase-31015)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00030351046028 | fail | 3572 / 3984 | 179 |
| 2 | -0.000420654805783 | fail | 3587 / 3892 | 150 |
| 3 | -0.000542060671932 | fail | 3585 / 3933 | 166 |
| 4 | -0.000273990378998 | fail | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.00030351046028 (fail), W2 -0.000420654805783 (fail), W3 -0.000542060671932 (fail), W4 -0.000273990378998 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000273990378998 (fail), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31018

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31019](#phase-31019) · [Follow 31020](#phase-31020)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000797199174948 | pass | 3572 / 3984 | 179 |
| 2 | 0.00051336428207 | pass | 3587 / 3892 | 150 |
| 3 | 0.000156301723478 | pass | 3585 / 3933 | 166 |
| 4 | 0.00047015826001 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000797199174948 (pass), W2 0.00051336428207 (pass), W3 0.000156301723478 (pass), W4 0.00047015826001 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00047015826001 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31019

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31018](#phase-31018) · [Follow 31021](#phase-31021)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0196262303804 | pass | 3572 / 3984 | 179 |
| 2 | 0.0631349206349 | pass | 3587 / 3892 | 150 |
| 3 | 0.0207544463569 | pass | 3585 / 3933 | 166 |
| 4 | 0.02131171487 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0196262303804 (pass), W2 0.0631349206349 (pass), W3 0.0207544463569 (pass), W4 0.02131171487 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.02131171487 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31020

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31018](#phase-31018) · [Follow 31022](#phase-31022)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.07479545659e-05 | fail | 3572 / 3984 | 179 |
| 2 | 1.83860327342e-06 | pass | 3587 / 3892 | 150 |
| 3 | 4.71479514247e-06 | pass | 3585 / 3933 | 166 |
| 4 | 2.1382930694e-06 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.07479545659e-05 (fail), W2 1.83860327342e-06 (pass), W3 4.71479514247e-06 (pass), W4 2.1382930694e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 2.1382930694e-06 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 31021

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31019](#phase-31019)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000659128509566 | pass | 3572 / 3984 | 179 |
| 2 | 0.000400826627582 | pass | 3587 / 3892 | 150 |
| 3 | 0.000144502178835 | pass | 3585 / 3933 | 166 |
| 4 | 0.000466533251972 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000659128509566 (pass), W2 0.000400826627582 (pass), W3 0.000144502178835 (pass), W4 0.000466533251972 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000466533251972 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31022

K, 50 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31020](#phase-31020)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000624145456943 | pass | 3572 / 3984 | 179 |
| 2 | 0.000745667440875 | pass | 3587 / 3892 | 150 |
| 3 | 0.000747620284276 | pass | 3585 / 3933 | 166 |
| 4 | 0.000880302848182 | pass | 3686 / 4013 | 163 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 50 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000624145456943 (pass), W2 0.000745667440875 (pass), W3 0.000747620284276 (pass), W4 0.000880302848182 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 50 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000880302848182 (pass), with 3686 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
