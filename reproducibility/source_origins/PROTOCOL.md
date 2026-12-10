# Do two agreeing reports carry two pieces of evidence?

UAD phases 80,205–85,204 continue the testimony study. Its last listener received the word “trusted.” Here the source history and the route taken by the report can support different decisions. The human part is a retrospective secondary analysis. The original authors' overall direction was known; before specifying the contrasts we checked the input structure, codebook, data counts and three sample rows. No new human data collection is claimed.

## Archived human responses and 5,000 questions

Use Alister et al., *How Convincing Is a Crowd?* (DOI 10.1177/09567976251344549). Use the authors' cleaned 78-person, 60-claim data in the OSF archive https://osf.io/download/ueahw/. Archive SHA-256 85c2762b5ced9761f176132380b0e67207b8992272087b6667b5c1705c311a6c; CSV ending all_data_clean.csv SHA-256 d18b79e068514f92a433314e33378fd8c38cf6c8f01dfea8e481cc4194443b78. Each trial has a 0–100 belief rating before and after receiving posts. Contrast full independent and full shared-source consensus; contested trials are outside this contrast. Use post minus pre on the scale oriented toward the consensus. Cross-check against raw ratings and consensus side.

Cross these dimensions, last index fastest:
- Claim family: all, Knowable Eyewitness, Knowable Facts, Unknowable Expert, Unknowable Preference.
- Starting support for consensus: all, 0–24, 25–49, 50–74, 75–100, inclusive.
- Minimum change: 1, 5, 10, 15 or 20 rating points.
- Panel: pooled, session 1, session 2, or trial_accuracy equal to 1. Last panel is a post-exposure sensitivity analysis.
- Direction: toward, away. A move qualifies when its projected signed size is at least the threshold.
- Five branches below. Pairs of rates are always independent first, shared second unless stated. Register the two native components in the project's direct spherical chart at their native units and verify the inverse and norm.

| Node | Question and score |
|---|---|
| Can distinct origins change the frequency of this movement? | Among people with at least one trial of each type, compute each person's two condition rates, then the means across those people and their difference. |
| Who moves this way more often after independent sources? | Among the same people, fractions with a strictly higher and strictly lower independent-condition rate; subtract. Count ties as ties. |
| Where does the frequency contrast fall when comparing like claims? | Compute both condition rates for each claim represented in both, average equally over claims and subtract. This estimand can use different people. |
| Would learning the origin improve a forecast for a held-out person? | All eligible people with both conditions, four participant folds (numeric ID minus one modulo four). Fit a training-only baseline (successes+1)/(trials+2) and shrink each origin's rate toward baseline using four pseudo-observations. Use per-person average Brier score with equal weight for each condition, then equal weight over people. Report pooled baseline loss minus origin-aware loss. Require both training conditions and eligible held-out observations. |
| Beyond frequency, how many points of qualifying movement does each exposure contribute? | Replace the hit indicator in node 1 by the positive magnitude in the chosen direction on qualifying trials and zero otherwise. Difference in rating points per exposure. |

Repeat every node omitting each participant fold in turn; refit the forecast using the remaining folds. Missing support is blank. Always publish the number of people or claims in the main result and all four checks. Nodes 2–5 refer to the first node's setting. Eight perspectives accompany the reader. Word-order pair: “Does repetition change belief?” / “Does belief change repetition?” Only the first direction is studied. Main contrast: all claims, all initial ratings, at least 10 points toward consensus, pooled trials. Report participant-paired 95% t interval and effect direction counts; compare the claim-balanced estimate, both sessions separately, and the same threshold away. State whether any individual saw the same claim under both origins. These CIs address sampled participants and fixed stimuli. No multiple-testing claims.

## Assistant probe and uncertainty about origin

Observer prompt: the token is equally likely to be left or right. Two reports agree; a third says the opposite. Each reporter's past independent inspections have labeled correct/total counts. Each person's unknown accuracy starts with an independent uniform prior; errors are equally likely on left and right. A new personal inspection is independent of the other people's errors given the truth and their accuracies; a copied message is an exact copy of the first. A source's personal track record applies only to its own inspections. Report the more likely location L or R. When the second report's origin is withheld, choose a side only if it wins under both origins, otherwise answer ?. Indicate = for an exact tie when origin is known. There is no specified probability of copying in withheld trials.

Cross eight history profiles in stories.py, two side assignments and three origin disclosures. Use one session, untimed, shuffled. The assistant knows the experimental design and reads the 48 rows; enter the responses without a solver or inspecting the grouped key and freeze them on GitHub before scoring. Seed commitment: d6beffdca0e06aeb83c57ffd83f67eca87ccc23b35c0d8cebbbf14a3de48c97f. Primary: number of side-matched profiles where the assistant correctly reverses from independent to copied when the optimal side reverses; count correct abstentions on withheld versions and correct stable decisions separately. Compare always-follow-the-two, use-best-individual, assume-all-independent and origin-aware predictors. Check the full interval as copy probability varies from zero to one, and identify the exact switch threshold for the 8/10 versus 9/10 profile. The model scores a conditional inference, not the actual location of any real token. These outcomes and the human study measure different tasks.
