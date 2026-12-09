# First-snapshot water forecasts

## Phase 31473

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31474](#phase-31474) · [Follow 31475](#phase-31475)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.18541318708e-05 | pass | 3684 / 3984 | 134 |
| 2 | 6.13320974254e-05 | pass | 3681 / 3892 | 100 |
| 3 | -6.23412273608e-05 | fail | 3725 / 3933 | 102 |
| 4 | -7.46050396064e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 2.18541318708e-05 (pass), W2 6.13320974254e-05 (pass), W3 -6.23412273608e-05 (fail), W4 -7.46050396064e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.46050396064e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31474

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31473](#phase-31473) · [Follow 31476](#phase-31476)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0389303482587 | fail | 3684 / 3984 | 134 |
| 2 | -0.0162261904762 | fail | 3681 / 3892 | 100 |
| 3 | -0.0375 | fail | 3725 / 3933 | 102 |
| 4 | -0.0356907119283 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0389303482587 (fail), W2 -0.0162261904762 (fail), W3 -0.0375 (fail), W4 -0.0356907119283 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0356907119283 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31475

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 31473](#phase-31473) · [Follow 31477](#phase-31477)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.50926559634e-07 | fail | 3684 / 3984 | 134 |
| 2 | -6.34779768855e-07 | fail | 3681 / 3892 | 100 |
| 3 | 3.73728020231e-07 | pass | 3725 / 3933 | 102 |
| 4 | 6.35347270539e-07 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -7.50926559634e-07 (fail), W2 -6.34779768855e-07 (fail), W3 3.73728020231e-07 (pass), W4 6.35347270539e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 6.35347270539e-07 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 31476

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31474](#phase-31474)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.15694781411e-05 | pass | 3684 / 3984 | 134 |
| 2 | 3.51762407764e-05 | pass | 3681 / 3892 | 100 |
| 3 | -1.49237808603e-05 | fail | 3725 / 3933 | 102 |
| 4 | -5.6999915767e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 6.15694781411e-05 (pass), W2 3.51762407764e-05 (pass), W3 -1.49237808603e-05 (fail), W4 -5.6999915767e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.6999915767e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31477

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31475](#phase-31475)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000142636464728 | fail | 3684 / 3984 | 134 |
| 2 | -0.000342708303856 | fail | 3681 / 3892 | 100 |
| 3 | -0.00012184931323 | fail | 3725 / 3933 | 102 |
| 4 | -0.000109352408954 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000142636464728 (fail), W2 -0.000342708303856 (fail), W3 -0.00012184931323 (fail), W4 -0.000109352408954 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000109352408954 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31478

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31479](#phase-31479) · [Follow 31480](#phase-31480)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.68447298633e-05 | pass | 3684 / 3984 | 134 |
| 2 | 4.77779569204e-05 | pass | 3681 / 3892 | 100 |
| 3 | -5.69490301622e-05 | fail | 3725 / 3933 | 102 |
| 4 | -7.7647350831e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 1.68447298633e-05 (pass), W2 4.77779569204e-05 (pass), W3 -5.69490301622e-05 (fail), W4 -7.7647350831e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.7647350831e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31479

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31478](#phase-31478) · [Follow 31481](#phase-31481)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0445273631841 | fail | 3684 / 3984 | 134 |
| 2 | -0.0162261904762 | fail | 3681 / 3892 | 100 |
| 3 | -0.0350490196078 | fail | 3725 / 3933 | 102 |
| 4 | -0.0385195662423 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0445273631841 (fail), W2 -0.0162261904762 (fail), W3 -0.0350490196078 (fail), W4 -0.0385195662423 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0385195662423 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31480

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31478](#phase-31478) · [Follow 31482](#phase-31482)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.97535078783e-08 | pass | 3684 / 3984 | 134 |
| 2 | -1.97130745007e-07 | fail | 3681 / 3892 | 100 |
| 3 | 7.18213830524e-07 | pass | 3725 / 3933 | 102 |
| 4 | 1.04340121588e-06 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 9.97535078783e-08 (pass), W2 -1.97130745007e-07 (fail), W3 7.18213830524e-07 (pass), W4 1.04340121588e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.04340121588e-06 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 31481

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31479](#phase-31479)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.58084731154e-05 | pass | 3684 / 3984 | 134 |
| 2 | 2.11109950451e-05 | pass | 3681 / 3892 | 100 |
| 3 | -6.87298446964e-06 | fail | 3725 / 3933 | 102 |
| 4 | -6.39174580978e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 5.58084731154e-05 (pass), W2 2.11109950451e-05 (pass), W3 -6.87298446964e-06 (fail), W4 -6.39174580978e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -6.39174580978e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31482

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31480](#phase-31480)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000107375108014 | fail | 3684 / 3984 | 134 |
| 2 | -0.000334326747771 | fail | 3681 / 3892 | 100 |
| 3 | -0.000138279059333 | fail | 3725 / 3933 | 102 |
| 4 | -0.000127398795842 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000107375108014 (fail), W2 -0.000334326747771 (fail), W3 -0.000138279059333 (fail), W4 -0.000127398795842 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000127398795842 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31483

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31484](#phase-31484) · [Follow 31485](#phase-31485)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.91438407375e-05 | pass | 3684 / 3984 | 134 |
| 2 | 9.58353786215e-05 | pass | 3681 / 3892 | 100 |
| 3 | -9.00401479584e-05 | fail | 3725 / 3933 | 102 |
| 4 | -3.32167157412e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 6.91438407375e-05 (pass), W2 9.58353786215e-05 (pass), W3 -9.00401479584e-05 (fail), W4 -3.32167157412e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.32167157412e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31484

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: no. [Parent 31483](#phase-31483) · [Follow 31486](#phase-31486)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00970149253731 | fail | 3684 / 3984 | 134 |
| 2 | 0.00127380952381 | pass | 3681 / 3892 | 100 |
| 3 | -0.0383169934641 | fail | 3725 / 3933 | 102 |
| 4 | -0.0257897218293 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.00970149253731 (fail), W2 0.00127380952381 (pass), W3 -0.0383169934641 (fail), W4 -0.0257897218293 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0257897218293 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 31485

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 31483](#phase-31483) · [Follow 31487](#phase-31487)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.00581736435e-07 | fail | 3684 / 3984 | 134 |
| 2 | 1.26900680484e-07 | pass | 3681 / 3892 | 100 |
| 3 | 9.16152505252e-07 | pass | 3725 / 3933 | 102 |
| 4 | 9.23980176375e-07 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -6.00581736435e-07 (fail), W2 1.26900680484e-07 (pass), W3 9.16152505252e-07 (pass), W4 9.23980176375e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 9.23980176375e-07 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 13. UAD sphere (0.197530864198, 0.79012345679, -0.58024691358).

## Phase 31486

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31484](#phase-31484)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.20572912993e-05 | pass | 3684 / 3984 | 134 |
| 2 | 2.11500669695e-05 | pass | 3681 / 3892 | 100 |
| 3 | -8.43529366495e-05 | fail | 3725 / 3933 | 102 |
| 4 | -7.02298539043e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 4.20572912993e-05 (pass), W2 2.11500669695e-05 (pass), W3 -8.43529366495e-05 (fail), W4 -7.02298539043e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.02298539043e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31487

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 31485](#phase-31485)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.06403841855e-05 | fail | 3684 / 3984 | 134 |
| 2 | -0.00027763817304 | fail | 3681 / 3892 | 100 |
| 3 | -4.28471712761e-05 | fail | 3725 / 3933 | 102 |
| 4 | 2.34985355442e-05 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -9.06403841855e-05 (fail), W2 -0.00027763817304 (fail), W3 -4.28471712761e-05 (fail), W4 2.34985355442e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.34985355442e-05 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 31488

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31489](#phase-31489) · [Follow 31490](#phase-31490)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.01379883124e-05 | pass | 3684 / 3984 | 134 |
| 2 | 6.21581447767e-05 | pass | 3681 / 3892 | 100 |
| 3 | -6.47276368351e-05 | fail | 3725 / 3933 | 102 |
| 4 | -7.48730712483e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 2.01379883124e-05 (pass), W2 6.21581447767e-05 (pass), W3 -6.47276368351e-05 (fail), W4 -7.48730712483e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -7.48730712483e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31489

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31488](#phase-31488) · [Follow 31491](#phase-31491)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0389303482587 | fail | 3684 / 3984 | 134 |
| 2 | -0.0162261904762 | fail | 3681 / 3892 | 100 |
| 3 | -0.0375 | fail | 3725 / 3933 | 102 |
| 4 | -0.0356907119283 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0389303482587 (fail), W2 -0.0162261904762 (fail), W3 -0.0375 (fail), W4 -0.0356907119283 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0356907119283 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31490

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 31488](#phase-31488) · [Follow 31492](#phase-31492)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.49169439613e-07 | fail | 3684 / 3984 | 134 |
| 2 | -6.30250899213e-07 | fail | 3681 / 3892 | 100 |
| 3 | 3.95401521666e-07 | pass | 3725 / 3933 | 102 |
| 4 | 6.36738036701e-07 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -7.49169439613e-07 (fail), W2 -6.30250899213e-07 (fail), W3 3.95401521666e-07 (pass), W4 6.36738036701e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 6.36738036701e-07 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 31491

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 31489](#phase-31489)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 6.02532304825e-05 | pass | 3684 / 3984 | 134 |
| 2 | 3.74979202814e-05 | pass | 3681 / 3892 | 100 |
| 3 | -1.98147211127e-05 | fail | 3725 / 3933 | 102 |
| 4 | -5.52881935491e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 6.02532304825e-05 (pass), W2 3.74979202814e-05 (pass), W3 -1.98147211127e-05 (fail), W4 -5.52881935491e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.52881935491e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31492

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31490](#phase-31490)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000136699783 | fail | 3684 / 3984 | 134 |
| 2 | -3.62686255806e-05 | fail | 3681 / 3892 | 100 |
| 3 | -0.00022645530384 | fail | 3725 / 3933 | 102 |
| 4 | -0.000398979705452 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000136699783 (fail), W2 -3.62686255806e-05 (fail), W3 -0.00022645530384 (fail), W4 -0.000398979705452 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000398979705452 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31493

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31494](#phase-31494) · [Follow 31495](#phase-31495)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.95876438322e-05 | pass | 3684 / 3984 | 134 |
| 2 | 1.8367159397e-05 | pass | 3681 / 3892 | 100 |
| 3 | -7.75015879303e-05 | fail | 3725 / 3933 | 102 |
| 4 | -1.22746135029e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 2.95876438322e-05 (pass), W2 1.8367159397e-05 (pass), W3 -7.75015879303e-05 (fail), W4 -1.22746135029e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.22746135029e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 31494

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 31493](#phase-31493) · [Follow 31496](#phase-31496)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0476368159204 | fail | 3684 / 3984 | 134 |
| 2 | -0.0312261904762 | fail | 3681 / 3892 | 100 |
| 3 | -0.0227941176471 | fail | 3725 / 3933 | 102 |
| 4 | -0.0257897218293 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0476368159204 (fail), W2 -0.0312261904762 (fail), W3 -0.0227941176471 (fail), W4 -0.0257897218293 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0257897218293 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31495

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 31493](#phase-31493) · [Follow 31497](#phase-31497)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.29427007558e-06 | fail | 3684 / 3984 | 134 |
| 2 | -8.56121456124e-07 | fail | 3681 / 3892 | 100 |
| 3 | 6.07264125058e-07 | pass | 3725 / 3933 | 102 |
| 4 | 8.86587463916e-07 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.29427007558e-06 (fail), W2 -8.56121456124e-07 (fail), W3 6.07264125058e-07 (pass), W4 8.86587463916e-07 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 8.86587463916e-07 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 31496

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 31494](#phase-31494)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.56400889357e-06 | fail | 3684 / 3984 | 134 |
| 2 | -5.08062081793e-05 | fail | 3681 / 3892 | 100 |
| 3 | -3.5948535172e-05 | fail | 3725 / 3933 | 102 |
| 4 | 4.9821891969e-05 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -6.56400889357e-06 (fail), W2 -5.08062081793e-05 (fail), W3 -3.5948535172e-05 (fail), W4 4.9821891969e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 4.9821891969e-05 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 1. UAD sphere (0, 0.246153846154, -0.969230769231).

## Phase 31497

K, 100 ps, shell, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31495](#phase-31495)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.93841135164e-05 | fail | 3684 / 3984 | 134 |
| 2 | -0.00021526737185 | fail | 3681 / 3892 | 100 |
| 3 | -0.000193820482196 | fail | 3725 / 3933 | 102 |
| 4 | -0.000381097669452 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -4.93841135164e-05 (fail), W2 -0.00021526737185 (fail), W3 -0.000193820482196 (fail), W4 -0.000381097669452 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000381097669452 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31498

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31499](#phase-31499) · [Follow 31500](#phase-31500)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000631626250072 | pass | 3684 / 3984 | 134 |
| 2 | 0.000385309683592 | pass | 3681 / 3892 | 100 |
| 3 | 0.000165095753899 | pass | 3725 / 3933 | 102 |
| 4 | 0.0006225206428 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000631626250072 (pass), W2 0.000385309683592 (pass), W3 0.000165095753899 (pass), W4 0.0006225206428 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0006225206428 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31499

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31498](#phase-31498) · [Follow 31501](#phase-31501)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0447139303483 | pass | 3684 / 3984 | 134 |
| 2 | 0.00988095238095 | pass | 3681 / 3892 | 100 |
| 3 | 0.0311274509804 | pass | 3725 / 3933 | 102 |
| 4 | 0.0415959453088 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0447139303483 (pass), W2 0.00988095238095 (pass), W3 0.0311274509804 (pass), W4 0.0415959453088 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0415959453088 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31500

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 31498](#phase-31498) · [Follow 31502](#phase-31502)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.50749758748e-05 | fail | 3684 / 3984 | 134 |
| 2 | -1.58562832743e-06 | fail | 3681 / 3892 | 100 |
| 3 | 6.52451339393e-06 | pass | 3725 / 3933 | 102 |
| 4 | -4.30153056044e-06 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.50749758748e-05 (fail), W2 -1.58562832743e-06 (fail), W3 6.52451339393e-06 (pass), W4 -4.30153056044e-06 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.30153056044e-06 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 31501

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31499](#phase-31499)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000547625142482 | pass | 3684 / 3984 | 134 |
| 2 | 0.000209427800686 | pass | 3681 / 3892 | 100 |
| 3 | 8.80748227235e-05 | pass | 3725 / 3933 | 102 |
| 4 | 0.000621764653918 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000547625142482 (pass), W2 0.000209427800686 (pass), W3 8.80748227235e-05 (pass), W4 0.000621764653918 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000621764653918 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31502

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31500](#phase-31500)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00084863830199 | pass | 3684 / 3984 | 134 |
| 2 | 0.000698146085086 | pass | 3681 / 3892 | 100 |
| 3 | 0.000575281548613 | pass | 3725 / 3933 | 102 |
| 4 | 0.00103182025547 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00084863830199 (pass), W2 0.000698146085086 (pass), W3 0.000575281548613 (pass), W4 0.00103182025547 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00103182025547 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31503

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31504](#phase-31504) · [Follow 31505](#phase-31505)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000694836552209 | pass | 3684 / 3984 | 134 |
| 2 | 0.000399986398467 | pass | 3681 / 3892 | 100 |
| 3 | 0.000174917969581 | pass | 3725 / 3933 | 102 |
| 4 | 0.000645501703968 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000694836552209 (pass), W2 0.000399986398467 (pass), W3 0.000174917969581 (pass), W4 0.000645501703968 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000645501703968 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31504

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31503](#phase-31503) · [Follow 31506](#phase-31506)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0447139303483 | pass | 3684 / 3984 | 134 |
| 2 | 0.0174523809524 | pass | 3681 / 3892 | 100 |
| 3 | 0.0458333333333 | pass | 3725 / 3933 | 102 |
| 4 | 0.0536185761433 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0447139303483 (pass), W2 0.0174523809524 (pass), W3 0.0458333333333 (pass), W4 0.0536185761433 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0536185761433 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31505

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 31503](#phase-31503) · [Follow 31507](#phase-31507)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.66063760454e-05 | fail | 3684 / 3984 | 134 |
| 2 | -1.78858218785e-06 | fail | 3681 / 3892 | 100 |
| 3 | 6.12716178219e-06 | pass | 3725 / 3933 | 102 |
| 4 | -4.60186790731e-06 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.66063760454e-05 (fail), W2 -1.78858218785e-06 (fail), W3 6.12716178219e-06 (pass), W4 -4.60186790731e-06 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.60186790731e-06 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 31506

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31504](#phase-31504)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000604565429761 | pass | 3684 / 3984 | 134 |
| 2 | 0.000219256846833 | pass | 3681 / 3892 | 100 |
| 3 | 8.50113468824e-05 | pass | 3725 / 3933 | 102 |
| 4 | 0.000635144817725 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000604565429761 (pass), W2 0.000219256846833 (pass), W3 8.50113468824e-05 (pass), W4 0.000635144817725 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000635144817725 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31507

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31505](#phase-31505)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000937370022308 | pass | 3684 / 3984 | 134 |
| 2 | 0.000698644936513 | pass | 3681 / 3892 | 100 |
| 3 | 0.00051367580932 | pass | 3725 / 3933 | 102 |
| 4 | 0.000996678508666 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000937370022308 (pass), W2 0.000698644936513 (pass), W3 0.00051367580932 (pass), W4 0.000996678508666 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000996678508666 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31508

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31509](#phase-31509) · [Follow 31510](#phase-31510)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000528980123176 | pass | 3684 / 3984 | 134 |
| 2 | 0.000368829903785 | pass | 3681 / 3892 | 100 |
| 3 | 0.000162481227774 | pass | 3725 / 3933 | 102 |
| 4 | 0.000691504981944 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000528980123176 (pass), W2 0.000368829903785 (pass), W3 0.000162481227774 (pass), W4 0.000691504981944 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000691504981944 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31509

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31508](#phase-31508) · [Follow 31511](#phase-31511)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0185945273632 | pass | 3684 / 3984 | 134 |
| 2 | 0.019880952381 | pass | 3681 / 3892 | 100 |
| 3 | 0.040931372549 | pass | 3725 / 3933 | 102 |
| 4 | 0.0217939651108 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0185945273632 (pass), W2 0.019880952381 (pass), W3 0.040931372549 (pass), W4 0.0217939651108 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0217939651108 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31510

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 31508](#phase-31508) · [Follow 31512](#phase-31512)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.34622997792e-06 | fail | 3684 / 3984 | 134 |
| 2 | -6.85176708261e-06 | fail | 3681 / 3892 | 100 |
| 3 | 5.08574567794e-06 | pass | 3725 / 3933 | 102 |
| 4 | -1.21732190843e-05 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -9.34622997792e-06 (fail), W2 -6.85176708261e-06 (fail), W3 5.08574567794e-06 (pass), W4 -1.21732190843e-05 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -1.21732190843e-05 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 31511

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31509](#phase-31509)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000552692630999 | pass | 3684 / 3984 | 134 |
| 2 | 0.000330043574816 | pass | 3681 / 3892 | 100 |
| 3 | 7.99663986965e-05 | pass | 3725 / 3933 | 102 |
| 4 | 0.000701906858068 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000552692630999 (pass), W2 0.000330043574816 (pass), W3 7.99663986965e-05 (pass), W4 0.000701906858068 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000701906858068 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31512

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31510](#phase-31510)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000861770914013 | pass | 3684 / 3984 | 134 |
| 2 | 0.000518380511215 | pass | 3681 / 3892 | 100 |
| 3 | 0.000641922606513 | pass | 3725 / 3933 | 102 |
| 4 | 0.00116131321644 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000861770914013 (pass), W2 0.000518380511215 (pass), W3 0.000641922606513 (pass), W4 0.00116131321644 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00116131321644 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31513

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31514](#phase-31514) · [Follow 31515](#phase-31515)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000629084340886 | pass | 3684 / 3984 | 134 |
| 2 | 0.000370517666582 | pass | 3681 / 3892 | 100 |
| 3 | 0.000165897383646 | pass | 3725 / 3933 | 102 |
| 4 | 0.000626825496927 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000629084340886 (pass), W2 0.000370517666582 (pass), W3 0.000165897383646 (pass), W4 0.000626825496927 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000626825496927 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31514

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31513](#phase-31513) · [Follow 31516](#phase-31516)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0447139303483 | pass | 3684 / 3984 | 134 |
| 2 | 0.00988095238095 | pass | 3681 / 3892 | 100 |
| 3 | 0.0311274509804 | pass | 3725 / 3933 | 102 |
| 4 | 0.0415959453088 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0447139303483 (pass), W2 0.00988095238095 (pass), W3 0.0311274509804 (pass), W4 0.0415959453088 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0415959453088 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31515

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 31513](#phase-31513) · [Follow 31517](#phase-31517)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -1.49911221615e-05 | fail | 3684 / 3984 | 134 |
| 2 | -5.39457063782e-07 | fail | 3681 / 3892 | 100 |
| 3 | 6.46794919307e-06 | pass | 3725 / 3933 | 102 |
| 4 | -4.35014841648e-06 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -1.49911221615e-05 (fail), W2 -5.39457063782e-07 (fail), W3 6.46794919307e-06 (pass), W4 -4.35014841648e-06 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -4.35014841648e-06 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 31516

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 31514](#phase-31514)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000546400836116 | pass | 3684 / 3984 | 134 |
| 2 | 0.000206863910678 | pass | 3681 / 3892 | 100 |
| 3 | 8.91361809073e-05 | pass | 3725 / 3933 | 102 |
| 4 | 0.000628449268979 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000546400836116 (pass), W2 0.000206863910678 (pass), W3 8.91361809073e-05 (pass), W4 0.000628449268979 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000628449268979 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31517

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 31515](#phase-31515)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000616169879646 | fail | 3684 / 3984 | 134 |
| 2 | -0.00091700698927 | fail | 3681 / 3892 | 100 |
| 3 | -0.00125257705327 | fail | 3725 / 3933 | 102 |
| 4 | -0.000571363605998 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000616169879646 (fail), W2 -0.00091700698927 (fail), W3 -0.00125257705327 (fail), W4 -0.000571363605998 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000571363605998 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 31518

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 31519](#phase-31519) · [Follow 31520](#phase-31520)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000737277968382 | pass | 3684 / 3984 | 134 |
| 2 | 0.000336775777847 | pass | 3681 / 3892 | 100 |
| 3 | 7.65768184825e-05 | pass | 3725 / 3933 | 102 |
| 4 | 0.000586810958296 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000737277968382 (pass), W2 0.000336775777847 (pass), W3 7.65768184825e-05 (pass), W4 0.000586810958296 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000586810958296 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31519

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 31518](#phase-31518) · [Follow 31521](#phase-31521)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0447139303483 | pass | 3684 / 3984 | 134 |
| 2 | 0.00988095238095 | pass | 3681 / 3892 | 100 |
| 3 | 0.0311274509804 | pass | 3725 / 3933 | 102 |
| 4 | 0.0415959453088 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0447139303483 (pass), W2 0.00988095238095 (pass), W3 0.0311274509804 (pass), W4 0.0415959453088 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0415959453088 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 31520

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

1 of four windows passed. Four-window answer: no. [Parent 31518](#phase-31518) · [Follow 31522](#phase-31522)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -2.52487176406e-05 | fail | 3684 / 3984 | 134 |
| 2 | -8.04413754168e-06 | fail | 3681 / 3892 | 100 |
| 3 | 8.16437648271e-06 | pass | 3725 / 3933 | 102 |
| 4 | -2.72974656695e-06 | fail | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -2.52487176406e-05 (fail), W2 -8.04413754168e-06 (fail), W3 8.16437648271e-06 (pass), W4 -2.72974656695e-06 (fail). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -2.72974656695e-06 (fail), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 31521

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 31519](#phase-31519)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000576549157527 | pass | 3684 / 3984 | 134 |
| 2 | 0.000163911092132 | pass | 3681 / 3892 | 100 |
| 3 | -5.62409216242e-05 | fail | 3725 / 3933 | 102 |
| 4 | 0.000576317309549 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000576549157527 (pass), W2 0.000163911092132 (pass), W3 -5.62409216242e-05 (fail), W4 0.000576317309549 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000576317309549 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 31522

K, 100 ps, shell, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 31520](#phase-31520)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000581792792519 | pass | 3684 / 3984 | 134 |
| 2 | 0.000665607607085 | pass | 3681 / 3892 | 100 |
| 3 | 0.000619821645074 | pass | 3725 / 3933 | 102 |
| 4 | 0.000858481934078 | pass | 3796 / 4013 | 101 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual K ions in the NavMs trajectory. |
| What | What observation defines the event? At 100 ps, an original water is absent and at least one newcomer is present in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000581792792519 (pass), W2 0.000665607607085 (pass), W3 0.000619821645074 (pass), W4 0.000858481934078 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 100 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000858481934078 (pass), with 3796 events among 4013 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
