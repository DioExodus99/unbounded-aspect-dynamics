# First-snapshot water forecasts

## Phase 30623

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30624](#phase-30624) · [Follow 30625](#phase-30625)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00138985787217 | pass | 3145 / 3609 | 159 |
| 2 | 0.000767614114312 | pass | 3082 / 3514 | 157 |
| 3 | 0.00163519617411 | pass | 3129 / 3580 | 169 |
| 4 | 0.00100052272598 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00138985787217 (pass), W2 0.000767614114312 (pass), W3 0.00163519617411 (pass), W4 0.00100052272598 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00100052272598 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30624

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30623](#phase-30623) · [Follow 30626](#phase-30626)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0737421383648 | pass | 3145 / 3609 | 159 |
| 2 | 0.0238853503185 | pass | 3082 / 3514 | 157 |
| 3 | 0.0475345167653 | pass | 3129 / 3580 | 169 |
| 4 | 0.0454320987654 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0737421383648 (pass), W2 0.0238853503185 (pass), W3 0.0475345167653 (pass), W4 0.0454320987654 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454320987654 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30625

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30623](#phase-30623) · [Follow 30627](#phase-30627)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.28930192494e-05 | pass | 3145 / 3609 | 159 |
| 2 | 3.31121585572e-05 | pass | 3082 / 3514 | 157 |
| 3 | 2.29988852985e-05 | pass | 3129 / 3580 | 169 |
| 4 | 1.08388322081e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.28930192494e-05 (pass), W2 3.31121585572e-05 (pass), W3 2.29988852985e-05 (pass), W4 1.08388322081e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 1.08388322081e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30626

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30624](#phase-30624)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00133948688272 | pass | 3145 / 3609 | 159 |
| 2 | 0.000734544711983 | pass | 3082 / 3514 | 157 |
| 3 | 0.00165410964154 | pass | 3129 / 3580 | 169 |
| 4 | 0.00112657675317 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00133948688272 (pass), W2 0.000734544711983 (pass), W3 0.00165410964154 (pass), W4 0.00112657675317 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00112657675317 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30627

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30625](#phase-30625)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00144466374858 | pass | 3145 / 3609 | 159 |
| 2 | 0.00103245768 | pass | 3082 / 3514 | 157 |
| 3 | 0.0016601380319 | pass | 3129 / 3580 | 169 |
| 4 | 0.000990242103418 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00144466374858 (pass), W2 0.00103245768 (pass), W3 0.0016601380319 (pass), W4 0.000990242103418 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000990242103418 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30628

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30629](#phase-30629) · [Follow 30630](#phase-30630)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00141904398093 | pass | 3145 / 3609 | 159 |
| 2 | 0.000786017456504 | pass | 3082 / 3514 | 157 |
| 3 | 0.00163259650663 | pass | 3129 / 3580 | 169 |
| 4 | 0.00103870658081 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00141904398093 (pass), W2 0.000786017456504 (pass), W3 0.00163259650663 (pass), W4 0.00103870658081 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00103870658081 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30629

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30628](#phase-30628) · [Follow 30631](#phase-30631)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0737421383648 | pass | 3145 / 3609 | 159 |
| 2 | 0.0238853503185 | pass | 3082 / 3514 | 157 |
| 3 | 0.0460552268245 | pass | 3129 / 3580 | 169 |
| 4 | 0.0454320987654 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0737421383648 (pass), W2 0.0238853503185 (pass), W3 0.0460552268245 (pass), W4 0.0454320987654 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454320987654 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30630

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30628](#phase-30628) · [Follow 30632](#phase-30632)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.31347006285e-05 | pass | 3145 / 3609 | 159 |
| 2 | 3.53983026587e-05 | pass | 3082 / 3514 | 157 |
| 3 | 2.2961292686e-05 | pass | 3129 / 3580 | 169 |
| 4 | 1.12742053082e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.31347006285e-05 (pass), W2 3.53983026587e-05 (pass), W3 2.2961292686e-05 (pass), W4 1.12742053082e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.12742053082e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30631

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30629](#phase-30629)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00136205634442 | pass | 3145 / 3609 | 159 |
| 2 | 0.000749411134065 | pass | 3082 / 3514 | 157 |
| 3 | 0.00166534167649 | pass | 3129 / 3580 | 169 |
| 4 | 0.00117495515263 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00136205634442 (pass), W2 0.000749411134065 (pass), W3 0.00166534167649 (pass), W4 0.00117495515263 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00117495515263 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30632

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30630](#phase-30630)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00147927525104 | pass | 3145 / 3609 | 159 |
| 2 | 0.00108909310614 | pass | 3082 / 3514 | 157 |
| 3 | 0.0016691771816 | pass | 3129 / 3580 | 169 |
| 4 | 0.00102009963701 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00147927525104 (pass), W2 0.00108909310614 (pass), W3 0.0016691771816 (pass), W4 0.00102009963701 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00102009963701 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30633

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30634](#phase-30634) · [Follow 30635](#phase-30635)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00138856325173 | pass | 3145 / 3609 | 159 |
| 2 | 0.000854408425943 | pass | 3082 / 3514 | 157 |
| 3 | 0.00201626796005 | pass | 3129 / 3580 | 169 |
| 4 | 0.00097675449079 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00138856325173 (pass), W2 0.000854408425943 (pass), W3 0.00201626796005 (pass), W4 0.00097675449079 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00097675449079 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30634

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30633](#phase-30633) · [Follow 30636](#phase-30636)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.068501048218 | pass | 3145 / 3609 | 159 |
| 2 | 0.0238853503185 | pass | 3082 / 3514 | 157 |
| 3 | 0.0485207100592 | pass | 3129 / 3580 | 169 |
| 4 | 0.0454320987654 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.068501048218 (pass), W2 0.0238853503185 (pass), W3 0.0485207100592 (pass), W4 0.0454320987654 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454320987654 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30635

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30633](#phase-30633) · [Follow 30637](#phase-30637)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 4.11104338648e-05 | pass | 3145 / 3609 | 159 |
| 2 | 4.07915157553e-05 | pass | 3082 / 3514 | 157 |
| 3 | 2.63765559687e-05 | pass | 3129 / 3580 | 169 |
| 4 | 1.56795196758e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 4.11104338648e-05 (pass), W2 4.07915157553e-05 (pass), W3 2.63765559687e-05 (pass), W4 1.56795196758e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 1.56795196758e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30636

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30634](#phase-30634)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00117138392372 | pass | 3145 / 3609 | 159 |
| 2 | 0.000564236483176 | pass | 3082 / 3514 | 157 |
| 3 | 0.00207292501912 | pass | 3129 / 3580 | 169 |
| 4 | 0.000922935139266 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00117138392372 (pass), W2 0.000564236483176 (pass), W3 0.00207292501912 (pass), W4 0.000922935139266 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000922935139266 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30637

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30635](#phase-30635)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00151773391488 | pass | 3145 / 3609 | 159 |
| 2 | 0.00105363694487 | pass | 3082 / 3514 | 157 |
| 3 | 0.00171845603329 | pass | 3129 / 3580 | 169 |
| 4 | 0.000950854225714 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00151773391488 (pass), W2 0.00105363694487 (pass), W3 0.00171845603329 (pass), W4 0.000950854225714 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000950854225714 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30638

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30639](#phase-30639) · [Follow 30640](#phase-30640)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00135806918626 | pass | 3145 / 3609 | 159 |
| 2 | 0.00079670940728 | pass | 3082 / 3514 | 157 |
| 3 | 0.00155637326683 | pass | 3129 / 3580 | 169 |
| 4 | 0.00103601047127 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00135806918626 (pass), W2 0.00079670940728 (pass), W3 0.00155637326683 (pass), W4 0.00103601047127 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00103601047127 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30639

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30638](#phase-30638) · [Follow 30641](#phase-30641)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0737421383648 | pass | 3145 / 3609 | 159 |
| 2 | 0.0238853503185 | pass | 3082 / 3514 | 157 |
| 3 | 0.0475345167653 | pass | 3129 / 3580 | 169 |
| 4 | 0.0454320987654 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0737421383648 (pass), W2 0.0238853503185 (pass), W3 0.0475345167653 (pass), W4 0.0454320987654 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0454320987654 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30640

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30638](#phase-30638) · [Follow 30642](#phase-30642)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.40572264269e-05 | pass | 3145 / 3609 | 159 |
| 2 | 3.14198167847e-05 | pass | 3082 / 3514 | 157 |
| 3 | 1.80124367586e-05 | pass | 3129 / 3580 | 169 |
| 4 | 1.01182978227e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.40572264269e-05 (pass), W2 3.14198167847e-05 (pass), W3 1.80124367586e-05 (pass), W4 1.01182978227e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.01182978227e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30641

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30639](#phase-30639)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00131003000531 | pass | 3145 / 3609 | 159 |
| 2 | 0.000559618635116 | pass | 3082 / 3514 | 157 |
| 3 | 0.00163287481755 | pass | 3129 / 3580 | 169 |
| 4 | 0.00126489272992 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00131003000531 (pass), W2 0.000559618635116 (pass), W3 0.00163287481755 (pass), W4 0.00126489272992 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00126489272992 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30642

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30640](#phase-30640)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00018594743952 | pass | 3145 / 3609 | 159 |
| 2 | 9.37225266774e-05 | pass | 3082 / 3514 | 157 |
| 3 | 0.000128742462151 | pass | 3129 / 3580 | 169 |
| 4 | 1.41072824343e-05 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00018594743952 (pass), W2 9.37225266774e-05 (pass), W3 0.000128742462151 (pass), W4 1.41072824343e-05 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 1.41072824343e-05 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30643

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

4 of four windows passed. Four-window answer: yes. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30644](#phase-30644) · [Follow 30645](#phase-30645)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00134964091244 | pass | 3145 / 3609 | 159 |
| 2 | 0.000669298678569 | pass | 3082 / 3514 | 157 |
| 3 | 0.00177896369343 | pass | 3129 / 3580 | 169 |
| 4 | 0.00114540359961 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 0.00134964091244 (pass), W2 0.000669298678569 (pass), W3 0.00177896369343 (pass), W4 0.00114540359961 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00114540359961 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30644

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

4 of four windows passed. Four-window answer: yes. [Parent 30643](#phase-30643) · [Follow 30646](#phase-30646)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.0737421383648 | pass | 3145 / 3609 | 159 |
| 2 | 0.0207006369427 | pass | 3082 / 3514 | 157 |
| 3 | 0.0475345167653 | pass | 3129 / 3580 | 169 |
| 4 | 0.0479012345679 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 0.0737421383648 (pass), W2 0.0207006369427 (pass), W3 0.0475345167653 (pass), W4 0.0479012345679 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.0479012345679 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30645

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30643](#phase-30643) · [Follow 30647](#phase-30647)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 2.18650076048e-05 | pass | 3145 / 3609 | 159 |
| 2 | 3.06127303954e-05 | pass | 3082 / 3514 | 157 |
| 3 | 1.17633553421e-05 | pass | 3129 / 3580 | 169 |
| 4 | 3.70250037131e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 2.18650076048e-05 (pass), W2 3.06127303954e-05 (pass), W3 1.17633553421e-05 (pass), W4 3.70250037131e-06 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 3.70250037131e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30646

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

4 of four windows passed. Four-window answer: yes. [Parent 30644](#phase-30644)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00128920588906 | pass | 3145 / 3609 | 159 |
| 2 | 0.000646529510767 | pass | 3082 / 3514 | 157 |
| 3 | 0.00205034602168 | pass | 3129 / 3580 | 169 |
| 4 | 0.00142819257492 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 0.00128920588906 (pass), W2 0.000646529510767 (pass), W3 0.00205034602168 (pass), W4 0.00142819257492 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.00142819257492 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30647

Na, 200 ps, shell, original water absent at the endpoint, clue another water oxygen within 0.285 nm, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30645](#phase-30645)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.00146806003082 | pass | 3145 / 3609 | 159 |
| 2 | 0.00106594539475 | pass | 3082 / 3514 | 157 |
| 3 | 0.00172954975728 | pass | 3129 / 3580 | 169 |
| 4 | 0.000963105507309 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.00146806003082 (pass), W2 0.00106594539475 (pass), W3 0.00172954975728 (pass), W4 0.000963105507309 (pass). |
| When | When were the cues and outcomes read? Read another water oxygen within 0.285 nm at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000963105507309 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30648

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30649](#phase-30649) · [Follow 30650](#phase-30650)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.48881908676e-05 | fail | 3145 / 3609 | 159 |
| 2 | -4.72502772588e-05 | fail | 3082 / 3514 | 157 |
| 3 | -1.84531146418e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000116787938475 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.48881908676e-05 (fail), W2 -4.72502772588e-05 (fail), W3 -1.84531146418e-05 (fail), W4 -0.000116787938475 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000116787938475 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30649

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30648](#phase-30648) · [Follow 30651](#phase-30651)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0222746331237 | fail | 3145 / 3609 | 159 |
| 2 | -0.00525477707006 | fail | 3082 / 3514 | 157 |
| 3 | -0.0170118343195 | fail | 3129 / 3580 | 169 |
| 4 | -0.00555555555556 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0222746331237 (fail), W2 -0.00525477707006 (fail), W3 -0.0170118343195 (fail), W4 -0.00555555555556 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00555555555556 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30650

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30648](#phase-30648) · [Follow 30652](#phase-30652)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.41302700182e-07 | pass | 3145 / 3609 | 159 |
| 2 | 1.00587730324e-06 | pass | 3082 / 3514 | 157 |
| 3 | 2.3783138788e-06 | pass | 3129 / 3580 | 169 |
| 4 | 3.7756198855e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.41302700182e-07 (pass), W2 1.00587730324e-06 (pass), W3 2.3783138788e-06 (pass), W4 3.7756198855e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 3.7756198855e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30651

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30649](#phase-30649)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000211337251893 | fail | 3145 / 3609 | 159 |
| 2 | -0.000101840571692 | fail | 3082 / 3514 | 157 |
| 3 | -6.30506857015e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000193441353577 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000211337251893 (fail), W2 -0.000101840571692 (fail), W3 -6.30506857015e-05 (fail), W4 -0.000193441353577 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000193441353577 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30652

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline starting regional occupancy alone. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30650](#phase-30650)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.46324837385e-05 | fail | 3145 / 3609 | 159 |
| 2 | -0.000145184534293 | fail | 3082 / 3514 | 157 |
| 3 | -8.2332209254e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000197507102879 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -7.46324837385e-05 (fail), W2 -0.000145184534293 (fail), W3 -8.2332209254e-05 (fail), W4 -0.000197507102879 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: starting regional occupancy alone. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000197507102879 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30653

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30654](#phase-30654) · [Follow 30655](#phase-30655)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.44877644147e-05 | fail | 3145 / 3609 | 159 |
| 2 | -8.86032666387e-05 | fail | 3082 / 3514 | 157 |
| 3 | -2.83816892621e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.00011203948265 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -6.44877644147e-05 (fail), W2 -8.86032666387e-05 (fail), W3 -2.83816892621e-05 (fail), W4 -0.00011203948265 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00011203948265 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30654

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30653](#phase-30653) · [Follow 30656](#phase-30656)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.020178197065 | fail | 3145 / 3609 | 159 |
| 2 | -0.00737791932059 | fail | 3082 / 3514 | 157 |
| 3 | -0.0155325443787 | fail | 3129 / 3580 | 169 |
| 4 | -0.00555555555556 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.020178197065 (fail), W2 -0.00737791932059 (fail), W3 -0.0155325443787 (fail), W4 -0.00555555555556 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00555555555556 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30655

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30653](#phase-30653) · [Follow 30657](#phase-30657)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 3.26586019123e-07 | pass | 3145 / 3609 | 159 |
| 2 | 1.28488120786e-06 | pass | 3082 / 3514 | 157 |
| 3 | 2.90002637022e-06 | pass | 3129 / 3580 | 169 |
| 4 | 4.03016534216e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 3.26586019123e-07 (pass), W2 1.28488120786e-06 (pass), W3 2.90002637022e-06 (pass), W4 4.03016534216e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 4.03016534216e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30656

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30654](#phase-30654)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000220965481288 | fail | 3145 / 3609 | 159 |
| 2 | -0.000247280605697 | fail | 3082 / 3514 | 157 |
| 3 | -9.56005825333e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000178453484449 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000220965481288 (fail), W2 -0.000247280605697 (fail), W3 -9.56005825333e-05 (fail), W4 -0.000178453484449 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000178453484449 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30657

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and nearest chloride within 0.55 nm. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30655](#phase-30655)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -7.4022572289e-05 | fail | 3145 / 3609 | 159 |
| 2 | -0.000111083309623 | fail | 3082 / 3514 | 157 |
| 3 | -6.48122450973e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000195767861572 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -7.4022572289e-05 (fail), W2 -0.000111083309623 (fail), W3 -6.48122450973e-05 (fail), W4 -0.000195767861572 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and nearest chloride within 0.55 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000195767861572 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30658

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

2 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30659](#phase-30659) · [Follow 30660](#phase-30660)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 5.69267841398e-05 | pass | 3145 / 3609 | 159 |
| 2 | 0.000140141362612 | pass | 3082 / 3514 | 157 |
| 3 | -0.000111571167755 | fail | 3129 / 3580 | 169 |
| 4 | -0.000298246142875 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 5.69267841398e-05 (pass), W2 0.000140141362612 (pass), W3 -0.000111571167755 (fail), W4 -0.000298246142875 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000298246142875 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 36. UAD sphere (0.8, 0, -0.6).

## Phase 30659

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30658](#phase-30658) · [Follow 30661](#phase-30661)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.00969601677149 | fail | 3145 / 3609 | 159 |
| 2 | -0.00843949044586 | fail | 3082 / 3514 | 157 |
| 3 | -0.00221893491124 | fail | 3129 / 3580 | 169 |
| 4 | -0.00925925925926 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.00969601677149 (fail), W2 -0.00843949044586 (fail), W3 -0.00221893491124 (fail), W4 -0.00925925925926 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.00925925925926 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30660

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30658](#phase-30658) · [Follow 30662](#phase-30662)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.11909706881e-06 | pass | 3145 / 3609 | 159 |
| 2 | 5.06327352816e-06 | pass | 3082 / 3514 | 157 |
| 3 | 3.76745616706e-06 | pass | 3129 / 3580 | 169 |
| 4 | 5.40188431937e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.11909706881e-06 (pass), W2 5.06327352816e-06 (pass), W3 3.76745616706e-06 (pass), W4 5.40188431937e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 5.40188431937e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30661

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

1 of four windows passed. Four-window answer: no. [Parent 30659](#phase-30659)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -6.35530797746e-06 | fail | 3145 / 3609 | 159 |
| 2 | 6.45213809823e-05 | pass | 3082 / 3514 | 157 |
| 3 | -4.01537075509e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000186178710036 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -6.35530797746e-06 (fail), W2 6.45213809823e-05 (pass), W3 -4.01537075509e-05 (fail), W4 -0.000186178710036 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000186178710036 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30662

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and a protein heavy atom within 0.60 nm of the ion. Can a forecast trained on the other ion species gain from the clue on this species?

1 of four windows passed. Four-window answer: no. [Parent 30660](#phase-30660)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000116808990884 | fail | 3145 / 3609 | 159 |
| 2 | 3.67489225753e-05 | pass | 3082 / 3514 | 157 |
| 3 | -0.000179609422885 | fail | 3129 / 3580 | 169 |
| 4 | -0.000309495977598 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -0.000116808990884 (fail), W2 3.67489225753e-05 (pass), W3 -0.000179609422885 (fail), W4 -0.000309495977598 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and a protein heavy atom within 0.60 nm of the ion. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000309495977598 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 9. UAD sphere (0.246153846154, 0, -0.969230769231).

## Phase 30663

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30664](#phase-30664) · [Follow 30665](#phase-30665)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -9.48845601304e-05 | fail | 3145 / 3609 | 159 |
| 2 | -4.87893306939e-05 | fail | 3082 / 3514 | 157 |
| 3 | -4.0464225668e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000241190968655 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -9.48845601304e-05 (fail), W2 -4.87893306939e-05 (fail), W3 -4.0464225668e-05 (fail), W4 -0.000241190968655 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000241190968655 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30664

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30663](#phase-30663) · [Follow 30666](#phase-30666)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.020178197065 | fail | 3145 / 3609 | 159 |
| 2 | -0.00472399150743 | fail | 3082 / 3514 | 157 |
| 3 | -0.0288461538462 | fail | 3129 / 3580 | 169 |
| 4 | -0.012962962963 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.020178197065 (fail), W2 -0.00472399150743 (fail), W3 -0.0288461538462 (fail), W4 -0.012962962963 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.012962962963 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30665

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

4 of four windows passed. Four-window answer: yes. [Parent 30663](#phase-30663) · [Follow 30667](#phase-30667)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 7.08159393364e-07 | pass | 3145 / 3609 | 159 |
| 2 | 4.20310606977e-07 | pass | 3082 / 3514 | 157 |
| 3 | 1.84294227703e-07 | pass | 3129 / 3580 | 169 |
| 4 | 5.97992576017e-07 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 7.08159393364e-07 (pass), W2 4.20310606977e-07 (pass), W3 1.84294227703e-07 (pass), W4 5.97992576017e-07 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 5.97992576017e-07 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30666

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30664](#phase-30664)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.000222336904242 | fail | 3145 / 3609 | 159 |
| 2 | -0.000196087870491 | fail | 3082 / 3514 | 157 |
| 3 | -0.000146518726949 | fail | 3129 / 3580 | 169 |
| 4 | -0.000383160472556 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -0.000222336904242 (fail), W2 -0.000196087870491 (fail), W3 -0.000146518726949 (fail), W4 -0.000383160472556 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000383160472556 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30667

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean ion–water distance above 0.26 nm. Can a forecast trained on the other ion species gain from the clue on this species?

4 of four windows passed. Four-window answer: yes. [Parent 30665](#phase-30665)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 0.000494065664798 | pass | 3145 / 3609 | 159 |
| 2 | 0.000941953096938 | pass | 3082 / 3514 | 157 |
| 3 | 0.000733705381756 | pass | 3129 / 3580 | 169 |
| 4 | 0.000914477481339 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 0.000494065664798 (pass), W2 0.000941953096938 (pass), W3 0.000733705381756 (pass), W4 0.000914477481339 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean ion–water distance above 0.26 nm. |
| If | If evaluation is restricted to the last window, what remains? W4 0.000914477481339 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? Yes. A pass requires a positive improvement and adequate support in every window. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 30668

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does adding this clue to the ordinary forecast reduce Brier error in each later time window?

0 of four windows passed. Four-window answer: no. [Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · [Follow 30669](#phase-30669) · [Follow 30670](#phase-30670)

| Window | Brier gain over occupancy/context | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.07761044979e-05 | fail | 3145 / 3609 | 159 |
| 2 | -0.000223223908235 | fail | 3082 / 3514 | 157 |
| 3 | -4.61786284228e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000152619485568 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over occupancy/context by later window: W1 -3.07761044979e-05 (fail), W2 -0.000223223908235 (fail), W3 -4.61786284228e-05 (fail), W4 -0.000152619485568 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit the contextual rate and an ordinary pooled binary-clue rate before the time split. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000152619485568 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30669

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the fitted clue rank departing cases above other waters around the very same starting ion and time?

0 of four windows passed. Four-window answer: no. [Parent 30668](#phase-30668) · [Follow 30671](#phase-30671)

| Window | Within-group concordance minus 0.5 | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -0.0128406708595 | fail | 3145 / 3609 | 159 |
| 2 | -0.011093418259 | fail | 3082 / 3514 | 157 |
| 3 | -0.0110946745562 | fail | 3129 / 3580 | 169 |
| 4 | -0.0141975308642 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Within-group concordance minus 0.5 by later window: W1 -0.0128406708595 (fail), W2 -0.011093418259 (fail), W3 -0.0110946745562 (fail), W4 -0.0141975308642 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Compare waters with different outcomes around one starting ion at one time. Ties get half credit. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.0141975308642 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30670

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does spherical pooling reduce Brier error relative to ordinary pooling on identical cases?

3 of four windows passed. Four-window answer: no. [Parent 30668](#phase-30668) · [Follow 30672](#phase-30672)

| Window | Brier gain over ordinary pooling | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | 1.25155779167e-07 | pass | 3145 / 3609 | 159 |
| 2 | 8.31180593271e-07 | pass | 3082 / 3514 | 157 |
| 3 | -1.49631761037e-07 | fail | 3129 / 3580 | 169 |
| 4 | 2.67021732157e-06 | pass | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain over ordinary pooling by later window: W1 1.25155779167e-07 (pass), W2 8.31180593271e-07 (pass), W3 -1.49631761037e-07 (fail), W4 2.67021732157e-06 (pass). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 2.67021732157e-06 (pass), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 30671

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Does the ordinary clue improve forecasts when each test ion is excluded from fitting?

0 of four windows passed. Four-window answer: no. [Parent 30669](#phase-30669)

| Window | Brier gain on excluded ion identities | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -3.62177923116e-05 | fail | 3145 / 3609 | 159 |
| 2 | -0.000240207694345 | fail | 3082 / 3514 | 157 |
| 3 | -0.000135050841497 | fail | 3129 / 3580 | 169 |
| 4 | -0.000208069360954 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain on excluded ion identities by later window: W1 -3.62177923116e-05 (fail), W2 -0.000240207694345 (fail), W3 -0.000135050841497 (fail), W4 -0.000208069360954 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000208069360954 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 30672

Na, 200 ps, shell, original water absent at the endpoint, clue radial OH cosines differing by at least 0.40, baseline occupancy and regional mean radial unit-vector magnitude above 0.50. Can a forecast trained on the other ion species gain from the clue on this species?

0 of four windows passed. Four-window answer: no. [Parent 30670](#phase-30670)

| Window | Brier gain with other-species training | Result | Events / water cases | Mixed-outcome ion–anchor groups |
| --- | ---: | --- | ---: | ---: |
| 1 | -8.60460229936e-05 | fail | 3145 / 3609 | 159 |
| 2 | -0.000109807188005 | fail | 3082 / 3514 | 157 |
| 3 | -4.63622919594e-05 | fail | 3129 / 3580 | 169 |
| 4 | -0.000209349220467 | fail | 3013 / 3511 | 135 |

| Perspective | Question and answer |
| --- | --- |
| Who | Who supplied the test cases? Original water oxygens around individual Na ions in the NavMs trajectory. |
| What | What observation defines the event? At 200 ps, an original water is absent in the shell. |
| Where | Where was the starting region? A 0.32 nm shell around the tracked cation. |
| Why | Why did the compound check reach this result? Brier gain with other-species training by later window: W1 -8.60460229936e-05 (fail), W2 -0.000109807188005 (fail), W3 -4.63622919594e-05 (fail), W4 -0.000209349220467 (fail). |
| When | When were the cues and outcomes read? Read radial OH cosines differing by at least 0.40 at the starting snapshot, then score the tagged water 200 ps later. |
| How | How was the comparison made? Fit both forecasts in the other species' first half and apply them to the target species' later half. Baseline: occupancy and regional mean radial unit-vector magnitude above 0.50. |
| If | If evaluation is restricted to the last window, what remains? W4 -0.000209349220467 (fail), with 3013 events among 3511 original-water cases. |
| Can | Can the four-window criterion be affirmed? No. A pass requires a positive improvement and adequate support in every window. |

Decision code 0. UAD sphere (0, 0, -1).
