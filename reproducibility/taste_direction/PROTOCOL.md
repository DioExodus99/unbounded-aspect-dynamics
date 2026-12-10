# Can sweetness predict saltiness?

Phases 50,201–55,200 extend the fixed-program taste comparison. This is a secondary analysis of the Visalli and Béno version 1 workbook. The prior salt summaries were known. This protocol fixes the new comparisons before scoring. The archive records reports of tasting. Direct ionic measurements and neural recordings from these tastings are unavailable.

## From words to a question

Use each of the four words in “Can sweetness predict saltiness?” exactly once. There are 24 orders, six for each possible first word. “Can saltiness predict sweetness?” exchanges the predictor and the outcome. Both questions have the same four words. Both use the first tasting to forecast a later repeat. We will publish all 24 orders and the two readings selected. Capitalization, punctuation and emphasis do not add permutations. Here “sweetness” and “saltiness” mean a selection under a stated reporting rule.

## Numbered questions and prerequisites

The earlier phase established individual report changes at identical settings. This opens a forecast question. First confirm an identical physical program and paired reports. Then ask if another reported descriptor adds information beyond a person's first report of the target descriptor. Keep the 30 one-second settings, the identities of the five channels and the participant pairing. Cross the following choices, in this order, with the last varying fastest.

1. Four verified repeated recipes in source order S02, S08, S11 and S14.
2. Five reporting rules in the established order (recalled any, recalled moderate or strong, recalled strong, live dominant, live applicable). The two live rules use at least 20% occupancy of each reporting third. The three panels contain different people. The three retrospective thresholds reuse one panel.
3. Five cue descriptors and, independently, five target descriptors in order Salty, Sweet, Acid, Lemon, Basil. These are the five delivered channels. The calculations use people's descriptor selections.
4. Ten original-to-repeat period pairs. Take beginning, middle, finish crossed with beginning, middle, finish in that order, then any period to any period. “Any” means selected in at least one of the three scored periods. All predictors come from the original presentation. Retrospective periods and active-report thirds have different meanings.

These choices yield 4 × 5 × 5 × 5 × 10 = 5,000 bounded questions. Four participant groups are assigned by the numeric source ID minus one modulo four, using the earlier study's split. Retain the whole person in a single group. Fit each recipe, rule, period pair and direction separately. Report eligible counts, held-out fold gains and joint counts. The different questions share people and stimuli.

## Four checks per question

1. Does the original cue improve the repeat forecast over a training-only marginal? For a binary outcome use squared probability error (Brier loss). Fit the marginal as (successes + 1)/(people + 2). Estimate a binary-cue probability with four observations of shrinkage toward the marginal.
2. Does the cue add information beyond the person's original target report in the same source period? Fit the target-only baseline by the same binary rule. Fit the augmented probabilities by target and cue with four observations of shrinkage toward the corresponding target baseline. For an identical cue and target reuse the baseline prediction exactly. Report baseline loss minus augmented loss. Positive means improved prediction.
3. Is the observed joint-positive rate higher than the rate from pairing each person's cue with every other eligible person's outcome? Report their difference across the eligible panel. This is a descriptive same-person comparison. Retain all four joint counts.
4. What happens when the descriptors and periods swap jobs? Recompute check 2 using the first tasting as the source and the repeat as the target. Publish the reverse phase ID and check that reversing twice recovers the initial question. Identical endpoints are self-comparisons.

For each phase apply the project's direct spherical DNE map to the two marginal selection rates alongside the ordinary rates. Invert and compare within 1e−12. Marginal rates alone cannot recover the joint table or forecast performance. Record the four checks, the eight project perspectives, conclusion and decision rule with a phase reader keyed to the published rows. If a panel lacks paired observations, keep the relevant check unavailable.

## Primary comparison and interpretation

The primary comparison fixes retrospective selection at any intensity, Sweet at the original finish and Salty at the repeat beginning. It compares the adjusted model with the original-finish Salty baseline on exactly the same held-out people. Pool all four recipe-specific gains equally within person and then across people. Estimate a 95% delete-one-person jackknife t interval with all folds refitted on each deletion, conditioning on these four recipes. Also report its predefined reverse (original beginning Salty to repeat finish Sweet) and a paired interval for forward minus reverse. The two targets have different frequencies. The difference in Brier gains describes these forecasts and cannot establish causal direction. All other grid comparisons are descriptive. Count positive gains, negative gains and ties using a tolerance of 1e−12. Do not select a winning cell for inference.

If the primary interval spans zero, leave added forecast value unresolved. If wholly above or below zero, record the direction for these data. Independent replication requires new people and a counterbalanced presentation order. A claim about immediate experience also requires a time-locked response and measured delivery during the same tasting.

[Pinned data and source conventions](../taste_repeats/README.md) · [Source data](https://doi.org/10.17632/3j6h7mrxnf.1) · [Methods](https://doi.org/10.1016/j.dib.2023.109271)
