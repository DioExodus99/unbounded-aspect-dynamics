# First-snapshot water forecasts

## Phase 30223

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30224](#phase-30224) · [Follow 30225](#phase-30225)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.73826546657e-05 | pass | 806 / 916 | 10 |
| 2 | 0.000153550067346 | pass | 781 / 878 | 6 |
| 3 | 0.000793322510356 | pass | 774 / 903 | 2 |
| 4 | 0.000278677122202 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 9.73826546657e-05 (pass), W2 0.000153550067346 (pass), W3 0.000793322510356 (pass), W4 0.000278677122202 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000278677122202 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30224

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30223](#phase-30223) · [Follow 30226](#phase-30226)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 0.25 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30225

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30223](#phase-30223) · [Follow 30227](#phase-30227)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.69170005875e-06 | pass | 806 / 916 | 10 |
| 2 | 1.27984076272e-05 | pass | 781 / 878 | 6 |
| 3 | -2.05389371086e-05 | fail | 774 / 903 | 2 |
| 4 | 8.15155741123e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.69170005875e-06 (pass), W2 1.27984076272e-05 (pass), W3 -2.05389371086e-05 (fail), W4 8.15155741123e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 8.15155741123e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30226

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30224](#phase-30224)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.89322533973e-05 | pass | 806 / 916 | 10 |
| 2 | 2.0149258705e-05 | pass | 781 / 878 | 6 |
| 3 | 0.000706206252344 | pass | 774 / 903 | 2 |
| 4 | 0.000326045001759 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 3.89322533973e-05 (pass), W2 2.0149258705e-05 (pass), W3 0.000706206252344 (pass), W4 0.000326045001759 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000326045001759 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30227

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 30225](#phase-30225)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.19510039417e-05 | fail | 806 / 916 | 10 |
| 2 | -8.04492084412e-05 | fail | 781 / 878 | 6 |
| 3 | 0.000448080043513 | pass | 774 / 903 | 2 |
| 4 | -3.53277525578e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -6.19510039417e-05 (fail), W2 -8.04492084412e-05 (fail), W3 0.000448080043513 (pass), W4 -3.53277525578e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.53277525578e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30228

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30229](#phase-30229) · [Follow 30230](#phase-30230)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.54105965904e-05 | pass | 806 / 916 | 10 |
| 2 | 0.000158009122125 | pass | 781 / 878 | 6 |
| 3 | 0.000683824283099 | pass | 774 / 903 | 2 |
| 4 | 0.000186967926833 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 2.54105965904e-05 (pass), W2 0.000158009122125 (pass), W3 0.000683824283099 (pass), W4 0.000186967926833 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000186967926833 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30229

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30228](#phase-30228) · [Follow 30231](#phase-30231)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | -0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 -0.25 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30230

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30228](#phase-30228) · [Follow 30232](#phase-30232)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.12942931143e-06 | pass | 806 / 916 | 10 |
| 2 | 2.3025753846e-06 | pass | 781 / 878 | 6 |
| 3 | -2.47740297596e-05 | fail | 774 / 903 | 2 |
| 4 | 9.87911176893e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 9.12942931143e-06 (pass), W2 2.3025753846e-06 (pass), W3 -2.47740297596e-05 (fail), W4 9.87911176893e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 9.87911176893e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30231

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 30229](#phase-30229)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000184570296318 | fail | 806 / 916 | 10 |
| 2 | -0.0001132125235 | fail | 781 / 878 | 6 |
| 3 | 0.000534725003596 | pass | 774 / 903 | 2 |
| 4 | 0.000137478151139 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000184570296318 (fail), W2 -0.0001132125235 (fail), W3 0.000534725003596 (pass), W4 0.000137478151139 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000137478151139 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 4. UAD sphere (0, 0.8, -0.6).

## Phase 30232

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 30230](#phase-30230)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000129231758082 | fail | 806 / 916 | 10 |
| 2 | -0.000105220309946 | fail | 781 / 878 | 6 |
| 3 | 0.000427067531695 | pass | 774 / 903 | 2 |
| 4 | -0.000108857600279 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000129231758082 (fail), W2 -0.000105220309946 (fail), W3 0.000427067531695 (pass), W4 -0.000108857600279 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000108857600279 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30233

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30234](#phase-30234) · [Follow 30235](#phase-30235)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000304310123617 | pass | 806 / 916 | 10 |
| 2 | 0.000245248188205 | pass | 781 / 878 | 6 |
| 3 | 0.000384104020731 | pass | 774 / 903 | 2 |
| 4 | 5.13290641131e-05 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000304310123617 (pass), W2 0.000245248188205 (pass), W3 0.000384104020731 (pass), W4 5.13290641131e-05 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 5.13290641131e-05 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30234

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

1 of four windows passed. Four-window answer: undetermined. [Parent 30233](#phase-30233) · [Follow 30236](#phase-30236)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.1 | pass | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | -0.166666666667 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.1 (pass), W2 0 (insufficient), W3 0.25 (insufficient), W4 -0.166666666667 (insufficient). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.166666666667 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Undetermined. A pass requires a positive improvement and adequate support in every window. |

Decision code 53. UAD sphere (0.522875816993, 0.83660130719, 0.16339869281).

## Phase 30235

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30233](#phase-30233) · [Follow 30237](#phase-30237)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.03892209065e-06 | pass | 806 / 916 | 10 |
| 2 | 1.35396199817e-05 | pass | 781 / 878 | 6 |
| 3 | -1.68401530857e-05 | fail | 774 / 903 | 2 |
| 4 | 9.34439550172e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.03892209065e-06 (pass), W2 1.35396199817e-05 (pass), W3 -1.68401530857e-05 (fail), W4 9.34439550172e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 9.34439550172e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30236

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

3 of four windows passed. Four-window answer: no. [Parent 30234](#phase-30234)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000285190044715 | pass | 806 / 916 | 10 |
| 2 | -3.2750533598e-05 | fail | 781 / 878 | 6 |
| 3 | 0.00077839194461 | pass | 774 / 903 | 2 |
| 4 | 0.000519559714882 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000285190044715 (pass), W2 -3.2750533598e-05 (fail), W3 0.00077839194461 (pass), W4 0.000519559714882 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000519559714882 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 30237

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 30235](#phase-30235)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -4.2446851309e-05 | fail | 806 / 916 | 10 |
| 2 | -4.17891869786e-05 | fail | 781 / 878 | 6 |
| 3 | 8.79310186795e-05 | pass | 774 / 903 | 2 |
| 4 | -0.000177045249567 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -4.2446851309e-05 (fail), W2 -4.17891869786e-05 (fail), W3 8.79310186795e-05 (pass), W4 -0.000177045249567 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000177045249567 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30238

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

3 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30239](#phase-30239) · [Follow 30240](#phase-30240)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.48641324105e-05 | pass | 806 / 916 | 10 |
| 2 | 7.81603916558e-05 | pass | 781 / 878 | 6 |
| 3 | 0.000533085983494 | pass | 774 / 903 | 2 |
| 4 | -8.45805589501e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 2.48641324105e-05 (pass), W2 7.81603916558e-05 (pass), W3 0.000533085983494 (pass), W4 -8.45805589501e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -8.45805589501e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 39. UAD sphere (0.719101123596, 0.539325842697, -0.438202247191).

## Phase 30239

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30238](#phase-30238) · [Follow 30241](#phase-30241)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | -0.25 | insufficient | 774 / 903 | 2 |
| 4 | -0.166666666667 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 -0.25 (insufficient), W4 -0.166666666667 (insufficient). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.166666666667 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30240

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30238](#phase-30238) · [Follow 30242](#phase-30242)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.47906480333e-06 | pass | 806 / 916 | 10 |
| 2 | 9.47972621933e-06 | pass | 781 / 878 | 6 |
| 3 | -1.45500045781e-06 | fail | 774 / 903 | 2 |
| 4 | 4.86228522292e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 4.47906480333e-06 (pass), W2 9.47972621933e-06 (pass), W3 -1.45500045781e-06 (fail), W4 4.86228522292e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.86228522292e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30241

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

2 of four windows passed. Four-window answer: no. [Parent 30239](#phase-30239)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000133017863879 | fail | 806 / 916 | 10 |
| 2 | 5.80469425273e-05 | pass | 781 / 878 | 6 |
| 3 | 0.000673803550964 | pass | 774 / 903 | 2 |
| 4 | -5.1019975413e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000133017863879 (fail), W2 5.80469425273e-05 (pass), W3 0.000673803550964 (pass), W4 -5.1019975413e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -5.1019975413e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 12. UAD sphere (0.216216216216, 0.648648648649, -0.72972972973).

## Phase 30242

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30240](#phase-30240)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000424210688586 | pass | 806 / 916 | 10 |
| 2 | 0.000584081111308 | pass | 781 / 878 | 6 |
| 3 | 0.00102918494791 | pass | 774 / 903 | 2 |
| 4 | 0.000381884321516 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000424210688586 (pass), W2 0.000584081111308 (pass), W3 0.00102918494791 (pass), W4 0.000381884321516 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000381884321516 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30243

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30244](#phase-30244) · [Follow 30245](#phase-30245)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 9.73826546657e-05 | pass | 806 / 916 | 10 |
| 2 | 0.000153550067346 | pass | 781 / 878 | 6 |
| 3 | 0.000793322510356 | pass | 774 / 903 | 2 |
| 4 | 0.000278677122202 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 9.73826546657e-05 (pass), W2 0.000153550067346 (pass), W3 0.000793322510356 (pass), W4 0.000278677122202 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000278677122202 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30244

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30243](#phase-30243) · [Follow 30246](#phase-30246)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 0.25 (insufficient), W4 0 (insufficient). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30245

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30243](#phase-30243) · [Follow 30247](#phase-30247)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.69170005875e-06 | pass | 806 / 916 | 10 |
| 2 | 1.27984076272e-05 | pass | 781 / 878 | 6 |
| 3 | -2.05389371086e-05 | fail | 774 / 903 | 2 |
| 4 | 8.15155741123e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.69170005875e-06 (pass), W2 1.27984076272e-05 (pass), W3 -2.05389371086e-05 (fail), W4 8.15155741123e-06 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 8.15155741123e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30246

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30244](#phase-30244)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.89322533973e-05 | pass | 806 / 916 | 10 |
| 2 | 2.0149258705e-05 | pass | 781 / 878 | 6 |
| 3 | 0.000706206252344 | pass | 774 / 903 | 2 |
| 4 | 0.000326045001759 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 3.89322533973e-05 (pass), W2 2.0149258705e-05 (pass), W3 0.000706206252344 (pass), W4 0.000326045001759 (pass). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000326045001759 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30247

Na, 200 ps, cone, original water absent with a new water present, clue outward water bisector with radial cosine at least 0.60, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 30245](#phase-30245)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.19510039417e-05 | fail | 806 / 916 | 10 |
| 2 | -8.04492084412e-05 | fail | 781 / 878 | 6 |
| 3 | 0.000448080043513 | pass | 774 / 903 | 2 |
| 4 | -3.53277525578e-05 | fail | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -6.19510039417e-05 (fail), W2 -8.04492084412e-05 (fail), W3 0.000448080043513 (pass), W4 -3.53277525578e-05 (fail). |
| When | When were the cues and outcomes read? Read outward water bisector with radial cosine at least 0.60 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -3.53277525578e-05 (fail), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 3. UAD sphere (0, 0.657534246575, -0.753424657534).

## Phase 30248

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30249](#phase-30249) · [Follow 30250](#phase-30250)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00108900681247 | pass | 806 / 916 | 10 |
| 2 | 0.000901613389834 | pass | 781 / 878 | 6 |
| 3 | 0.000788577989171 | pass | 774 / 903 | 2 |
| 4 | 0.0017641316755 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00108900681247 (pass), W2 0.000901613389834 (pass), W3 0.000788577989171 (pass), W4 0.0017641316755 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0017641316755 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30249

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30248](#phase-30248) · [Follow 30251](#phase-30251)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0.25 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 0.25 (insufficient), W4 0.25 (insufficient). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.25 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30250

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30248](#phase-30248) · [Follow 30252](#phase-30252)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.3830166979e-05 | pass | 806 / 916 | 10 |
| 2 | 2.42970788061e-05 | pass | 781 / 878 | 6 |
| 3 | -9.9757744018e-06 | fail | 774 / 903 | 2 |
| 4 | 5.32694580552e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.3830166979e-05 (pass), W2 2.42970788061e-05 (pass), W3 -9.9757744018e-06 (fail), W4 5.32694580552e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 5.32694580552e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30251

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30249](#phase-30249)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0010027008259 | pass | 806 / 916 | 10 |
| 2 | 0.000918655346752 | pass | 781 / 878 | 6 |
| 3 | 0.000824342185734 | pass | 774 / 903 | 2 |
| 4 | 0.00193837238458 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.0010027008259 (pass), W2 0.000918655346752 (pass), W3 0.000824342185734 (pass), W4 0.00193837238458 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00193837238458 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30252

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30250](#phase-30250)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000552103533546 | pass | 806 / 916 | 10 |
| 2 | 0.000495142447346 | pass | 781 / 878 | 6 |
| 3 | 0.000470974035143 | pass | 774 / 903 | 2 |
| 4 | 0.000919527187548 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000552103533546 (pass), W2 0.000495142447346 (pass), W3 0.000470974035143 (pass), W4 0.000919527187548 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000919527187548 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30253

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30254](#phase-30254) · [Follow 30255](#phase-30255)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00130335624362 | pass | 806 / 916 | 10 |
| 2 | 0.00107697614072 | pass | 781 / 878 | 6 |
| 3 | 0.000922964424638 | pass | 774 / 903 | 2 |
| 4 | 0.00210553365619 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00130335624362 (pass), W2 0.00107697614072 (pass), W3 0.000922964424638 (pass), W4 0.00210553365619 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00210553365619 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30254

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30253](#phase-30253) · [Follow 30256](#phase-30256)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0.25 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 0.25 (insufficient), W4 0.25 (insufficient). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.25 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30255

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30253](#phase-30253) · [Follow 30257](#phase-30257)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.52558398293e-05 | pass | 806 / 916 | 10 |
| 2 | 3.1517822342e-05 | pass | 781 / 878 | 6 |
| 3 | -8.60830598316e-06 | fail | 774 / 903 | 2 |
| 4 | 5.23633203449e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.52558398293e-05 (pass), W2 3.1517822342e-05 (pass), W3 -8.60830598316e-06 (fail), W4 5.23633203449e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 5.23633203449e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30256

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30254](#phase-30254)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00113697584748 | pass | 806 / 916 | 10 |
| 2 | 0.00113051598189 | pass | 781 / 878 | 6 |
| 3 | 0.000957555295259 | pass | 774 / 903 | 2 |
| 4 | 0.00224657625158 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00113697584748 (pass), W2 0.00113051598189 (pass), W3 0.000957555295259 (pass), W4 0.00224657625158 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00224657625158 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30257

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30255](#phase-30255)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000634779892238 | pass | 806 / 916 | 10 |
| 2 | 0.000551516769702 | pass | 781 / 878 | 6 |
| 3 | 0.000548647864033 | pass | 774 / 903 | 2 |
| 4 | 0.000922640555616 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000634779892238 (pass), W2 0.000551516769702 (pass), W3 0.000548647864033 (pass), W4 0.000922640555616 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000922640555616 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30258

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30259](#phase-30259) · [Follow 30260](#phase-30260)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000920817838741 | pass | 806 / 916 | 10 |
| 2 | 0.000967422844786 | pass | 781 / 878 | 6 |
| 3 | 0.000647971203583 | pass | 774 / 903 | 2 |
| 4 | 0.00152227180019 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.000920817838741 (pass), W2 0.000967422844786 (pass), W3 0.000647971203583 (pass), W4 0.00152227180019 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00152227180019 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30259

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30258](#phase-30258) · [Follow 30261](#phase-30261)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0.25 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 0.25 (insufficient), W4 0.25 (insufficient). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.25 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30260

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

2 of four windows passed. Four-window answer: no. [Parent 30258](#phase-30258) · [Follow 30262](#phase-30262)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -5.97438556915e-06 | fail | 806 / 916 | 10 |
| 2 | 2.84542985479e-05 | pass | 781 / 878 | 6 |
| 3 | -1.17961633368e-05 | fail | 774 / 903 | 2 |
| 4 | 2.35557840783e-05 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 -5.97438556915e-06 (fail), W2 2.84542985479e-05 (pass), W3 -1.17961633368e-05 (fail), W4 2.35557840783e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 2.35557840783e-05 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 10. UAD sphere (0.242424242424, 0.242424242424, -0.939393939394).

## Phase 30261

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30259](#phase-30259)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000887358245553 | pass | 806 / 916 | 10 |
| 2 | 0.000864590761622 | pass | 781 / 878 | 6 |
| 3 | 0.000614411303205 | pass | 774 / 903 | 2 |
| 4 | 0.00173906301872 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000887358245553 (pass), W2 0.000864590761622 (pass), W3 0.000614411303205 (pass), W4 0.00173906301872 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00173906301872 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30262

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30260](#phase-30260)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000465879034727 | pass | 806 / 916 | 10 |
| 2 | 0.000610042221183 | pass | 781 / 878 | 6 |
| 3 | 0.000546336661232 | pass | 774 / 903 | 2 |
| 4 | 0.000671249910189 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000465879034727 (pass), W2 0.000610042221183 (pass), W3 0.000546336661232 (pass), W4 0.000671249910189 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000671249910189 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30263

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30264](#phase-30264) · [Follow 30265](#phase-30265)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00113478731954 | pass | 806 / 916 | 10 |
| 2 | 0.000905937094593 | pass | 781 / 878 | 6 |
| 3 | 0.000930734472478 | pass | 774 / 903 | 2 |
| 4 | 0.0017525566399 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00113478731954 (pass), W2 0.000905937094593 (pass), W3 0.000930734472478 (pass), W4 0.0017525566399 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0017525566399 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30264

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30263](#phase-30263) · [Follow 30266](#phase-30266)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0.25 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 0.25 (insufficient), W4 0.25 (insufficient). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.25 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30265

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30263](#phase-30263) · [Follow 30267](#phase-30267)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 8.21835314901e-06 | pass | 806 / 916 | 10 |
| 2 | 2.06701546143e-05 | pass | 781 / 878 | 6 |
| 3 | -2.22857194786e-05 | fail | 774 / 903 | 2 |
| 4 | 7.78923844228e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 8.21835314901e-06 (pass), W2 2.06701546143e-05 (pass), W3 -2.22857194786e-05 (fail), W4 7.78923844228e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 7.78923844228e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30266

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30264](#phase-30264)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000943984982349 | pass | 806 / 916 | 10 |
| 2 | 0.000969645291864 | pass | 781 / 878 | 6 |
| 3 | 0.00102208661969 | pass | 774 / 903 | 2 |
| 4 | 0.00194136156267 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.000943984982349 (pass), W2 0.000969645291864 (pass), W3 0.00102208661969 (pass), W4 0.00194136156267 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00194136156267 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30267

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

3 of four windows passed. Four-window answer: no. [Parent 30265](#phase-30265)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000226010487239 | pass | 806 / 916 | 10 |
| 2 | -7.86991213265e-05 | fail | 781 / 878 | 6 |
| 3 | 9.79466791483e-05 | pass | 774 / 903 | 2 |
| 4 | 0.00072687496328 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000226010487239 (pass), W2 -7.86991213265e-05 (fail), W3 9.79466791483e-05 (pass), W4 0.00072687496328 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00072687496328 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 31. UAD sphere (0.539325842697, 0.719101123596, -0.438202247191).

## Phase 30268

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30269](#phase-30269) · [Follow 30270](#phase-30270)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00108900681247 | pass | 806 / 916 | 10 |
| 2 | 0.000901613389834 | pass | 781 / 878 | 6 |
| 3 | 0.000788577989171 | pass | 774 / 903 | 2 |
| 4 | 0.0017641316755 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00108900681247 (pass), W2 0.000901613389834 (pass), W3 0.000788577989171 (pass), W4 0.0017641316755 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0017641316755 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30269

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30268](#phase-30268) · [Follow 30271](#phase-30271)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0 | fail | 806 / 916 | 10 |
| 2 | 0 | insufficient | 781 / 878 | 6 |
| 3 | 0.25 | insufficient | 774 / 903 | 2 |
| 4 | 0.25 | insufficient | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0 (fail), W2 0 (insufficient), W3 0.25 (insufficient), W4 0.25 (insufficient). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.25 (insufficient), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 26. UAD sphere (0.242424242424, 0.969696969697, 0.030303030303).

## Phase 30270

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30268](#phase-30268) · [Follow 30272](#phase-30272)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.3830166979e-05 | pass | 806 / 916 | 10 |
| 2 | 2.42970788061e-05 | pass | 781 / 878 | 6 |
| 3 | -9.9757744018e-06 | fail | 774 / 903 | 2 |
| 4 | 5.32694580552e-06 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.3830166979e-05 (pass), W2 2.42970788061e-05 (pass), W3 -9.9757744018e-06 (fail), W4 5.32694580552e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 5.32694580552e-06 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30271

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30269](#phase-30269)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0010027008259 | pass | 806 / 916 | 10 |
| 2 | 0.000918655346752 | pass | 781 / 878 | 6 |
| 3 | 0.000824342185734 | pass | 774 / 903 | 2 |
| 4 | 0.00193837238458 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.0010027008259 (pass), W2 0.000918655346752 (pass), W3 0.000824342185734 (pass), W4 0.00193837238458 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00193837238458 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30272

Na, 200 ps, cone, original water absent with a new water present, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30270](#phase-30270)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000552103533546 | pass | 806 / 916 | 10 |
| 2 | 0.000495142447346 | pass | 781 / 878 | 6 |
| 3 | 0.000470974035143 | pass | 774 / 903 | 2 |
| 4 | 0.000919527187548 | pass | 780 / 884 | 6 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent and at least one newcomer is present in the cone. |
| Where | Where was the starting region? A 0.32 nm shell within 60 degrees of the frozen initial chloride direction. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000552103533546 (pass), W2 0.000495142447346 (pass), W3 0.000470974035143 (pass), W4 0.000919527187548 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000919527187548 (pass), with 780 events among 884 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
