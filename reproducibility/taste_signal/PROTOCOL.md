# Does a tasting signal predict a change in reported saltiness at a fixed soup recipe?

## Design freeze for phases 36,173–46,172

This is a secondary analysis of Experiment 2 of Jiang and Sakai (2026). The publication, source headers, file structure, example records and missing-data layout were available when this protocol was written. The UAD prediction scores had not been computed. The signal is a model-estimated tasting-period hemoglobin response measured by fNIRS. The report follows the recording period. One person tasted each of four soup recipes once under each of three packaging cues. These are fixed formulations. The study did not measure the actual sodium activity in each mouthful. [Paper](https://doi.org/10.3390/foods15213916) · [Data](https://doi.org/10.17605/OSF.IO/USY8X)

## Primary endpoint

For each person and recipe, predict the difference in 1–7 saltiness ratings between cues. Orient the three differences as regular package minus no label, reduced-salt package minus no label, and regular package minus reduced-salt package. This cancels an additive person-by-recipe rating offset. Train separately by recipe, using all three contrasts together. Hold out people, with fold (source participant number minus one) modulo four. No reports from a held-out person enter a fit. Treat the three contrasts as dependent.

The primary signal pair consists of the across-channel median HbO and median HbR for that tasting, requiring 17 of 34 finite values in each chromophore. Compare the ordinary two-input model with a context-only model, on the same observations. The primary result averages squared error improvements, context minus augmented, first across the three contrasts, then across the four recipes and people with complete primary coverage. Positive values favor signal. Show both RMSEs, fold counts and a full-refit delete-one-participant jackknife approximate 95% interval for mean squared error improvement. Declare a reproducible improvement in this batch only if that lower endpoint exceeds zero and each of the four folds improves. Summaries from the sensitivity grid cannot replace this endpoint.

Context comprises the packaging cue, overall trial position, previous trial's regular-salt status and whether there was a previous trial, plus the same two variables for the previous tasting of this soup category. Represent the cue with regular and reduced-package indicators. Use the difference of each covariate in the same orientation as its target. No previous rating is used. Center and scale each raw signal using training trials before constructing transformations. Scale each resulting difference column by its training root mean square (a zero column contributes zero). Fit ridge regression without an intercept on the differences, minimizing average squared error plus 0.10 times squared coefficient norm. Use the same context fit and eligible participants within each comparison. Retain complete three-cue profiles for the specified signal and outcome. Require at least 12 training and four held-out participants per check.

## Numbered sensitivity questions

Enumerate in order, last axis fastest:

1. Four formulations: egg reduced, egg regular, corn reduced, corn regular.
2. Fifty signal summaries: median over the instrument, then the 34 native optode-pair columns in source order, then the first 15 nonoverlapping differences between successive column pairs (column 1 minus 2 through 29 minus 30). The latter are algebraic controls, with no anatomical region assumed.
3. Two reports: saltiness and palatability. Only saltiness is the primary outcome.
4. Five representations: HbO alone, HbR alone, both linearly, UAD's DNE sphere, and an ordinary second-order expansion of the two signals. For standardized signed inputs a and b, D = 1+a²+b², and DNE uses coordinates (2a/D, 2b/D, (a²+b²−1)/D). Use differences of coordinates computed on each original tasting. The quadratic comparison uses a, b, a², ab, b².
5. Five nodes: improvement over context across all three contrasts, then for each of the three named contrasts separately, then correct signal pairing versus the mean error of the two cyclic reassignments to other cues within the same person and fixed recipe. In that last node keep context, labels and trained parameters fixed and rotate only trial signal features. It is a diagnostic comparison. The reassignment can also disturb a genuine relation between signal and cue or order.

Record four held-out checks per phase, units, sign and support. Provide lookup for Who, What, Where, Why, When, How, If and Can. Overlapping projections, targets, folds and cue contrasts are related specifications of one dataset. Individual channels and exploratory maxima are not discoveries. Also show the distribution of real within-recipe differences and a descriptive regular-versus-reduced salt recipe comparison as a behavioral check.

## Linkage and limits

Use the author-provided joined file as the behavioral-to-neural condition crosswalk. Verify the original behavioral file against participant, trigger, order, recipe, cue and both ratings, and the standalone HbO table against the combined file. HbR must have matching neural keys and channel columns. The source uses different condition numbering conventions in the separate behavioral and neural files. A join on their bare condition IDs can attach the wrong report. Include hashes of input files and a replay command. Do not release participant-level predictions or raw records here.

Cue presentation, cup handling, tasting and swallowing contribute to the hemodynamic estimate. Short-separation channels were unavailable. A positive result would support held-out discrimination of relative reports under this task. A negative result would constrain this measurement and prediction rule. Neither outcome measures individual ions, spikes, or how a point of view arises.
