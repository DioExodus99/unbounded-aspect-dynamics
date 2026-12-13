# Can two tasting rules be distinguished even when delivery is slow?

Internal advance plan, December 12, 2026. Frozen locally before scoring the new settings. Prior taste and timing simulations, the repeatability review and the UAD project's EEG summaries were known. No independent registration is claimed.

## One new computational question

Which equal-total program pairs can separate (E) choosing the stronger opening from (W) choosing the weaker ending, when the liquid mixes and the sensor is late? A rival can give the correct choice without using early information. After a longer break the answer may be more sensitive because of sensory recovery or because of a change in the way a person uses the available evidence. Simulate both explanations. No human timing, advice or reports are used as training labels. Effects are hypothetical.

For resolutions n = 6, 9 and 12 and k from 1 to floor(n/2), construct every n-slot program with k lows (−1), k highs (+1) and the rest at the middle (0). Each step has equal duration and volume within one program pair. The levels are deviations in arbitrary units. Compare every unordered pair of different programs with the same (n,k), lexicographic order with −1 first, then 0, then +1. The first program is A. Use the lower-cost resolutions first. Settings vary slot resolution and arrangement. They can share effective physical profiles and many induce the same response law. One phase is one such design with the full simulation described below. The local numbering continues at 136005205. Count only verified blocks. No label is an independent scientific discovery.

## Inputs and ground truth

A hypothetical observer is assigned one of two rules with equal weight. Responses choose A or B after the short and long wait on two presentations of a pair. The assignment of A first or second is balanced across cases and held fixed within case to study shared order errors. The laboratory analogue should balance serving orders and avoid asking both questions at once. The simulator has no evidence that human participants actually use these rules.

Compute the A minus B signal d in each bin and its filtered reading v[j] = r v[j−1] + (1−r)d[j], starting from zero, followed by a delay of zero or one bin. Let m=n/3. The early evidence is the sum of readings in the first third and the weak-finish evidence is the negative sum in the last third. The middle third can carry the difference when the total is fixed. For each rule let b=round(24 times its evidence / m), ties away from zero. Short and long A-choice thresholds are s=128+b+o and l=128+2b+o, with o=+8 for A first and −8 for A second. Thresholds are counts out of 256.

1. Direct readings, with r=0 and no delay. Freeze the classification rule here.
2. Mixing with r=1/2 and no delay.
3. Same mixing plus one bin of delay.
4. Stronger mixing with r=3/4 plus one bin of delay.
5. No increase in sensory sensitivity. Use direct readings and l=128+b+3o. The response order effect grows instead.
6. A change in use of the response scale doubles the evidence after the break with no biological recovery. The two thresholds are identical to setting 1. This alternative is indistinguishable even with labeled rules.
7. Exchange the two hidden rule labels in setting 1. This preserves the entire observable distribution within serving order but reverses any above-chance classifier.
8. Both types use s=l=128+o. This null contains no information about type.

Each of these eight environments has two rules, two orders and two dependence conditions with 1,600 cases each. One phase has 102,400 independently indexed pseudorandom cases with two binary readings apiece. In the independent condition each reading uses its own uniform byte. Under shared response noise both compare against the same byte. The hidden dependence type is not available to the classifier. Cases use distinct counters across environments and designs. Sampling without across-environment reuse allows an independent noise check of the identical-law control. Pair the rules being scored on exactly the same cases. The 50/50 dependence mixture is a modeling assumption.

## Frozen scores and verification

For each order separately, compare exact likelihoods of the response pattern under E and W, using equal priors and the equally mixed independent and shared law from environment 1. Fit no model to the simulated test outcomes. Compare against the short answer alone, long alone, and chance. A tie abstains with half credit. Report accuracy and coverage. Verify that mapping the two likelihoods to the UAD inverse stereographic sphere leaves the likelihood order unchanged. Validate by inversion and direct comparison. No assumption that a spatial representation confers extra data.

The primary screen requires the fixed joint rule to score at least 55% with at least 50% coverage in each of environments 1–4 and at least chance in 5. Apply the same screen to sampled counts. Count the subset also beating the long answer alone by at least one percentage point in each of 1–4. Examine sensitivity to dependence alone and how often the direction reverses. A practical candidate should have identical final thirds, a distinct opening, matching first and last levels, equal counts of transitions and equal total variation. Rank qualifying pairs by worst exact joint accuracy in 1–4, then lower combined variation and lower phase ID. Report simpler alternatives independently by resolution. Include the diagnostic where each third has equal totals and the timing differs. Compare short and long A-choice changes as a recovery clue. A shared law for scale change defeats identification of the cause regardless of accuracy.

Keep an ordered per-phase ledger and replay by ID. Check counts by rank and an independently coded enumerator on selected cases including group boundaries. Check chunk digests and compare independent draws against exact probabilities. Stop interpretation on any discrepancy in a replayed integer count or any exact null or mirror failure. Flag a pooled sampled null more than 0.1 percentage point from chance. Report each distinct question family, shared assumptions, failures, and stop reasons. Follow-ups after looking are exploratory. New work on existing human reports or molecular trajectories is separately labeled. No salivary or cortical measurement is generated here.
